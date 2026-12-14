#!/usr/bin/env python3
"""Backtest of the full Oil Drop Swing rules (2026-12-13), as written in scanner.py and the playbook.

Rules were fixed BEFORE this test (from the playbook); nothing here is tuned on results.
  Signal ON : WTI close / close 5 sessions earlier <= 0.90 (ARMED variant: <= 0.93)
  Stock     : close > rising 50 day (50d above its value 10 sessions ago), not within 3 sessions of a 252 day high,
              no earnings within 8 calendar days of entry
  Rank      : oil sensitive first, then Consumer Discretionary, then 20 day momentum (scanner score, approximated:
              the TV rating, sector rank and flow tags are context only and are left out)
  Entry     : next session, only if price trades above the signal day high (trigger); fill at max(open, trigger)
  Calls     : Black Scholes, IV = 30 day realized x 1.15, delta 0.525, 45 DTE, 3% spread, IV gate 45%,
              +50% target / 50% stop on a close / 5 day time stop
  Shares    : +8% target, stop = max(trigger x 0.95, 10 day low), 5 day time stop, 0.1% round trip cost.
              Same day stop and target -> assume the stop (conservative)
  Cap       : max 4 positions per episode (episode = signal days separated by 5 sessions or fewer;
              only the first signal day of an episode opens trades)
Split: dev 2016 to 2021, holdout 2022 to Oct 2026. CIs bootstrap whole EPISODES, not trades, because every trade
in one oil drop shares the same market move.
Biases: current S&P 500 members only (survivorship; 22 of the 35 oil sensitive names), modeled option prices,
constant IV (no crush/expansion), no intraday path on the entry day.

Usage: python3 oil_drop_swing.py ~/.cache/options-backtest
"""
import json, sys
import numpy as np, pandas as pd
from scipy.special import ndtr, ndtri

CACHE = sys.argv[1]
R, HALF, SH_COST = 0.04, 0.015, 0.001
rng = np.random.default_rng(11)
OIL_SENSITIVE = {"AAL", "DAL", "UAL", "LUV", "ALK", "JBLU", "CCL", "RCL", "NCLH", "VIK", "ABNB", "BKNG", "EXPE",
                 "MAR", "HLT", "H", "WYNN", "LVS", "MGM", "CZR", "LYV", "TKO", "SPHR", "CNK", "IMAX", "FUN",
                 "DKNG", "UBER", "LYFT", "FDX", "UPS", "CHRW", "JBHT", "ODFL", "SAIA"}

px = pd.read_pickle(f"{CACHE}/prices.pkl")
mac = pd.read_pickle(f"{CACHE}/macro.pkl")["Close"]
sec = pd.read_csv(f"{CACHE}/sp500.csv").set_index("Symbol")["GICS Sector"]
earn = json.load(open(f"{CACHE}/earnings.json"))
O, H, L, C = (px[k] for k in ("Open", "High", "Low", "Close"))
tick = [t for t in C.columns if t != "SPY"]
O, H, L, C = O[tick], H[tick], L[tick], C[tick]
dates = C.index; n = len(dates)
mac = mac.reindex(dates).ffill()
spy, oil = mac["SPY"], mac["CL=F"]
oil5 = oil / oil.shift(5)

sma50 = C.rolling(50).mean()
upt = (C > sma50) & (sma50 > sma50.shift(10))
near_high = C.rolling(3).max() >= C.rolling(252).max()
rv30 = np.log(C / C.shift()).rolling(30).std() * np.sqrt(252)
mom20 = C / C.shift(20) - 1
lo10 = L.rolling(10).min()
spy_above = (spy > spy.rolling(200).mean()).values

edates = {t.replace(".", "-"): np.array(sorted({pd.Timestamp(x.split("|")[0]) for x in v}), dtype="datetime64[ns]")
          for t, v in earn.items()}

def earnings_soon(t, d):
    e = edates.get(t)
    if e is None or len(e) == 0: return False
    k = np.searchsorted(e, np.datetime64(d))
    return k < len(e) and (e[k] - np.datetime64(d)) <= np.timedelta64(8, "D")

def bs(S, K, T, v):
    d1 = (np.log(S/K) + (R + .5*v*v)*T) / (v*np.sqrt(T)); d2 = d1 - v*np.sqrt(T)
    return S*ndtr(d1) - K*np.exp(-R*T)*ndtr(d2)

def episodes(level):
    sd = np.nonzero((oil5 <= level).fillna(False).values)[0]
    sd = sd[(sd >= 260) & (sd <= n - 8)]
    out, last = [], -99
    for i in sd:
        if i - last > 5: out.append([i])
        else: out[-1].append(i)
        last = i
    return out  # list of lists of signal day indices

Oa, Ha, La, Ca = O.values, H.values, L.values, C.values
UP, NH, RV, MOM, LO10 = upt.values, near_high.values, rv30.values, mom20.values, lo10.values
OS = np.array([t in OIL_SENSITIVE for t in tick]); CD = np.array([sec.get(t.replace("-", ".")) == "Consumer Discretionary" for t in tick])

def candidates(i, rules):
    ok = UP[i] & np.isfinite(RV[i])
    if "no_high" in rules: ok &= ~NH[i]
    if "oil_only" in rules: ok &= OS
    js = [j for j in np.nonzero(ok)[0] if not ("earn" in rules and earnings_soon(tick[j], dates[i + 1]))]
    score = OS[js] * 2 + CD[js] + np.nan_to_num(MOM[i, js]) * 0.01
    return [js[k] for k in np.argsort(-score)]

def trade(i, j, rules):
    """One trade from signal day i in stock j. Returns (call_ret, share_ret) or None if not entered."""
    e = i + 1
    if "trigger" in rules:
        trig = Ha[i, j]
        if not Ha[e, j] > trig: return None
        S0 = max(Oa[e, j], trig)
    else:
        trig = Ha[i, j]; S0 = Oa[e, j]
    if not np.isfinite(S0) or S0 <= 0: return None
    # calls
    v, T0 = RV[i, j] * 1.15, 45 / 365
    cr = np.nan
    if 0.05 < v < 0.45:
        K = S0 * np.exp(-(ndtri(0.525) * v * np.sqrt(T0)) + (R + .5*v*v) * T0)
        P0 = bs(S0, K, T0, v)
        for k in range(5):
            Vk = bs(Ca[e + k, j], K, T0 - (k + .75) / 252, v)
            if Vk >= 1.5 * P0 or Vk <= 0.5 * P0 or k == 4:
                cr = Vk * (1 - HALF) / (P0 * (1 + HALF)) - 1; break
    # shares
    stop = max(trig * 0.95, LO10[i, j]) if np.isfinite(LO10[i, j]) else trig * 0.95
    tgt = S0 * 1.08; sr = None
    for k in range(5):
        d = e + k
        lo, hi, op, cl = La[d, j], Ha[d, j], Oa[d, j], Ca[d, j]
        if k == 0:
            if cl <= stop: sr = cl / S0 - 1; break
            if hi >= tgt: sr = 0.08; break
        else:
            if lo <= stop: sr = min(op, stop) / S0 - 1; break
            if hi >= tgt: sr = max(op, tgt) / S0 - 1; break
        if k == 4: sr = cl / S0 - 1
    if stop >= S0: return None  # stop above entry: no valid trade
    return cr, sr - SH_COST

def run(level, rules, cap=4, all_days=False):
    rows = []
    for ep in episodes(level):
        days = ep if all_days else ep[:1]
        for i in days:
            took = 0
            for j in candidates(i, rules):
                if took >= cap: break
                r = trade(i, j, rules)
                if r is None: continue
                took += 1
                rows.append(dict(ep=ep[0], i=i, t=tick[j], call=r[0], share=r[1], spy_up=bool(spy_above[i]),
                                 xs=Ca[min(i + 5, n - 1), j] / Oa[i + 1, j] - spy.iloc[min(i + 5, n - 1)] / spy.iloc[i + 1]))
    return pd.DataFrame(rows)

def summ(df, col):
    df = df[np.isfinite(df[col])]
    if len(df) < 5: return {"n": int(len(df))}
    g = df.groupby("ep")[col]
    s, c = g.sum().values, g.count().values
    bo = [s[p].sum() / c[p].sum() for p in (rng.integers(0, len(s), len(s)) for _ in range(2000))]
    ep_port = g.mean()  # equal weight portfolio return per episode
    return {"trades": int(len(df)), "episodes": int(len(s)), "mean": float(df[col].mean()),
            "ci95": [float(np.percentile(bo, 2.5)), float(np.percentile(bo, 97.5))],
            "win": float((df[col] > 0).mean()), "episode_win": float((ep_port > 0).mean()),
            "worst_episode": float(ep_port.min()), "best_episode": float(ep_port.max())}

def split(df):
    if df.empty: return {}
    yr = dates[df.i.values].year
    out = {}
    for name, sel in (("dev", yr <= 2021), ("holdout", yr >= 2022), ("all", yr > 0)):
        d = df[sel]
        out[name] = {c: summ(d, c) for c in ("call", "share", "xs")}
    return out

FULL = {"no_high", "earn", "trigger"}
tests = {
    "A core signal (uptrend, top 4 by score, open entry)": (0.90, set(), 4, False),
    "B + not near high": (0.90, {"no_high"}, 4, False),
    "C + no earnings in 8 days": (0.90, {"no_high", "earn"}, 4, False),
    "D FULL RULES (+ trigger entry)": (0.90, FULL, 4, False),
    "E full rules, oil sensitive names only": (0.90, FULL | {"oil_only"}, 4, False),
    "F full rules, no 4 position cap": (0.90, FULL, 999, False),
    "G full rules, enter every signal day": (0.90, FULL, 4, True),
    "H ARMED entry (oil down 7%)": (0.93, FULL, 4, False),
}
res = {}
for k, (lvl, rules, cap, alld) in tests.items():
    df = run(lvl, rules, cap, alld)
    res[k] = split(df)
    if k.startswith("D"):
        full = df
        res[k + " | SPY above 200d"] = split(df[df.spy_up])
        res[k + " | SPY below 200d"] = split(df[~df.spy_up])
        full.to_csv("oil_drop_swing_trades.csv", index=False)
json.dump(res, open("oil_drop_swing_results.json", "w"), indent=2)

def f(s):
    if "mean" not in s: return f"n={s.get('n', 0)}"
    return (f"{s['trades']:>4} trades/{s['episodes']:>2} ep  mean {s['mean']*100:+6.1f}%  ci[{s['ci95'][0]*100:+6.1f},{s['ci95'][1]*100:+6.1f}]"
            f"  win {s['win']*100:3.0f}%  ep win {s['episode_win']*100:3.0f}%  worst ep {s['worst_episode']*100:+6.1f}%")
for k, v in res.items():
    print(f"\n{k}")
    for per in ("dev", "holdout", "all"):
        if per in v:
            print(f"  {per:7s} CALLS  {f(v[per]['call'])}\n  {'':7s} SHARES {f(v[per]['share'])}\n  {'':7s} vsSPY  {f(v[per]['xs'])}")
