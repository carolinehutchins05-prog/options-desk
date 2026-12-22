#!/usr/bin/env python3
"""Backtest of the SPY 200 day 'caution zone' (2026-12-21).
Question: should calls be allowed when SPY is up to X% BELOW its 200 day, if the stock is above
its own 50 and 200 day? Reuses the data, signals and modeled pricing of loss_reduction.py, with the
adopted call settings (DTE 45, delta 0.50, 50% stop, +50% target, 5 day hold).
Same caveats: modeled option prices, survivorship bias, constant IV multiple."""
import json, sys
src = open("loss_reduction.py").read().split("DIMS = {")[0]
sys.argv = ["x", sys.argv[1]]
exec(src)
spy_ratio = (spy_c / spy_c.rolling(200).mean()).reindex(dates).values
stk200 = (C > C.rolling(200).mean()).values
stk50 = (C > sma50).values
KW = dict(dte=45, delta=0.50, stop=0.50)
def run(regime, stock_mask=None):
    sig = call_sig.copy()
    if stock_mask is not None:
        sig = sig & pd.DataFrame(stock_mask, index=dates, columns=C.columns)
    r, i = trades(sig, True, regime=regime, **KW)
    a = summ(r, i); dv, ho = split(r, i)
    return {"all": a, "dev": dv, "holdout": ho}
both = stk200 & stk50
rows = {
    "above_200d (old rule)": run(spy_ratio > 1),
    "above_200d + stock>50&200": run(spy_ratio > 1, both),
    "zone 0-1% below, stock>50&200": run((spy_ratio <= 1) & (spy_ratio > 0.99), both),
    "zone 0-2% below, stock>50&200": run((spy_ratio <= 1) & (spy_ratio > 0.98), both),
    "zone 0-3% below, stock>50&200 (NEW)": run((spy_ratio <= 1) & (spy_ratio > 0.97), both),
    "zone 0-3% below, no stock filter": run((spy_ratio <= 1) & (spy_ratio > 0.97)),
    "zone 3-5% below, stock>50&200": run((spy_ratio <= 0.97) & (spy_ratio > 0.95), both),
    "deep >3% below, stock>50&200": run(spy_ratio <= 0.97, both),
    "any market": run(None),
}
json.dump(rows, open("caution_zone_results.json", "w"), indent=2, default=float)
def f(s):
    if "mean" not in s: return f"n={s['n']}"
    return f"n={s['n']:>6} mean={s['mean']*100:5.1f}% [{s['ci95'][0]*100:5.1f},{s['ci95'][1]*100:5.1f}] win={s['win_rate']*100:4.1f}% worst10={s['worst10_avg']*100:6.1f}%"
for k, v in rows.items():
    print(f"{k}\n   ALL  {f(v['all'])}\n   DEV  {f(v['dev'])}\n   HOLD {f(v['holdout'])}")
