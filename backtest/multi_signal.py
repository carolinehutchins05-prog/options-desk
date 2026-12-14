#!/usr/bin/env python3
"""Multi signal backtest (2026-12-13): earnings, news proxy, sector strength, macro and
geopolitical regime, TradingView style technical rating.

Pre registered: dev = signals 2016 to 2021, holdout = 2022 to Oct 2026. A signal "survives"
only if its 5 day excess return vs SPY is positive in BOTH periods with the dev CI above zero,
AND its modeled option trade beats random option entries in both periods.

Honest limits:
  * News and geopolitics have no free history. Proxies: a non earnings gap of 4%+ on 3x volume
    (news/upgrade event), VIX shocks and oil shocks (geopolitics), 10 year yield shocks.
  * Earnings dates from yfinance; am/pm timing from the timestamp, may be imperfect.
  * Options are modeled (Black Scholes, RV x 1.15, 45 DTE, delta .525, 3% spread, +50%/-50%, 5 days).
  * Current S&P 500 members only (survivorship bias flatters longs).
"""
import json, sys
import numpy as np, pandas as pd
from scipy.special import ndtr, ndtri

CACHE = sys.argv[1]
rng = np.random.default_rng(3)
px = pd.read_pickle(f"{CACHE}/prices.pkl")
mac = pd.read_pickle(f"{CACHE}/macro.pkl")["Close"]
sec = pd.read_csv(f"{CACHE}/sp500.csv").set_index("Symbol")["GICS Sector"]
earn = json.load(open(f"{CACHE}/earnings.json"))

O, H, L, C, V = (px[k] for k in ("Open", "High", "Low", "Close", "Volume"))
tick = [t for t in C.columns if t != "SPY"]
O, H, L, C, V = O[tick], H[tick], L[tick], C[tick], V[tick]
dates = C.index; n = len(dates)
mac = mac.reindex(dates).ffill()
spy = mac["SPY"]

# ---------- forward outcome: 5 day excess return vs SPY, entry next open ----------
fwd = C.shift(-5) / O.shift(-1) - 1
spy_f = (spy.shift(-5) / spy.shift(-1) - 1)  # close to close proxy for SPY
xs = fwd.sub(spy_f, axis=0)

# ---------- technicals ----------
sma = {p: C.rolling(p).mean() for p in (10, 20, 30, 50, 100, 200)}
ema = {p: C.ewm(span=p, adjust=False).mean() for p in (10, 20, 30, 50, 100, 200)}
d = C.diff()
up = d.clip(lower=0).ewm(alpha=1/14, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean()
rsi = 100 - 100 / (1 + up / dn.replace(0, np.nan))
macd = C.ewm(span=12, adjust=False).mean() - C.ewm(span=26, adjust=False).mean()
sig = macd.ewm(span=9, adjust=False).mean()
mom = C / C.shift(10) - 1
lo14, hi14 = L.rolling(14).min(), H.rolling(14).max()
stoch = 100 * (C - lo14) / (hi14 - lo14)
# TradingView style rating: MA part = mean of +1/-1 for price vs 12 MAs; oscillator part = mean of 5 votes
ma_r = sum(np.sign(C - m) for m in list(sma.values()) + list(ema.values())) / 12
osc = (np.where(rsi < 30, 1, np.where(rsi > 70, -1, 0)) * 0
       + np.sign(macd - sig) + np.sign(mom)
       + np.where((rsi < 30) & (d > 0), 1, np.where((rsi > 70) & (d < 0), -1, 0))
       + np.where((stoch < 20) & (stoch > stoch.shift()), 1, np.where((stoch > 80) & (stoch < stoch.shift()), -1, 0)))
osc = pd.DataFrame(osc, index=dates, columns=tick) / 4
tv = (ma_r + osc) / 2

rv30 = np.log(C / C.shift()).rolling(30).std() * np.sqrt(252)
vol20 = V.rolling(20).mean()
gap = O / C.shift() - 1
relvol = V / vol20.shift()
hi252 = C.rolling(252).max()

# ---------- earnings day mask (reaction day) ----------
E = pd.DataFrame(False, index=dates, columns=tick)
E_next5 = pd.DataFrame(False, index=dates, columns=tick)
pos = {d_: i for i, d_ in enumerate(dates)}
didx = pd.DatetimeIndex(dates)
for t in tick:
    for s in earn.get(t.replace(".", "-"), []):
        ds, tm = s.split("|")
        k = didx.searchsorted(pd.Timestamp(ds))
        if k >= n: continue
        react = k if tm == "am" else k + 1
        if react < n: E.iat[react, E.columns.get_loc(t)] = True
        for b in range(1, 7):  # entries whose 5 day window contains the report
            if 0 <= react - b < n: E_next5.iat[react - b, E_next5.columns.get_loc(t)] = True

# ---------- sector strength ----------
etf = {"Information Technology": "XLK", "Financials": "XLF", "Energy": "XLE", "Health Care": "XLV",
       "Consumer Discretionary": "XLY", "Consumer Staples": "XLP", "Industrials": "XLI", "Materials": "XLB",
       "Utilities": "XLU", "Real Estate": "XLRE", "Communication Services": "XLC"}
s20 = pd.DataFrame({e: mac[e] / mac[e].shift(20) - 1 for e in etf.values()})
srank = s20.rank(axis=1, ascending=False)
sec_rank = pd.DataFrame({t: srank[etf[sec.get(t, "Industrials")]] if sec.get(t) in etf else np.nan for t in tick})

# ---------- macro / geopolitical regime (market wide, broadcast) ----------
vix = mac["^VIX"]; oil = mac["CL=F"]; tnx = mac["^TNX"]
reg = {
    "vix_low(<18)": (vix < 18), "vix_high(>25)": (vix > 25),
    "vix_shock(5d+30%)": (vix / vix.shift(5) > 1.3),
    "oil_spike(5d+10%)": (oil / oil.shift(5) > 1.10), "oil_drop(5d-10%)": (oil / oil.shift(5) < 0.90),
    "rates_shock(10y 5d+25bp)": (tnx - tnx.shift(5) > 0.25),
    "spy_above_200": spy > spy.rolling(200).mean(), "spy_below_200": spy < spy.rolling(200).mean(),
}
B = lambda s: pd.DataFrame(np.repeat(s.fillna(False).values[:, None], len(tick), 1), index=dates, columns=tick)

up_trend = (C > sma[50]) & (sma[50] > sma[50].shift(10))
dn_trend = (C < sma[50]) & (sma[50] < sma[50].shift(10))
news = (~E) & (relvol >= 3)
cls_top = (C - L) / (H - L) >= 0.5
cls_bot = (C - L) / (H - L) <= 0.5

LONG = {
    "earnings_gap_up(+4%,strong close)": E & (gap >= .04) & cls_top,
    "news_gap_up(non earn,+4%,3x vol)": news & (gap >= .04) & cls_top,
    "sector_top3_and_uptrend": (sec_rank <= 3) & up_trend,
    "tv_strong_buy(>0.5)": tv > 0.5,
    "breakout_52wk_high_2x_vol": (C >= hi252) & (relvol >= 2),
    "uptrend_any": up_trend,
    "oil_drop_and_cons_disc": B(reg["oil_drop(5d-10%)"]) & pd.DataFrame({t: [sec.get(t) == "Consumer Discretionary"] * n for t in tick}, index=dates),
}
SHORT = {
    "earnings_gap_down(-4%,weak close)": E & (gap <= -.04) & cls_bot,
    "news_gap_down(non earn,-4%,3x vol)": news & (gap <= -.04) & cls_bot,
    "sector_bottom3_and_downtrend": (sec_rank >= 9) & dn_trend,
    "tv_strong_sell(<-0.5)": tv < -0.5,
    "downtrend_any": dn_trend,
}

valid = sma[200].notna() & rv30.notna() & xs.notna()
last_i = n - 12
Oa, Ca, RV = O.values, C.values, rv30.values
R = 0.04

def bs(S, K, T, v, call):
    d1 = (np.log(S/K) + (R+.5*v*v)*T) / (v*np.sqrt(T)); d2 = d1 - v*np.sqrt(T)
    return S*ndtr(d1) - K*np.exp(-R*T)*ndtr(d2) if call else K*np.exp(-R*T)*ndtr(-d2) - S*ndtr(-d1)

def opt(ii, jj, call):
    S0, v, T0 = Oa[ii+1, jj], RV[ii, jj]*1.15, 45/365
    z = ndtri(.525) if call else ndtri(.475)
    with np.errstate(all="ignore"):
        K = S0*np.exp(-(z*v*np.sqrt(T0)) + (R+.5*v*v)*T0); P0 = bs(S0, K, T0, v, call)
        Vv = np.column_stack([bs(Ca[ii+1+k, jj], K, T0-(k+.75)/252, v, call) for k in range(5)])
    ev = (Vv >= 1.5*P0[:, None]) | (Vv <= .5*P0[:, None])
    f = np.where(ev.any(1), ev.argmax(1), 4)
    r = Vv[np.arange(len(ii)), f]*(.985)/(P0*1.015) - 1
    ok = np.isfinite(r) & (v < .45) & (v > .05)
    return r[ok], ii[ok]

def boot(r, ii, reps=600):
    mo = (dates[ii].year*12 + dates[ii].month).values
    u, inv = np.unique(mo, return_inverse=True)
    s, c = np.bincount(inv, weights=r), np.bincount(inv).astype(float)
    o = [s[p].sum()/c[p].sum() for p in (rng.integers(0, len(u), len(u)) for _ in range(reps))]
    return float(np.percentile(o, 2.5)), float(np.percentile(o, 97.5))

def evaluate(mask, long):
    m = (mask & valid).values & (np.arange(n) <= last_i)[:, None]
    ii, jj = np.nonzero(m)
    if len(ii) > 150000:
        k = rng.choice(len(ii), 150000, replace=False); ii, jj = ii[k], jj[k]
    x = xs.values[ii, jj] * (1 if long else -1)
    r, ri = opt(ii, jj, long)
    out = {}
    for nm, lo, hi in (("dev", 2016, 2021), ("hold", 2022, 2026)):
        s1 = (dates[ii].year >= lo) & (dates[ii].year <= hi)
        s2 = (dates[ri].year >= lo) & (dates[ri].year <= hi)
        if s1.sum() < 60:
            out[nm] = {"n": int(s1.sum())}; continue
        out[nm] = {"n": int(s1.sum()), "xs": float(x[s1].mean()), "xs_ci": boot(x[s1], ii[s1]),
                   "hit": float((x[s1] > 0).mean()), "opt": float(r[s2].mean()) if s2.sum() else None}
    return out

rand = pd.DataFrame(rng.random(C.shape) < 0.02, index=dates, columns=tick)
res = {"random_long": evaluate(rand, True), "random_short": evaluate(rand, False)}
for k, m in LONG.items(): res["L " + k] = evaluate(m, True)
for k, m in SHORT.items(): res["S " + k] = evaluate(m, False)
# regime overlays on the plain uptrend / downtrend
for k, s in reg.items():
    res[f"L uptrend | {k}"] = evaluate(up_trend & B(s), True)
    res[f"S downtrend | {k}"] = evaluate(dn_trend & B(s), False)
# earnings inside the hold window (risk check)
res["L uptrend | earnings within 5d"] = evaluate(up_trend & E_next5, True)
res["L uptrend | no earnings within 5d"] = evaluate(up_trend & ~E_next5, True)

rl, rs = res["random_long"], res["random_short"]
def surv(k, v):
    base = rs if k.startswith("S ") else rl
    try:
        return (v["dev"]["xs"] > 0 and v["hold"]["xs"] > 0 and v["dev"]["xs_ci"][0] > 0
                and v["dev"]["opt"] > base["dev"]["opt"] and v["hold"]["opt"] > base["hold"]["opt"])
    except (KeyError, TypeError):
        return False
for k, v in res.items(): v["survives"] = bool(surv(k, v))
json.dump(res, open("multi_signal_results.json", "w"), indent=1)

def f(s):
    if "xs" not in s: return f"n={s['n']}"
    return f"n={s['n']:>6} xs={s['xs']*100:5.2f}% ci[{s['xs_ci'][0]*100:5.2f},{s['xs_ci'][1]*100:5.2f}] hit={s['hit']*100:4.1f}% opt={s['opt']*100:5.1f}%"
for k, v in res.items():
    print(f"{'*' if v['survives'] else ' '} {k:44s} DEV {f(v['dev'])}\n  {'':44s} HLD {f(v['hold'])}")
