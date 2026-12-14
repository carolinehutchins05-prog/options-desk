#!/usr/bin/env python3
"""Backtest of the Catalyst Flow Swing strategy (2026-12-13).

Pre registered before any result was seen:
  * Dev period = signals 2016 to 2021, holdout = 2022 to Oct 2026. Nothing tuned on holdout.
  * Contract model: Black Scholes, IV = 30 day realized vol x 1.15, delta 0.525, 45 DTE,
    3% quoted spread (1.5% each way), +50% target, 50% stop on a close, 5 day time stop.
  * IV gate 45%. Calls skip if the stock made a 252 day high in the last 3 sessions.

What CANNOT be tested (no historical data): the dated catalyst (step 3) and the options
flow confirmation (step 4). This test measures the trend + entry + contract + exit rules only.
Same biases as run_backtest.py: current S&P 500 members (survivorship), modeled option prices.
"""
import json, sys
import numpy as np, pandas as pd
from scipy.special import ndtr, ndtri

R, HALF = 0.04, 0.015
rng = np.random.default_rng(7)
px = pd.read_pickle(sys.argv[1])
O, H, L, C = px["Open"], px["High"], px["Low"], px["Close"]
spy = C["SPY"]
tick = [t for t in C.columns if t != "SPY"]
O, H, L, C = O[tick], H[tick], L[tick], C[tick]
dates = C.index; n = len(dates)

sma20, sma50 = C.rolling(20).mean(), C.rolling(50).mean()
d = C.diff()
up = d.clip(lower=0).ewm(alpha=1/14, adjust=False).mean()
dn = (-d.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean()
rsi = 100 - 100 / (1 + up / dn.replace(0, np.nan))
hi252 = C.rolling(252).max()
rv30 = np.log(C / C.shift()).rolling(30).std() * np.sqrt(252)
rv10 = np.log(C / C.shift()).rolling(10).std() * np.sqrt(252)
valid = sma50.notna() & hi252.notna() & rv30.notna() & rsi.notna()

up_trend = (C > sma50) & (sma50 > sma50.shift(10))
dn_trend = (C < sma50) & (sma50 < sma50.shift(10))
near_high = C.rolling(3).max() >= hi252
# call entries
pullback = up_trend & (L <= sma20 * 1.01) & (C > sma20) & ~near_high
rng5 = (C.rolling(5).max() / C.rolling(5).min() - 1)
base_break = up_trend & (rng5.shift(1) < 0.06) & (C > C.shift(1).rolling(5).max()) & ~near_high
old_call = up_trend & (rsi >= 45) & (rsi <= 70) & ~near_high          # October rule, for comparison
# put entries: bounce into falling 20 day, not a flush
bounce = dn_trend & (H >= sma20) & (C < sma20) & (rsi >= 40) & (rsi <= 55) & (rv10 < rv30 * 1.3)
old_put = dn_trend & (rsi >= 30) & (rsi <= 55)
rand = pd.DataFrame(rng.random(C.shape) < 0.02, index=dates, columns=tick)

spy200 = (spy > spy.rolling(200).mean()).reindex(dates).fillna(False).values
Oa, Ca, HI, RV = O.values, C.values, hi252.values, rv30.values
last_i = n - 1 - 10

def bs(S, K, T, v, call):
    d1 = (np.log(S/K) + (R + .5*v*v)*T) / (v*np.sqrt(T)); d2 = d1 - v*np.sqrt(T)
    return S*ndtr(d1) - K*np.exp(-R*T)*ndtr(d2) if call else K*np.exp(-R*T)*ndtr(-d2) - S*ndtr(-d1)

def trades(sig, call, dte=45, delta=0.525, hold=5, target=0.5, stop=0.5):
    m = (sig & valid).values & (np.arange(n) <= last_i)[:, None]
    ii, jj = np.nonzero(m)
    S0, v, T0 = Oa[ii+1, jj], RV[ii, jj]*1.15, dte/365
    z = ndtri(delta) if call else ndtri(1-delta)
    with np.errstate(all="ignore"):
        K = S0*np.exp(-(z*v*np.sqrt(T0)) + (R+.5*v*v)*T0)
        P0 = bs(S0, K, T0, v, call)
    g = np.isfinite(S0) & np.isfinite(P0) & (P0 > 0) & (v > .05) & (v < .45)
    ii, jj, K, P0, v = ii[g], jj[g], K[g], P0[g], v[g]
    V = np.column_stack([bs(Ca[ii+1+k, jj], K, T0-(k+.75)/252, v, call) for k in range(hold)])
    ev = (V >= (1+target)*P0[:, None]) | (V <= (1-stop)*P0[:, None])
    first = np.where(ev.any(1), ev.argmax(1), hold-1)
    ret = V[np.arange(len(ii)), first]*(1-HALF)/(P0*(1+HALF)) - 1
    ok = np.isfinite(ret)
    return ret[ok], ii[ok]

def boot(r, ii, reps=1000):
    mo = (dates[ii].year*12 + dates[ii].month).values
    u, inv = np.unique(mo, return_inverse=True)
    s, c = np.bincount(inv, weights=r), np.bincount(inv).astype(float)
    o = [s[p].sum()/c[p].sum() for p in (rng.integers(0, len(u), len(u)) for _ in range(reps))]
    return [float(np.percentile(o, 2.5)), float(np.percentile(o, 97.5))]

def summ(r, ii):
    if len(r) < 50: return {"n": int(len(r))}
    srt = np.sort(r)
    return {"n": int(len(r)), "mean": float(r.mean()), "ci95": boot(r, ii), "win": float((r > 0).mean()),
            "worst10": float(srt[:len(srt)//10].mean())}

def split(r, ii, mask=None):
    yr = dates[ii].year
    out = {}
    for name, sel in (("dev", yr <= 2021), ("holdout", yr >= 2022)):
        if mask is not None: sel = sel & mask[ii]
        out[name] = summ(r[sel], ii[sel])
    return out

tests = {
    "calls_pullback": (pullback, True), "calls_base_break": (base_break, True),
    "calls_either": (pullback | base_break, True), "calls_old_rule": (old_call, True),
    "calls_random": (rand, True),
    "puts_bounce": (bounce, False), "puts_old_rule": (old_put, False), "puts_random": (rand, False),
}
res = {}
for k, (sig, call) in tests.items():
    r, ii = trades(sig, call)
    res[k] = split(r, ii)
    if call and k != "calls_random":
        res[k + "|spy_above_200"] = split(r, ii, spy200)
        res[k + "|spy_below_200"] = split(r, ii, ~spy200)
json.dump(res, open("catalyst_flow_swing_results.json", "w"), indent=2)

def f(s):
    if "mean" not in s: return f"n={s['n']}"
    return f"n={s['n']:>6} mean={s['mean']*100:5.1f}% ci[{s['ci95'][0]*100:5.1f},{s['ci95'][1]*100:5.1f}] win={s['win']*100:4.1f}% worst10={s['worst10']*100:6.1f}%"
for k, v in res.items():
    print(f"{k:34s} DEV  {f(v['dev'])}\n{'':34s} HOLD {f(v['holdout'])}")
