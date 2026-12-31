import importlib.util, unittest
from pathlib import Path
spec = importlib.util.spec_from_file_location("desk", Path(__file__).resolve().parents[1] / "desk.py")
desk = importlib.util.module_from_spec(spec); spec.loader.exec_module(desk)

PICK = """## TLT PUT: Best Available, Tactical
- Why: yields.
- Contract: Feb 19 $80 put, mark $1.61, delta 0.53, IV 12.5%, 51 days, break even $78.39, 1.2% away.
- Entry: only if **TLT** is under $79.50.
- Stop: $0.80 on the contract, or **TLT** back above $80.00.
- Plan: Feb 19 expiry, sell within about 3 to 5 trading days, or at a 50% gain ($2.41).
- Inputs: Screener no, News yes, Market mixed, Sectors yes, Whales unavailable.
"""

class Privacy(unittest.TestCase):
    def test_refuses_account_numbers_and_tokens(self):
        for bad in ("acct 123456789", "x bot12345678", "TELEGRAM_BOT_TOKEN=a"):
            with self.assertRaises(desk.Refused): desk.redact("- ok\n" + bad)
    def test_big_market_numbers_are_fine(self):
        desk.redact("Premium was $268,000,000 on volume of 1,234,567 and $123456789")
    def test_drops_private_sections_and_lines(self):
        out = desk.redact("## Holdings\n- **NVDA** down\n## Sectors\n- XLK +1%\n- Your book is up\n- She owns NVDA\n## \u26a0 Position Scorecard\n- secret")
        self.assertNotIn("NVDA", out); self.assertNotIn("book", out); self.assertNotIn("secret", out)
        self.assertIn("XLK", out)

    def test_no_template_code(self):
        out = desk.redact("- {{ site.x }} {% include y %}")
        self.assertNotIn("{{", out); self.assertNotIn("{%", out)

class Render(unittest.TestCase):
    def test_italic(self):
        self.assertIn("<i>Late edition.</i>", desk.md("*Late edition.*"))
        self.assertNotIn("<i>", desk.md("2 * 3 * 4"))

    def test_sector_table(self):
        t = "| Sector | ETF | Last session | 3 months | Call | Conviction |\n|---|---|---|---|---|---|\n| Energy | **XLE** | +1.3% | +2.6% | Neutral | Low |"
        out = desk.md(t)
        self.assertEqual(out.count("<th>"), 4)
        self.assertIn("<b>XLE</b> Energy</td><td>Neutral, low", out)
        self.assertEqual(desk.md("| A | B |\n|---|---|\n| 1 | 2 |").count("<th>"), 2)

class Build(unittest.TestCase):
    def test_build_id(self):
        f = lambda d, t: {"day": d, "meta": {"updated": t}}
        ids = [int(desk.build_id([f(d, t)])) for d, t in (("2026-12-31", "9:51 AM ET"), ("2026-12-31", "12:04 PM ET"), ("2026-12-31", "3:51 PM ET"), ("2027-01-04", "7:07 AM ET"))]
        self.assertEqual(ids, sorted(ids)); self.assertEqual(ids[0], 202612310951)
        self.assertEqual(desk.build_id([None]), "0")

class Parse(unittest.TestCase):
    def test_pick_fields(self):
        p = desk.picks("# T\n\n" + PICK)[0]
        self.assertEqual((p["t"], p["side"], p["strike"], p["exp"], p["cost"], p["dte"]), ("TLT", "put", "$80", "Feb 19", 161, "51"))
        self.assertTrue(p["stop"].startswith("$0.80")); self.assertEqual(p["target"], "$2.41")
        self.assertIn('class="in mixed"', desk.card(p))
    def test_rejects_are_not_picks(self):
        self.assertEqual(desk.picks("## XOM CALL: rejected\n- Contract: Feb 19 $80 call, mark $1.61"), [])
    def test_whales_sections_replace_and_keep_order(self):
        a = desk.merge_section("", "Midday", "# x\n## Flow\n- one")
        b = desk.merge_section(a, "Premarket", "- two"); c = desk.merge_section(b, "Midday", "- three")
        self.assertLess(c.index("## Premarket"), c.index("## Midday"))
        self.assertNotIn("one", c); self.assertIn("two", c); self.assertIn("### Flow", b)
    def test_html_is_escaped(self):
        self.assertNotIn("<script", desk.md("- <script>alert(1)</script>"))
    def test_regime(self):
        self.assertEqual(desk.regime("## Market Gate\n- SPY is 0.3% under its 200 day, the caution zone.")[0][0], "caution")
        self.assertEqual(desk.regime("## Market Gate\n- SPY is 2% above its 200 day.")[0][0], "go")
if __name__ == "__main__": unittest.main()
