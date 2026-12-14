#!/usr/bin/env python3
"""Backtest of four untested ideas (2026-12-14): momentum, post earnings drift, short term reversal, seasonality.

Rules fixed before results were seen. Same conventions as multi_signal.py / oil_drop_swing.py:
  entry next open after the signal day, outcome = stock return minus SPY over the hold, dev 2016 to 2021,
  holdout 2022 onward, CIs bootstrap whole MONTHS (trades in the same month share one market).
  Calls: Black Scholes, IV = 30 day realized x 1.15, delta 0.525, 3% spread, IV gate 45%.
    5 day hold  : 45 DTE, +50% target, 50% stop, 5 day time stop (same as the desk)
    20 day hold : 60 DTE, +100% target, 50% stop, 20 day time stop
Biases: current S&P 500 members (survivorship flatters longs), modeled option prices, constant IV.

Usage: python3 four_ideas.py <cache dir with prices.pkl macro.pkl sp500.csv earnings_surprise.json>
"""
import json, sys
import numpy as np, pandas as pd
from scipy.special import ndtr, ndtri

CACHE = sys.argv[1]
R, HALF = 0.04, 0.015
rng = np.random.default_rng(21)
px = pd.read_pickle(f"{CACHE}/prices.pkl")
mac = pd.read_pickle(f"{CACHE}/macro.pkl")["Close"]
sec = pd.read_csv(f"{CACHE}/sp500.csv").set_index("Symbol")["GICS Sector"]
O, H, L, C = (px[k] for k in ("Open", "High", "Low", "Close"))
tick = [t for t in C.columns if t != "SPY"]
O, H, L, C = O[tick], H[tick], L[tick], C[tick]
dates = C.index; n = len(dates)
mac = mac.reindex(dates).ffill()
spy = mac["SPY"]

sma50, sma200 = C.rolling(50).mean(), C.rolling(200).mean()
upt50 = (C > sma50) & (sma50 > sma50.shift(10))
upt200 = (C > sma200) & (sma200 > sma200.shift(20))
rv30 = np.log(C / C.shift()).rolling(30).std() * np.sqrt(252)
valid = sma200.notna() & rv30.notna()
Oa, Ca, RV = O.values, C.values, rv30.values
SPYa = spy.values

def bs(S, K, T, v):
    d1 = (np.log(S/K) + (R + .5*v*v)*T) / (v*np.sqrt(T)); d2 = d1 - v*np.sqrt(T)
    return S*ndtr(d1) - K*np.exp(-R*T)*ndtr(d2)

def evaluate(sig, hold):
    dte, tgt, stp = (45, 0.5, 0.5) if hold == 5 else (60, 1.0, 0.5)
    m = (sig & valid).values & (np.arange(n) <= n - hold - 2)[:, None]
    ii, jj = np.nonzero(m)
    S0 = Oa[ii + 1, jj]
    xs = Ca[ii + hold, jj] / S0 - SPYa[ii + hold] / SPYa[ii + 1]
    v, T0 = RV[ii, jj] * 1.15, dte / 365
    with np.errstate(all="ignore"):
        K = S0 * np.exp(-(ndtri(0.525) * v * np.sqrt(T0)) + (R + .5*v*v) * T0)
        P0 = bs(S0, K, T0, v)
        V = np.column_stack([bs(Ca[ii + 1 + k, jj], K, T0 - (k + .75) / 252, v) for k in range(hold)])
    ev = (V >= (1 + tgt) * P0[:, None]) | (V <= (1 - stp) * P0[:, None])
    first = np.where(ev.any(1), ev.argmax(1), hold - 1)
    cr = V[np.arange(len(ii)), first] * (1 - HALF) / (P0 * (1 + HALF)) - 1
    cr[~((v > .05) & (v < .45) & (P0 > 0))] = np.nan
    return pd.DataFrame({"i": ii, "xs": xs, "call": cr})

def boot(d, col):
    d = d[np.isfinite(d[col])]
    if len(d) < 30: return None
    mo = dates[d.i.values].year * 12 + dates[d.i.values].month
    g = d.groupby(mo)[col]; s, c = g.sum().values, g.count().values
    bo = [s[p].sum() / c[p].sum() for p in (rng.integers(0, len(s), len(s)) for _ in range(1000))]
    return {"n": int(len(d)), "mean": float(d[col].mean()), "ci": [float(np.percentile(bo, 2.5)), float(np.percentile(bo, 97.5))],
            "win": float((d[col] > 0).mean())}

def split(d):
    yr = dates[d.i.values].year
    return {p: {c: boot(d[sel], c) for c in ("xs", "call")} for p, sel in (("dev", yr <= 2021), ("hold", yr >= 2022))}

# ---------------- 1. momentum ----------------
first_of_month = pd.Series(dates.month, index=dates).diff().fillna(1).ne(0).values
mon_mask = pd.DataFrame(np.repeat(first_of_month[:, None], len(tick), 1), index=dates, columns=tick)
def top_decile(x): return x.ge(x.quantile(0.9, axis=1), axis=0)
mom12 = C.shift(21) / C.shift(252) - 1
mom6 = C.shift(21) / C.shift(126) - 1

# ---------------- 2. post earnings drift ----------------
es = json.load(open(f"{CACHE}/earnings_surprise.json"))
pead_pos = pd.DataFrame(False, index=dates, columns=tick); pead_neg = pead_pos.copy(); pead_strong = pead_pos.copy()
recent_earn = pd.DataFrame(False, index=dates, columns=tick)
ix = {d: k for k, d in enumerate(dates)}
dv = dates.values
for t in tick:
    if t not in es: continue
    j = tick.index(t)
    for d, ses, sp in es[t]:
        k = np.searchsorted(dv, np.datetime64(d))
        if k >= n: continue
        react = k if ses == "am" else k + 1   # first session that trades on the news
        if react + 1 >= n: continue
        recent_earn.iloc[max(react - 1, 0):react + 5, j] = True
        if sp is None: continue
        rr = Ca[react, j] / Ca[react - 1, j] - SPYa[react] / SPYa[react - 1]
        if sp >= 10 and rr > 0: pead_pos.iat[react, j] = True     # signal at reaction day close, enter next open
        if sp >= 10 and rr >= 0.03: pead_strong.iat[react, j] = True
        if sp <= -10 and rr < 0: pead_neg.iat[react, j] = True

# ---------------- 3. short term reversal ----------------
r5 = C / C.shift(5) - 1
bottom5 = r5.le(r5.quantile(0.05, axis=1), axis=0)

# ---------------- 4. seasonality (stock level) ----------------
md = dates.month * 100 + dates.day
holiday_win = pd.Series((md >= 1115) & (md <= 1220), index=dates).values
cd = np.array([sec.get(t.replace("-", ".")) == "Consumer Discretionary" for t in tick])
hol_cd = pd.DataFrame(np.outer(holiday_win, cd), index=dates, columns=tick)
last_of_month = np.r_[first_of_month[1:], False]
tom = pd.DataFrame(np.repeat(last_of_month[:, None], len(tick), 1), index=dates, columns=tick)
every5 = pd.DataFrame(np.repeat((np.arange(n) % 5 == 0)[:, None], len(tick), 1), index=dates, columns=tick)

tests = {
    "BASE uptrend (50d), random day": (upt50 & every5, 5),
    "BASE uptrend (50d), 20 day hold": (upt50 & every5, 20),
    "1a momentum 12-1 top decile, monthly, 20d": (top_decile(mom12) & mon_mask, 20),
    "1b momentum 6-1 top decile, monthly, 20d": (top_decile(mom6) & mon_mask, 20),
    "1c momentum 12-1 top decile + uptrend, 5d": (top_decile(mom12) & upt50 & every5, 5),
    "2a PEAD surprise>=10% & up day, 5d": (pead_pos, 5),
    "2b PEAD surprise>=10% & up day, 20d": (pead_pos, 20),
    "2c PEAD surprise>=10% & beat SPY 3%+, 20d": (pead_strong, 20),
    "2d PEAD miss<=-10% & down day, 20d (avoid)": (pead_neg, 20),
    "3a reversal: 200d uptrend, worst 5% 5d, no earnings, 5d": (upt200 & bottom5 & ~recent_earn, 5),
    "3b reversal: 200d uptrend, down 10%+ in 5d, no earnings, 5d": (upt200 & (r5 <= -0.10) & ~recent_earn, 5),
    "4a holiday window Nov15-Dec20, cons disc uptrend, 5d": (hol_cd & upt50 & every5, 5),
    "4b holiday window Nov15-Dec20, cons disc uptrend, 20d": (hol_cd & upt50 & every5, 20),
    "4c turn of month (last day), uptrend, 5d": (tom & upt50, 5),
}
res = {k: split(evaluate(s, h)) for k, (s, h) in tests.items()}

# index level seasonality: no options, just average daily returns
ret = mac[["SPY", "XLY", "IWM"]].pct_change()
nxt = pd.Series(dates[1:].append(pd.DatetimeIndex([dates[-1]])), index=dates)
pre_hol = ((nxt - pd.Series(dates, index=dates)).dt.days > 1) & ~((pd.Series(dates.weekday, index=dates) == 4) & ((nxt - pd.Series(dates, index=dates)).dt.days == 3))
idx = {
    "SPY on day before a market holiday": (ret["SPY"].shift(-1)[pre_hol.values], ret["SPY"].shift(-1)[~pre_hol.values]),
    "XLY minus SPY, Nov15-Dec20": ((ret["XLY"] - ret["SPY"])[holiday_win], (ret["XLY"] - ret["SPY"])[~holiday_win]),
    "IWM minus SPY in January": ((ret["IWM"] - ret["SPY"])[dates.month == 1], (ret["IWM"] - ret["SPY"])[dates.month != 1]),
}
res["index_seasonality"] = {}
for k, (a, b) in idx.items():
    a, b = a.dropna(), b.dropna()
    yrs = a.groupby(a.index.year).mean()
    bo = [yrs.values[rng.integers(0, len(yrs), len(yrs))].mean() for _ in range(2000)]
    res["index_seasonality"][k] = {"in_window_daily": float(a.mean()), "other_daily": float(b.mean()),
                                   "ci_by_year": [float(np.percentile(bo, 2.5)), float(np.percentile(bo, 97.5))],
                                   "years_positive": f"{int((yrs > 0).sum())}/{len(yrs)}"}
json.dump(res, open("four_ideas_results.json", "w"), indent=2)

def f(s):
    if s is None: return "too few"
    return f"n={s['n']:>6} mean {s['mean']*100:+6.2f}% ci[{s['ci'][0]*100:+6.2f},{s['ci'][1]*100:+6.2f}] win {s['win']*100:3.0f}%"
for k, v in res.items():
    if k == "index_seasonality": continue
    print(f"\n{k}")
    for p in ("dev", "hold"):
        print(f"  {p:4s} vsSPY {f(v[p]['xs'])}\n       CALLS {f(v[p]['call'])}")
print("\nINDEX SEASONALITY (daily returns, CI bootstraps years)")
for k, v in res["index_seasonality"].items():
    print(f"  {k}: in window {v['in_window_daily']*100:+.3f}%/day vs {v['other_daily']*100:+.3f}% other, ci[{v['ci_by_year'][0]*100:+.3f},{v['ci_by_year'][1]*100:+.3f}], years positive {v['years_positive']}")
