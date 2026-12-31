#!/usr/bin/env python3
"""Hutchins Market Research site tool. Works on Python 3.9 and later, standard library only.

  desk.py publish KIND YYYY-MM-DD body.md   redact, write archive page, rebuild home and log
  desk.py build                             rebuild home and log only

KIND: news, sectors, premarket, verdict, whales-premarket, whales-midday, whales-close
The three whales kinds share one page a day, one section each.
Nothing here commits or pushes. publish.sh does that.
"""
import html, json, os, re, subprocess, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
ARCH = ROOT / "archive"
SITE = "https://carolinehutchins05-prog.github.io/options-desk"
LABEL = {"news": "Market News", "sectors": "Sector Outlook", "premarket": "Premarket Plan",
         "verdict": "Live Verdict", "whales": "Unusual Whales"}
WHALE = {"whales-premarket": "Premarket", "whales-midday": "Midday", "whales-close": "After close"}
ORDER = ["news", "sectors", "premarket", "verdict", "whales"]

# ---------- privacy ----------
# Any bare nine digit number is treated as an account number.
SECRET = re.compile(r"(?<![\d,.$])\d{9}(?![\d,.])|bot\d{8,}|TELEGRAM_[A-Z_]*=|AAE[A-Za-z0-9_-]{30,}", re.I)
PRIVATE_HEAD = re.compile(
    r"^#{2,3}\s*\W*\s*(Login|Slots?|Holdings|Holdings Flow|Earnings Gap Alert|Insider Activity|Congressional|"
    r"Corporate Insiders|Portfolio|My Positions|Her Book|Your Book|Position Scorecard|Book)(\s|$)", re.I)
PRIVATE_LINE = re.compile(
    r"open contracts|slots? (available|remaining|used)|new this week|(my|her|your) (book|cost|account|portfolio)|"
    r"of book\b|percent of book|already (held|hold)|currently hold|(my|your|her) positions?\b|"
    r"\b(she|you) (hold|holds|own|owns)\b|average cost|buying power|P&L|\bpositions? scorecard", re.I)


class Refused(Exception):
    pass


def redact(text):
    text = re.sub(r"\{(?=[{%])|(?<=[}%])\}", "", text)  # never let a report run as a site template
    if SECRET.search(text):
        raise Refused("body contains an account number or credential")
    out, skip = [], False
    for line in text.split("\n"):
        if PRIVATE_HEAD.match(line):
            skip = True
            continue
        if re.match(r"^#{1,3}\s", line):
            skip = False
        if skip or PRIVATE_LINE.search(line):
            continue
        out.append(re.sub(r"==([^=\n]+)==", r"\1", line))
    return "\n".join(out)


def clean(text, date, kind):
    text = redact(text)
    if kind in ("premarket", "verdict"):
        for cmd in (["clean_for_web.py"], ["options_card.py", date]):
            text = subprocess.run([sys.executable, str(ROOT / cmd[0])] + cmd[1:], input=text,
                                  capture_output=True, text=True, check=True).stdout
    if not re.search(r"[A-Za-z0-9]", re.sub(r"^#.*$", "", text, flags=re.M)):
        raise Refused("body was empty after redaction")
    return text.strip() + "\n"


# ---------- archive pages ----------
def read_page(path):
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n?(.*)\Z", raw, re.S)
    meta = {}
    for line in (m.group(1) if m else "").split("\n"):
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip().strip('"')
    return meta, (m.group(2) if m else raw).strip() + "\n"


def write_page(kind, date, body, now, source):
    head = f'---\nlayout: default\ntitle: "{LABEL[kind]}, {date}"\nupdated: "{now}"\n'
    if source == "cloud":
        head += "source: cloud\n"
    (ARCH / f"{date}-{kind}.md").write_text(head + "---\n\n" + body, encoding="utf-8")


def merge_section(old, name, body):
    """Replace or add one whales section, always in Premarket, Midday, After close order."""
    parts = {}
    for m in re.finditer(r"^## (Premarket|Midday|After close)\s*\n(.*?)(?=^## (?:Premarket|Midday|After close)\s*$|\Z)",
                         old, re.S | re.M):
        parts[m.group(1)] = m.group(2).strip()
    body = re.sub(r"^#{1,2} .*\n", "", body.lstrip(), count=1) if re.match(r"#{1,2} ", body.lstrip()) else body
    parts[name] = re.sub(r"^## ", "### ", body, flags=re.M).strip()
    return "# Unusual Whales\n\n" + "\n\n".join(f"## {n}\n\n{parts[n]}" for n in WHALE.values() if n in parts) + "\n"


def publish(kind, date, src, source, now):
    if not re.fullmatch(r"20\d\d-\d\d-\d\d", date):
        raise Refused("date must be YYYY-MM-DD")
    page = "whales" if kind in WHALE else kind
    if page not in LABEL:
        raise Refused("unknown kind " + kind)
    path = ARCH / f"{date}-{page}.md"
    body = clean(src, date, page)
    if path.exists() and kind not in WHALE:
        if read_page(path)[0].get("source") == "cloud" and source != "cloud":
            print("The cloud run already published this page, so it was left alone.")
            return False
    if kind in WHALE:
        body = merge_section(read_page(path)[1] if path.exists() else "", WHALE[kind], body)
    write_page(page, date, body, now, source)
    return True


# ---------- small markdown to html ----------
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![*\w])\*(?![*\s])([^*]+?)(?<!\s)\*(?![*\w])", r"<i>\1</i>", s)
    s = re.sub(r"\[([^\]]+)\]\((https://[^)\s\"<>]+)\)", r'<a href="\2" rel="noopener">\1</a>', s)
    return color(s)


def color(s):
    s = re.sub(r"(?<![\w$.])(\+\d[\d,.]*%)", r'<span class="up">\1</span>', s)
    return re.sub(r"(?<![\w$.])([\u2212-]\d[\d,.]*%)", r'<span class="dn">\1</span>', s)


def compact(rows):
    """Fit the six column sector table on a phone: Sector, Call, then the moves."""
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    head = [c.lower() for c in cells[0]]
    if not {"sector", "etf", "call", "conviction"} <= set(head) or any(len(c) != len(head) for c in cells):
        return rows
    s, e, c, v = (head.index(k) for k in ("sector", "etf", "call", "conviction"))
    rest = [i for i in range(len(head)) if i not in (s, e, c, v)]
    out = [["Sector", "Call"] + [cells[0][i] for i in rest], ["---"] * (2 + len(rest))]
    out += [[f"{r[e]} {r[s]}", f"{r[c]}, {r[v].lower()}"] + [r[i] for i in rest] for r in cells[2:]]
    return ["| " + " | ".join(r) + " |" for r in out]


def md(text):
    out, lst, lines, i = [], False, text.split("\n"), 0
    def end():
        nonlocal lst
        if lst:
            out.append("</ul>")
            lst = False
    while i < len(lines):
        l = lines[i].rstrip()
        if l.lstrip().startswith("|") and i + 1 < len(lines) and re.fullmatch(r"\s*\|[\s:\-|]+\|\s*", lines[i + 1]):
            end()
            n = i
            while n < len(lines) and lines[n].lstrip().startswith("|"):
                n += 1
            lines[i:n] = compact(lines[i:n])
            l = lines[i]
            row = lambda r, t: "<tr>" + "".join(f"<{t}>{inline(c.strip())}</{t}>" for c in r.strip().strip("|").split("|")) + "</tr>"
            out.append('<div class="tbl"><table><thead>' + row(l, "th") + "</thead><tbody>")
            i += 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                out.append(row(lines[i], "td"))
                i += 1
            out.append("</tbody></table></div>")
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", l)
        b = re.match(r"^\s*[-*]\s+(.*)", l)
        if m:
            end()
            if len(m.group(1)) > 1:
                out.append(f"<h3>{inline(m.group(2))}</h3>")
        elif b:
            if not lst:
                out.append("<ul>")
                lst = True
            out.append(f"<li>{inline(b.group(1))}</li>")
        elif l.strip():
            end()
            out.append(f"<p>{inline(l.lstrip('> ').strip())}</p>")
        i += 1
    end()
    return "\n".join(out)


# ---------- picks ----------
def sections(body):
    parts = re.split(r"^## +(.+)$", body, flags=re.M)
    return [(parts[i].strip(), parts[i + 1].strip()) for i in range(1, len(parts), 2)]


def bullets(text):
    return re.findall(r"^\s*[-*]\s+(.+)$", text, re.M)


def picks(body):
    found = []
    for head, text in sections(body):
        m = re.match(r"([A-Z.]{1,6}) (CALL|PUT)\b:?\s*(.*)", head)
        if not m or re.search(r"reject|dropped|dead|failed", m.group(3), re.I):
            continue
        aside = re.search(r"<aside.*?</aside>", text, re.S)
        plain = re.sub(r"<aside.*?</aside>", "", text, flags=re.S)
        f = {}
        rows = []
        for b in bullets(plain):
            k = re.match(r"([A-Z][A-Za-z ]{1,20}):\s+(.*)", b)
            if k:
                f[k.group(1).lower()] = k.group(2)
            rows.append((k.group(1), k.group(2)) if k else ("", b))
        c = f.get("contract", "")
        cm = re.search(r"([A-Z][a-z]{2} \d{1,2}) (\$[\d.,]+) (?:call|put)", c)
        mk = re.search(r"mark \$([\d.,]+\d)", c)
        if not cm:
            continue
        plan = f.get("plan", "")
        stop = f.get("stop") or next(iter(re.findall(r"stop at 50% down \((\$[\d.,]+\d)\)", plan)), "")
        target = next(iter(re.findall(r"(?:\+50%|50% gain) \((\$[\d.,]+\d)\)", plan)), "")
        entry = f.get("entry") or next(iter(re.findall(r"^(enter [^.]+)", plan, re.I)), "")
        found.append(dict(t=m.group(1), side=m.group(2).lower(), tier=m.group(3), exp=cm.group(1), strike=cm.group(2),
                          cost=round(float(mk.group(1).replace(",", "")) * 100) if mk else None,
                          dte=next(iter(re.findall(r"(\d+) days", c)), ""), why=f.get("why", ""), entry=entry, stop=stop,
                          target=target, inputs=f.get("inputs", ""), rows=rows, aside=aside.group(0) if aside else ""))
    return found


INPUTS = [("Screener", "screener"), ("News", "news"), ("Market", "market"), ("Sectors", "sector"), ("Whales", "whales")]


def input_dots(s):
    if not s:
        return ""
    out = ""
    for name, key in INPUTS:
        m = re.search(key + r"s?\s+(yes|no|mixed|unavailable)", s, re.I)
        v = m.group(1).lower() if m else "unavailable"
        out += f'<span class="in {v}" title="{name}: {v}"><i></i>{name}<em class="sr">: {v}</em></span>'
    return f'<div class="ins">{out}</div>'


def card(p):
    tier = "Core" if re.search(r"\bcore\b|cleared", p["tier"], re.I) else ("Niche" if re.search("niche", p["tier"], re.I) else "Tactical")
    tags = f'<span class="tag">{tier}</span>'
    if re.search("caution", p["tier"], re.I):
        tags += '<span class="tag warn">Half size</span>'
    nums = [("Cost", f'${p["cost"]:,}' if p["cost"] else "n/a")]
    sm = re.match(r"\$[\d.,]*\d", p["stop"])
    if sm:
        nums.append(("Stop", sm.group(0)))
    if p["target"]:
        nums.append(("Take profit", p["target"]))
    facts = "".join(f"<div><span>{k}</span><b>{v}</b></div>" for k, v in nums)
    rows = "".join(f"<li>{'<b class=k>' + html.escape(k) + '</b> ' if k else ''}{inline(v)}</li>" for k, v in p["rows"] if k.lower() != "inputs")
    entry = f'<p class="entry"><b>When</b> {inline(p["entry"][0].upper() + p["entry"][1:])}</p>' if p["entry"] else ""
    aside = p["aside"].replace("<aside", "<div").replace("</aside>", "</div>")
    q = html.escape(f'Is the {p["t"]} {p["strike"]} {p["side"]} expiring {p["exp"]} still a good trade right now?', quote=True)
    return f'''<article class="pick {p["side"]}" data-side="{p["side"]}">
<header><h3>{p["t"]}</h3><span class="side">{p["side"]}</span>{tags}<span class="ct">{p["strike"]} &middot; {p["exp"]}{" &middot; " + p["dte"] + " days" if p["dte"] else ""}</span></header>
<div class="nums">{facts}</div>
{entry}{input_dots(p["inputs"])}
<details><summary>Why, and what it could make</summary><ul>{rows}</ul>{aside}<button type="button" class="askit" data-q="{q}">Ask about this</button></details>
</article>'''


def regime(body):
    gate = next((bullets(t) for h, t in sections(body) if re.match(r"market gate", h, re.I)), None)
    if gate is None:
        cat = next((bullets(t) for h, t in sections(body) if re.match(r"today.s catalysts", h, re.I)), [])
        gate = [b for b in cat if "200 day" in b or "PM" in b or "AM" in b][:3]
    joined = " ".join(gate)
    if re.search(r"caution", joined, re.I):
        level = ("caution", "Caution: calls at half size")
    elif re.search(r"no calls|more than 3% (below|under)", joined, re.I):
        level = ("stop", "No calls today")
    elif re.search(r"200 day", joined) and re.search(r"above", joined, re.I):
        level = ("go", "Market is OK for calls")
    else:
        level = ("none", "Market check")
    return level, gate


CSS_JS_V = "6"


def latest(kinds):
    files = sorted(f for f in ARCH.glob("20*-*.md") if f.stem[11:] in kinds)
    if not files:
        return None
    day = files[-1].name[:10]
    for k in kinds:
        f = ARCH / f"{day}-{k}.md"
        if f.exists():
            meta, body = read_page(f)
            return dict(day=day, kind=k, meta=meta, body=body, url=f"archive/{day}-{k}.html")


def nice(day):
    return datetime.strptime(day, "%Y-%m-%d").strftime("%a, %b %d").replace(" 0", " ")


def stamp(p):
    t = p["meta"].get("updated", "")
    return f'<span class="stamp" data-day="{p["day"]}">{LABEL[p["kind"]]} &middot; {nice(p["day"])}{" &middot; " + html.escape(t) if t else ""}</span>'


# Usual publish times. Keep in step with the scheduled runs.
SCHED = {
    "PICKS": "8:25, 9:50 and 10:30 AM, 12:00, 1:30, 2:00 and 3:15 PM", "NEWS": "7:10 and 10:30 AM, 12:00, 1:30, 2:00 and 3:15 PM",
    "SECTORS": "7:10 AM", "WHALES": "7:10 and 10:30 AM, 12:00, 1:30, 2:00, 3:15 and 4:20 PM",
}


def sched(key):
    return f'<p class="sched">Updates around {SCHED[key]} ET on market days</p>'


def panel(id_, title, p, empty):
    if not p:
        inner = f'<p class="empty">{empty}</p>'
    else:
        inner = f'<div class="ph"><h2>{title}</h2>{stamp(p)}</div>{sched(id_.upper())}<div class="prose">{md(p["body"])}</div>'
    return f'<section class="panel" id="{id_}" role="tabpanel" aria-labelledby="t-{id_}">{inner}</section>'


def build_id(pages):
    """Newest publish time as a number, so an open page can tell when it is out of date."""
    best = 0
    for p in pages:
        m = p and re.search(r"(\d+):(\d\d) ([AP])M", p["meta"].get("updated") or "")
        if m:
            h = int(m[1]) % 12 + (12 if m[3] == "P" else 0)
            best = max(best, int(p["day"].replace("-", "") + f"{h:02d}{m[2]}"))
    return str(best)


def build_home():
    p = latest(["verdict", "premarket"])
    ps = picks(p["body"]) if p else []
    (lv, lvtext), gate = regime(p["body"]) if p else (("none", "Market check"), [])
    lead = next((bullets(t) for h, t in sections(p["body"]) if re.match(r"best available", h, re.I)), []) if p else []
    cards = "\n".join(card(x) for x in ps) or '<p class="empty">Nothing passed the rules in this run. The full log says why.</p>'
    calls = sum(x["side"] == "call" for x in ps)
    whales = latest(["whales"])
    page = (ROOT / "home.template.html").read_text(encoding="utf-8")
    rep = {
        "V": CSS_JS_V, "BUILD": build_id([p, whales, latest(["news"]), latest(["sectors"])]), "LEVEL": lv, "LEVELTEXT": lvtext, "GATE": "".join(f"<li>{inline(b)}</li>" for b in gate),
        "STAMP": stamp(p) if p else "", "SCHED": sched("PICKS"), "LEAD": "".join(f"<li>{inline(b)}</li>" for b in lead),
        "ALL": str(len(ps)), "CALLS": str(calls), "PUTS": str(len(ps) - calls), "CARDS": cards,
        "LOG": p["url"] if p else "archive/",
        "NEWS": panel("news", "Market news", latest(["news"]), "The first news digest arrives with the next morning run."),
        "SECTORS": panel("sectors", "Sector outlook", latest(["sectors"]), "The first sector outlook arrives with the next morning run."),
        "WHALES": panel("whales", "Unusual Whales", whales, "The first flow summary arrives with the next run."),
    }
    for k, v in rep.items():
        page = page.replace("{{" + k + "}}", v)
    (ROOT / "index.html").write_text(page, encoding="utf-8")


def build_log():
    days = {}
    for f in ARCH.glob("20*-*.md"):
        if f.stem[11:] in LABEL:
            days.setdefault(f.name[:10], []).append(f.stem[11:])
    rows = ""
    for d in sorted(days, reverse=True):
        links = "".join(f'<a href="{d}-{k}.html">{LABEL[k]}</a>' for k in ORDER if k in days[d])
        rows += f'<div class="runrow"><span class="d">{nice(d)}</span>{links}</div>\n'
    (ARCH / "index.md").write_text(
        "---\nlayout: default\ntitle: Daily log\n---\n\n<p class=\"eyebrow\">Daily log</p>\n\n# Every run, newest first\n\n"
        f'<div class="runlist">\n{rows}</div>\n', encoding="utf-8")


def main(a):
    if a[:1] == ["build"] and len(a) == 1:
        build_home(); build_log()
        return 0
    if a[:1] != ["publish"] or len(a) != 4:
        print(__doc__, file=sys.stderr)
        return 1
    now = datetime.now(ZoneInfo("America/New_York")).strftime("%I:%M %p ET").lstrip("0")
    try:
        publish(a[1], a[2], Path(a[3]).read_text(encoding="utf-8"), os.environ.get("DESK_SOURCE", "mac"), now)
    except Refused as e:
        print(f"REFUSED: {e}. Nothing published.", file=sys.stderr)
        return 2
    build_home(); build_log()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
