#!/usr/bin/env python3
"""Daily calls/puts scanner (built 2026-12-13 from options-desk/backtest/multi_signal.py).

STRATEGY (rebuilt 2026-12-13): "Oil Drop Swing". Trade only when the oil regime says so.
  ON     : WTI down 10%+ over 5 sessions -> buy calls (or shares) on uptrend names, oil sensitive first, hold <= 5 days
  ARMED  : WTI down 7 to 10% over 5 sessions -> build watchlist, set alerts, no entries yet
  OFF    : anything else -> no new strategy trades
Honest status: best signal in the backtest but NOT fully proven. Full rules backtest: backtest/oil_drop_swing.py (2026-12-14). Holdout 2022-26 excess +0.85%/5d (CI above zero),
dev 2016-21 +0.13% (CI crosses zero). Only 34 oil drop episodes since 2016 (about 3 a year).

Most promising signal from the backtest (dev 2016-21, holdout 2022-26):
  TESTED  : stock in an uptrend (above rising 50 day) AND crude oil down 10%+ in 5 days  -> calls
            (5 day excess vs SPY +0.85% holdout, modeled calls +7 to +11% a trade; stronger in Consumer Discretionary)
Context only (no proven edge, shown so you can judge): TradingView style rating, sector rank,
news/earnings gaps, Barchart flow hits, VIX/rates regime. Puts: shares edge exists when SPY is
below its 200 day, but modeled puts still lost about 7% a trade, so puts are flagged WATCH only.

Live layers that could not be backtested: news headlines, upcoming earnings (hard exclude if
inside 8 days: the backtest's earnings "edge" is a constant IV artifact), Barchart flow log.

Usage: python3 scanner.py [--top 15]   -> prints report and writes reports/YYYY-MM-DD.md
"""
import argparse, datetime as dt, glob, json, os, warnings
import numpy as np, pandas as pd, yfinance as yf
warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.expanduser("~/.cache/options-backtest")
FLOW = os.path.expanduser("~/options-desk/flow-log/data")
EXTRA = ["ABNB", "LYV", "TKO", "VIK", "NCLH", "RCL", "SPHR", "CNK", "IMAX", "DKNG", "PLTR", "TSLA",
         "MU", "MP", "UEC", "NXE", "HOOD", "COIN", "MSTR", "SMCI", "RIVN", "SOFI", "AFRM", "RBLX"]
ETF = {"Information Technology": "XLK", "Financials": "XLF", "Energy": "XLE", "Health Care": "XLV",
       "Consumer Discretionary": "XLY", "Consumer Staples": "XLP", "Industrials": "XLI", "Materials": "XLB",
       "Utilities": "XLU", "Real Estate": "XLRE", "Communication Services": "XLC"}
BORING = {"Utilities", "Consumer Staples", "Real Estate"}
# Fuel is a top cost or consumer travel spend is the driver: these react most to an oil drop (context, not separately tested)
OIL_SENSITIVE = {"AAL", "DAL", "UAL", "LUV", "ALK", "JBLU", "CCL", "RCL", "NCLH", "VIK", "ABNB", "BKNG", "EXPE",
                 "MAR", "HLT", "H", "WYNN", "LVS", "MGM", "CZR", "LYV", "TKO", "SPHR", "CNK", "IMAX", "FUN",
                 "DKNG", "UBER", "LYFT", "FDX", "UPS", "CHRW", "JBHT", "ODFL", "SAIA"}
EXTRA = sorted(set(EXTRA) | OIL_SENSITIVE)


def tv_rating(c, h, l):
    mas = [c.rolling(p).mean() for p in (10, 20, 30, 50, 100, 200)] + [c.ewm(span=p, adjust=False).mean() for p in (10, 20, 30, 50, 100, 200)]
    ma_r = sum(np.sign(c - m) for m in mas) / 12
    d = c.diff(); up = d.clip(lower=0).ewm(alpha=1/14, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean()
    rsi = 100 - 100 / (1 + up / dn.replace(0, np.nan))
    macd = c.ewm(span=12, adjust=False).mean() - c.ewm(span=26, adjust=False).mean()
    st = 100 * (c - l.rolling(14).min()) / (h.rolling(14).max() - l.rolling(14).min())
    osc = (np.sign(macd - macd.ewm(span=9, adjust=False).mean()) + np.sign(c / c.shift(10) - 1)
           + np.where((rsi < 30) & (d > 0), 1, np.where((rsi > 70) & (d < 0), -1, 0))
           + np.where((st < 20) & (st > st.shift()), 1, np.where((st > 80) & (st < st.shift()), -1, 0))) / 4
    return (ma_r + osc) / 2, rsi


def regime():
    m = yf.download(["SPY", "^VIX", "CL=F", "^TNX"] + list(ETF.values()), period="1y", progress=False, auto_adjust=True)["Close"].ffill()
    spy, vix, oil, tnx = m["SPY"], m["^VIX"], m["CL=F"], m["^TNX"]
    r = {"spy": spy.iloc[-1], "spy200": spy.rolling(200).mean().iloc[-1], "vix": vix.iloc[-1],
         "oil": oil.iloc[-1], "oil5d": oil.iloc[-1] / oil.iloc[-6] - 1, "tnx": tnx.iloc[-1], "tnx5d": tnx.iloc[-1] - tnx.iloc[-6],
         "asof": str(spy.index[-1].date())}
    s20 = {e: m[e].iloc[-1] / m[e].iloc[-21] - 1 for e in ETF.values()}
    r["sector_rank"] = {e: i + 1 for i, (e, _) in enumerate(sorted(s20.items(), key=lambda x: -x[1]))}
    o5 = (oil / oil.shift(5) - 1).dropna()
    r["oil_drop"] = r["oil5d"] <= -0.10
    # hold window: a signal day inside the last 5 sessions still counts (backtest held 5 days from each signal day)
    r["days_since_signal"] = next((i for i, x in enumerate(o5.iloc[::-1].iloc[:5]) if x <= -0.10), None)
    r["oil_state"] = "ON" if r["oil_drop"] else ("ARMED" if r["oil5d"] <= -0.07 else "OFF")
    r["oil_needed"] = oil.iloc[-5] * 0.90  # price that turns the signal ON tomorrow
    return r


def flow_hits():
    files = sorted(glob.glob(f"{FLOW}/*.csv"))
    if not files: return {}, None
    last = files[-1].split("/")[-1][:10]
    hits = {}
    for f in [x for x in files if x.split("/")[-1].startswith(last)]:
        page = f.split("_", 1)[1][:-4]
        for row in pd.read_csv(f, header=None).itertuples(index=False):
            hits.setdefault(str(row[0]), set()).add(f"{page}:{row[5]} {row[6]}")
    return hits, last


def earnings_soon(t, days=8):
    try:
        cal = yf.Ticker(t).calendar
        ed = cal.get("Earnings Date") if isinstance(cal, dict) else None
        if ed:
            d0 = pd.Timestamp(ed[0]).date()
            return d0 if 0 <= (d0 - dt.date.today()).days <= days else None
    except Exception:
        pass
    return None


def headlines(t, k=2):
    try:
        out = []
        for n in (yf.Ticker(t).news or [])[:k]:
            c = n.get("content", n)
            out.append(c.get("title", "")[:110])
        return out
    except Exception:
        return []


def best_contract(t, call, spot):
    """Nearest the money monthly 30 to 60 DTE passing the rulebook gates, else None."""
    try:
        tk = yf.Ticker(t)
        today = dt.date.today()
        exps = [e for e in tk.options if 30 <= (dt.date.fromisoformat(e) - today).days <= 60
                and 15 <= dt.date.fromisoformat(e).day <= 21 and dt.date.fromisoformat(e).weekday() == 4]
        for e in exps:
            ch = tk.option_chain(e).calls if call else tk.option_chain(e).puts
            ch = ch[(ch.openInterest >= 500) & (ch.bid > 0)]
            if ch.empty: continue
            row = ch.iloc[(ch.strike - spot).abs().argsort()[:1]].iloc[0]
            mid = (row.bid + row.ask) / 2; spr = (row.ask - row.bid) / mid
            return {"exp": e, "strike": float(row.strike), "mid": round(mid, 2), "spread": spr,
                    "iv": float(row.impliedVolatility), "oi": int(row.openInterest),
                    "pass": spr <= 0.03 and row.impliedVolatility < 0.45}
    except Exception:
        pass
    return None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--top", type=int, default=12); a = ap.parse_args()
    sec = pd.read_csv(f"{CACHE}/sp500.csv").set_index("Symbol")["GICS Sector"]
    uni = sorted(set(sec.index.str.replace(".", "-")) | set(EXTRA))
    R = regime(); flow, flow_day = flow_hits()
    px = yf.download(uni, period="15mo", progress=False, auto_adjust=True, threads=True)
    C, H, L, O, V = (px[k] for k in ("Close", "High", "Low", "Open", "Volume"))
    rows = []
    for t in uni:
        c = C[t].dropna()
        if len(c) < 210: continue
        h, l, v = H[t].reindex(c.index), L[t].reindex(c.index), V[t].reindex(c.index)
        s50 = c.rolling(50).mean(); tv, rsi = tv_rating(c, h, l)
        sector = sec.get(t.replace("-", "."), "Other")
        if sector in BORING: continue
        upt = c.iloc[-1] > s50.iloc[-1] and s50.iloc[-1] > s50.iloc[-11]
        dnt = c.iloc[-1] < s50.iloc[-1] and s50.iloc[-1] < s50.iloc[-11]
        near_high = c.iloc[-3:].max() >= c.iloc[-252:].max()
        gap = O[t].iloc[-1] / c.iloc[-2] - 1; rv = v.iloc[-1] / v.iloc[-21:-1].mean()
        srank = R["sector_rank"].get(ETF.get(sector, ""), None)
        score, tags = 0.0, []
        if upt and R["oil_drop"]:
            score += 3; tags.append("TESTED: uptrend+oil drop")
            if sector == "Consumer Discretionary": score += 1; tags.append("cons disc")
        if upt and t in OIL_SENSITIVE:
            score += 1 if R["oil_state"] != "OFF" else 0.5; tags.append("oil sensitive")
        if upt and not near_high: score += 0.5
        if tv.iloc[-1] > 0.5: score += 0.5; tags.append(f"TV {tv.iloc[-1]:+.2f}")
        if srank and srank <= 3: score += 0.5; tags.append(f"sector #{srank}")
        if abs(gap) >= 0.04 and rv >= 3: tags.append(f"news gap {gap:+.1%} {rv:.0f}x vol")
        if t in flow: score += 0.5; tags.append("flow: " + "; ".join(sorted(flow[t]))[:60])
        side = "CALL" if upt and not near_high else ("PUT (watch)" if dnt and R["spy"] < R["spy200"] and 40 <= rsi.iloc[-1] <= 55 else None)
        trig = h.iloc[-1]  # entry trigger: take out the prior session high
        stop = max(trig * 0.95, l.iloc[-10:].min())  # shares stop: 10 day low or -5%, whichever is tighter
        if side: rows.append(dict(t=t, side=side, sector=sector, px=c.iloc[-1], vs50=c.iloc[-1] / s50.iloc[-1] - 1,
                                  rsi=rsi.iloc[-1], score=score, tags=tags, trig=trig, stop=stop))
    df = pd.DataFrame(rows).sort_values("score", ascending=False)
    calls = df[df.side == "CALL"].head(a.top * 2); puts = df[df.side != "CALL"].sort_values("vs50").head(5)
    out = []
    for _, r in calls.iterrows():
        e = earnings_soon(r.t)
        if e: continue  # never hold an option through earnings
        r = r.to_dict(); r["contract"] = best_contract(r["t"], True, r["px"]); r["news"] = headlines(r["t"])
        out.append(r)
        if len(out) >= a.top: break

    st = R["oil_state"]; ds = R["days_since_signal"]
    spy_ok = R["spy"] > R["spy200"]
    action = {"ON": ("OIL SIGNAL ON: buy the top calls that pass the gates (shares if they fail). Hold 5 days max." if spy_ok else
                     "OIL SIGNAL ON, SPY BELOW 200 DAY: SHARES ONLY (oil drop calls lost about 13% a trade below the 200 day). Hold 5 days max."),
              "ARMED": f"ARMED: oil is close. Set alerts on the top names now. Signal turns ON if WTI closes at or below ${R['oil_needed']:.2f} tomorrow.",
              "OFF": f"OFF: no new strategy trades. Watchlist only. WTI must close at or below ${R['oil_needed']:.2f} tomorrow to turn ON."}[st]
    if st != "ON" and ds is not None:
        action += f" (A signal fired {ds} sessions ago: positions opened then are still inside their 5 day window.)"
    L_ = [f"# Oil Drop Swing scanner {dt.date.today()} (data as of {R['asof']})", "",
          f"**{action}**", "",
          "## Regime",
          f"* SPY {R['spy']:.2f} vs 200 day {R['spy200']:.2f}: {'ABOVE' if R['spy'] > R['spy200'] else 'BELOW (calls lost money here in the holdout, size down)'}",
          f"* Oil {R['oil']:.2f}, 5 day {R['oil5d']:+.1%}: {st} (ON at 10% drop, ARMED at 7%)",
          f"* VIX {R['vix']:.1f} · 10 year {R['tnx']:.2f}% ({R['tnx5d']*100:+.0f} bp in 5 days)",
          f"* Barchart flow log: {flow_day or 'no data yet'}", "",
          "## Calls (earnings inside 8 days removed)", "",
          "| Ticker | Sector | Price | vs 50d | RSI | Score | Trigger / Stop | Contract | Why |", "|---|---|---|---|---|---|---|---|---|"]
    for r in out:
        k = r["contract"]
        ks = (f"{k['exp']} {k['strike']:g}C ${k['mid']} spr {k['spread']:.0%} IV {k['iv']:.0%} OI {k['oi']} {'PASS' if k['pass'] else 'fails gates'}"
              if k else "no liquid monthly, use shares")
        L_.append(f"| {r['t']} | {r['sector']} | {r['px']:.2f} | {r['vs50']:+.1%} | {r['rsi']:.0f} | {r['score']:.1f} | {r['trig']:.2f} / {r['stop']:.2f} | {ks} | {', '.join(r['tags'])} |")
    L_ += ["", "### Headlines"] + [f"* **{r['t']}**: " + " / ".join(r["news"]) for r in out if r["news"]]
    L_ += ["", "## Puts (watch only: puts lost about 7% a trade in the backtest)"]
    L_ += [f"* {r.t} {r.sector} {r.px:.2f} ({r.vs50:+.1%} vs 50d, RSI {r.rsi:.0f})" for r in puts.itertuples()]
    L_ += ["", "Exits. Calls: +50% or 5 trading days, stop at 50% of premium. Shares: +8%, the stop shown, or 5 trading days.",
           "Size: calls 2 to 3% of the account in premium, shares 5 to 8%. Up to 4 new positions on every ON day (re-check each day the signal stays on).",
           "Only the oil signal has backtest support; oil sensitive, TV, sector and flow tags are context."]
    txt = "\n".join(L_)
    os.makedirs(f"{HERE}/reports", exist_ok=True)
    open(f"{HERE}/reports/{dt.date.today()}.md", "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
