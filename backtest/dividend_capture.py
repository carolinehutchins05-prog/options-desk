#!/usr/bin/env python3
"""Backtest of dividend capture (2026-12-17), the idea in Peter's email: buy a dividend stock just before the
ex-date, hold a few days, sell, keep the dividend.

Rules fixed before results were seen. Same conventions as four_ideas.py:
  dev 2016 to 2021, holdout 2022 onward, CIs bootstrap whole MONTHS (trades in the same month share one market).
  Prices are UNADJUSTED (auto_adjust=False), otherwise the ex-date drop is hidden inside the adjusted series.
  Entry: close of the last day to buy (the session before the ex-date, T+1 settlement).
  Exits tested:  ex_open  = open on the ex-date (the fastest exit the plan allows)
                 ex_close = close on the ex-date
                 hold3    = close 2 sessions after the ex-date (Peter's "hold 3 to 4 days")
  Trade return = (exit - entry + dividend) / entry - cost.  Cost = round trip spread, default 0.10%
  (large caps, fractional shares at a broker with no commission). Excess = trade return minus SPY total return
  over the same window, so "it went up because the market went up" does not count.
  Variants: all payers; yield per capture >= 1% (the high payers in Matt's plan: MO, VZ, NKE); trend gate
  (close above a rising 50 day average, the desk's call gate).
Biases: current S&P 500 members (survivorship flatters longs). Dividends are pre-tax; a capture held under 61 days
is a non-qualified dividend taxed as ordinary income, which this does not model.

Usage: python3 dividend_capture.py <cache dir with sp500.csv> [--universe sp500|plan] [--cost 0.001]
Writes dividend_capture_results.json and dividend_capture_trades.csv next to this file.
"""
import argparse, json, os
import numpy as np, pandas as pd, yfinance as yf

PLAN = ["MO", "CSCO", "JPM", "VZ", "PG", "IBM", "AMGN", "CVX", "MMM", "JNJ", "NKE", "HD", "MRK",
        "MCD", "GS", "KO", "UNH"]          # Matt's plan legs plus the alternatives it names
HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("cache"); ap.add_argument("--universe", default="sp500", choices=["sp500", "plan"])
ap.add_argument("--cost", type=float, default=0.001)
a = ap.parse_args()
rng = np.random.default_rng(21)

if a.universe == "plan":
    uni = PLAN
else:
    uni = pd.read_csv(f"{a.cache}/sp500.csv")["Symbol"].str.replace(".", "-").tolist()

pk = f"{a.cache}/divcap_{a.universe}.pkl"
if os.path.exists(pk):
    px = pd.read_pickle(pk)
else:
    px = yf.download(uni + ["SPY"], start="2015-06-01", auto_adjust=False, actions=True,
                     progress=False, threads=True, group_by="column")
    px.to_pickle(pk)

O, C, D = px["Open"], px["Close"], px["Dividends"].fillna(0)
spy_tr = px["Adj Close"]["SPY"]                     # SPY total return benchmark
dates = C.index; n = len(dates)
sma50 = C.rolling(50).mean()
upt = (C > sma50) & (sma50 > sma50.shift(10))

rows = []
for t in [t for t in uni if t in C.columns]:
    ex_idx = np.nonzero((D[t] > 0).values)[0]
    for k in ex_idx:
        if k < 51 or k + 2 >= n: continue
        e = C[t].iat[k - 1]; div = D[t].iat[k]
        if not (e > 0) or np.isnan(e): continue
        r = {"ticker": t, "ex_date": dates[k].date().isoformat(), "entry": e, "div": div,
             "yield": div / e, "trend": bool(upt[t].iat[k - 1])}
        for name, px_exit, j in (("ex_open", O[t].iat[k], k), ("ex_close", C[t].iat[k], k),
                                  ("hold3", C[t].iat[k + 2], k + 2)):
            ret = (px_exit - e + div) / e - a.cost
            spy = spy_tr.iat[j] / spy_tr.iat[k - 1] - 1 if name != "ex_open" else 0.0
            r[name] = ret; r[name + "_xs"] = ret - spy
        rows.append(r)

T = pd.DataFrame(rows).dropna()
T["month"] = T["ex_date"].str[:7]
T.to_csv(f"{HERE}/dividend_capture_trades_{a.universe}.csv", index=False)


def boot(d, col, B=2000):
    g = d.groupby("month")[col].agg(["sum", "count"])
    s, c = g["sum"].values, g["count"].values
    idx = rng.integers(0, len(g), (B, len(g)))
    m = s[idx].sum(1) / c[idx].sum(1)
    return [round(float(np.percentile(m, 2.5)) * 100, 3), round(float(np.percentile(m, 97.5)) * 100, 3)]


def summary(d):
    out = {"trades": int(len(d))}
    for col in ("ex_open", "ex_close", "ex_close_xs", "hold3", "hold3_xs"):
        out[col] = {"mean_%": round(d[col].mean() * 100, 3), "median_%": round(d[col].median() * 100, 3),
                    "win_rate": round(float((d[col] > 0).mean()), 3), "ci95_%": boot(d, col)}
    out["avg_yield_%"] = round(d["yield"].mean() * 100, 3)
    return out


res = {"universe": a.universe, "cost_round_trip": a.cost, "tickers": int(T["ticker"].nunique())}
halves = {"dev_2016_2021": T[(T.ex_date >= "2016") & (T.ex_date < "2022")], "holdout_2022_on": T[T.ex_date >= "2022"]}
variants = {"all": lambda d: d, "yield_1pct_plus": lambda d: d[d["yield"] >= 0.01], "trend_gate": lambda d: d[d.trend]}
for h, dh in halves.items():
    res[h] = {v: summary(f(dh)) for v, f in variants.items()}
json.dump(res, open(f"{HERE}/dividend_capture_results_{a.universe}.json", "w"), indent=1)

print(f"Dividend capture backtest, {a.universe}, {res['tickers']} tickers, cost {a.cost:.2%} round trip")
print("Mean return per trade, % (dividend included). xs = minus SPY over the same days.\n")
print(f"{'half':18}{'variant':17}{'n':>6}{'yield':>7}{'ex_open':>9}{'ex_close':>9}{'xs':>7}{'hold3':>8}{'xs':>7}{'win3':>6}")
for h in halves:
    for v in variants:
        s = res[h][v]
        if not s["trades"]: continue
        print(f"{h:18}{v:17}{s['trades']:>6}{s['avg_yield_%']:>7.2f}{s['ex_open']['mean_%']:>9.3f}"
              f"{s['ex_close']['mean_%']:>9.3f}{s['ex_close_xs']['mean_%']:>7.3f}{s['hold3']['mean_%']:>8.3f}"
              f"{s['hold3_xs']['mean_%']:>7.3f}{s['hold3']['win_rate']:>6.0%}")
print("\nA mean near zero means the price drop on the ex-date cancels the dividend: no edge, only tax drag.")
