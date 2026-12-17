#!/usr/bin/env python3
"""Dividend capture scanner (built 2026-12-17) for the $100 proof of concept in Peter's email.

Lists stocks whose next ex-dividend date falls in the next N days, with the last day to buy, the sell date,
the dividend per share and what a fixed dollar amount in fractional shares would collect.
  Last day to buy = the session before the ex-date (T+1 settlement). Own it at that day's close.
  Sell on or after the ex-date. Expect the price to open lower by about the dividend.
Run backtest/dividend_capture.py first: it says whether there is any edge after the ex-date drop.

Dates come from Yahoo and can be stale or estimated: confirm each one against the company's press release.

Usage: python3 dividend_scanner.py [--universe plan|sp500] [--days 14] [--budget 100] [--cache ~/.cache/options-backtest]
       -> prints and writes reports/dividends-YYYY-MM-DD.md
"""
import argparse, datetime as dt, os
import pandas as pd, yfinance as yf

PLAN = ["MO", "CSCO", "JPM", "VZ", "PG", "IBM", "AMGN", "CVX", "MMM", "JNJ", "NKE", "HD", "MRK",
        "MCD", "GS", "KO", "UNH"]
HOLIDAYS = {"2026-12-25", "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31",
            "2027-06-18", "2027-07-05", "2027-09-06", "2027-11-25", "2027-12-24"}   # NYSE closures
HERE = os.path.dirname(os.path.abspath(__file__))


def prev_session(d):
    d -= dt.timedelta(days=1)
    while d.weekday() >= 5 or d.isoformat() in HOLIDAYS:
        d -= dt.timedelta(days=1)
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--universe", default="plan", choices=["plan", "sp500"])
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--budget", type=float, default=100.0)
    ap.add_argument("--cache", default=os.path.expanduser("~/.cache/options-backtest"))
    a = ap.parse_args()
    uni = PLAN if a.universe == "plan" else \
        pd.read_csv(f"{a.cache}/sp500.csv")["Symbol"].str.replace(".", "-").tolist()

    today = dt.date.today(); horizon = today + dt.timedelta(days=a.days)
    hist = yf.download(uni, period="6mo", auto_adjust=False, progress=False, threads=True)["Close"]
    sma50 = hist.rolling(50).mean()
    rows = []
    for t in uni:
        try:
            info = yf.Ticker(t).info
        except Exception:
            continue
        ts, amt = info.get("exDividendDate"), info.get("lastDividendValue")
        if not ts or not amt:
            continue
        ex = dt.datetime.fromtimestamp(ts, dt.timezone.utc).date()
        if not (today < ex <= horizon):
            continue
        price = info.get("currentPrice") or info.get("regularMarketPrice") or float(hist[t].dropna().iloc[-1])
        buy_by = prev_session(ex)
        if buy_by < today:
            continue
        trend = bool(hist[t].iloc[-1] > sma50[t].iloc[-1] > sma50[t].iloc[-11]) if t in hist else None
        rows.append(dict(t=t, buy_by=buy_by, ex=ex, div=float(amt), px=float(price), y=amt / price,
                         get=a.budget / price * amt, trend=trend))
    rows.sort(key=lambda r: (r["buy_by"], -r["y"]))

    L = [f"# Dividend capture scanner {today} ({a.universe}, next {a.days} days, ${a.budget:.0f} per trade)", "",
         "Own it at the close on Buy by. Sell on or after Ex-date. Confirm every date with the company first.", "",
         "| Ticker | Buy by (close) | Ex-date (sell on/after) | Dividend/sh | Price | Yield per capture | "
         f"Dividend on ${a.budget:.0f} | Above rising 50d |", "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['t']} | {r['buy_by']:%a %b %d} | {r['ex']:%a %b %d} | ${r['div']:.4g} | ${r['px']:.2f} | "
                 f"{r['y']:.2%} | ${r['get']:.2f} | {'yes' if r['trend'] else 'no'} |")
    if not rows:
        L.append("| none | | | | | | | |")
    L += ["", "Expect the stock to open lower by about the dividend on the ex-date. Held under 61 days, the "
          "dividend is non-qualified (ordinary income)."]
    out = "\n".join(L)
    print(out)
    os.makedirs(f"{HERE}/reports", exist_ok=True)
    open(f"{HERE}/reports/dividends-{today}.md", "w").write(out + "\n")


if __name__ == "__main__":
    main()
