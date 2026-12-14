#!/usr/bin/env python3
"""Shares scanner (built 2026-12-14) for the two signals that survived backtest/four_ideas.py in BOTH
2016 to 2021 and 2022 to 2026. SHARES ONLY: calls on these lost money in the backtest.

  EARNINGS BEAT : EPS surprise >= 10% AND the stock beat SPY by 3%+ on the first session after the report.
                  Backtest: buy next open, hold 20 trading days -> +0.76% / +0.80% vs SPY.
  MOMENTUM 6-1  : top 10% of S&P 500 by return from 126 to 21 sessions ago, picked on the first trading
                  day of each month, hold 20 trading days -> +0.75% / +1.16% vs SPY.

The backtest used no stop and no target, only the 20 day time exit. Utilities, Staples and Real Estate are
left out (Caroline's no boring stocks rule; the backtest included them).

Usage: python3 shares_scanner.py  -> prints and writes reports/shares-YYYY-MM-DD.md
"""
import datetime as dt, os, warnings
import numpy as np, pandas as pd, yfinance as yf
warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.expanduser("~/.cache/options-backtest")
BORING = {"Utilities", "Consumer Staples", "Real Estate"}


def earnings_info(t):
    """Most recent past report: (date, session am/pm, surprise %) or None."""
    try:
        e = yf.Ticker(t).get_earnings_dates(limit=8)
        e = e[e.index.tz_localize(None) <= pd.Timestamp.now()] if e.index.tz is not None else e[e.index <= pd.Timestamp.now()]
        if e.empty: return None
        x = e.index[0]; s = e.iloc[0].get("Surprise(%)")
        return (x.date(), "am" if x.hour < 12 else "pm", None if pd.isna(s) else float(s))
    except Exception:
        return None


def main():
    sec = pd.read_csv(f"{CACHE}/sp500.csv").set_index("Symbol")["GICS Sector"]
    sec.index = sec.index.str.replace(".", "-")
    uni = [t for t in sec.index if sec[t] not in BORING]
    px = yf.download(uni + ["SPY"], period="9mo", progress=False, auto_adjust=True, threads=True)
    C, O = px["Close"].ffill(), px["Open"]
    spy = C["SPY"]; C = C[uni]; dates = C.index
    asof = dates[-1].date()

    # ---------- earnings beat ----------
    r1 = C.pct_change().sub(spy.pct_change(), axis=0)   # daily return vs SPY
    beats = []
    for back in range(1, 4):                              # reaction day 1 to 3 sessions ago (index -1 is the latest)
        k = len(dates) - back
        for t in r1.columns[(r1.iloc[k] >= 0.03).values]:
            info = earnings_info(t)
            if not info: continue
            d, ses, sp = info
            react = np.searchsorted(dates.date, d) + (0 if ses == "am" else 1)
            if react != k or sp is None or sp < 10: continue
            beats.append(dict(t=t, sector=sec[t], report=d, surprise=sp, react=r1.iloc[k][t], px=C[t].iloc[-1],
                              late=back - 1, exit=(dates[k] + pd.tseries.offsets.BDay(21)).date()))
    beats = sorted(beats, key=lambda x: (x["late"], -x["surprise"]))

    # ---------- momentum 6-1 ----------
    mom = C.shift(21) / C.shift(126) - 1
    first_day = dates[dates.to_period("M") == dates[-1].to_period("M")][0]
    pick_row = mom.loc[first_day].dropna()
    top = pick_row[pick_row >= pick_row.quantile(0.9)].sort_values(ascending=False)
    since = {t: C[t].iloc[-1] / O[t].iloc[dates.get_loc(first_day) + 1] - 1 if dates.get_loc(first_day) + 1 < len(dates) else 0.0 for t in top.index}
    is_rebalance = dates[-1] == first_day
    next_month = "first trading day of " + (pd.Timestamp(asof) + pd.offsets.MonthBegin(1)).strftime("%B")

    L = [f"# Shares scanner {dt.date.today()} (prices as of {asof})", "",
         "Shares only, hold 20 trading days. Calls on these signals lost money in the backtest.", "",
         "## Earnings beats (surprise 10%+, beat SPY 3%+ on the reaction day)"]
    if beats:
        L += ["", "| Ticker | Sector | Price | EPS surprise | Reaction vs SPY | Timing | Exit by |", "|---|---|---|---|---|---|---|"]
        for b in beats:
            timing = "BUY TODAY (fresh)" if b["late"] == 0 else f"{b['late']} session(s) late, edge smaller"
            L.append(f"| {b['t']} | {b['sector']} | {b['px']:.2f} | +{b['surprise']:.0f}% | {b['react']:+.1%} | {timing} | {b['exit']} |")
    else:
        L.append("* None in the last 3 sessions.")
    L += ["", f"## Momentum 6-1, top 10% picked {first_day.date()} " + ("(REBALANCE DAY: buy today)" if is_rebalance else f"(next pick {next_month})"), "",
          "| Ticker | Sector | Price | 6-1 month return | Since pick day |", "|---|---|---|---|---|"]
    for t, m in top.head(25).items():
        L.append(f"| {t} | {sec[t]} | {C[t].iloc[-1]:.2f} | {m:+.0%} | {since[t]:+.1%} |")
    L += ["", f"{len(top)} names in the top 10%, top 25 shown.",
          "", "Rules: buy at the open, size 5 to 8% per position, sell after 20 trading days. The backtest used no stop;",
          "if you add one, keep it wide (about 10%) so normal noise doesn't knock you out. Edge is about +1% vs SPY",
          "per 20 day hold, so it only shows up across many trades."]
    txt = "\n".join(L)
    os.makedirs(f"{HERE}/reports", exist_ok=True)
    open(f"{HERE}/reports/shares-{dt.date.today()}.md", "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
