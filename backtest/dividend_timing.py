#!/usr/bin/env python3
"""Dividend capture timing variants (2026-12-17). Total return (Adj Close, dividend included) minus SPY,
0.10% round trip cost, for windows around each ex-date (k). Trend gate (close above a rising 50 day) is
measured on the ENTRY day: measuring it the day before the ex-date leaks the run-up into the filter and
shows a false +1.5% to +2% edge.
Usage: python3 dividend_timing.py <cache dir>/divcap_sp500.pkl  (built by dividend_capture.py)
"""
import numpy as np, pandas as pd, sys
px = pd.read_pickle(sys.argv[1])
O,C,D = px["Open"],px["Close"],px["Dividends"].fillna(0)
A = px["Adj Close"]; spy = A["SPY"]
dates=C.index; n=len(dates); cost=0.001
sma50=C.rolling(50).mean(); upt=(C>sma50)&(sma50>sma50.shift(10))
# windows relative to ex index k: (entry offset, exit offset) using Adj Close total-return (includes dividend)
wins = {"pre10_to_cum":(-11,-1),"pre5_to_cum":(-6,-1),"pre3_to_cum":(-4,-1),"cum_to_ex":(-1,0),
        "pre5_to_ex+2":(-6,2),"ex_to_ex+5":(0,5),"ex_to_ex+10":(0,10),"ex_to_ex+20":(0,20),"pre10_to_ex+10":(-11,10)}
rows=[]
for t in [c for c in C.columns if c!="SPY"]:
    a=A[t].values; y=(D[t]/C[t].shift()).values; tr=upt[t].values
    for k in np.nonzero(D[t].values>0)[0]:
        if k<60 or k+21>=n: continue
        r={"t":t,"d":dates[k],"y":y[k]}
        for w,(i,j) in wins.items():
            if np.isnan(a[k+i]) or np.isnan(a[k+j]): r[w]=np.nan; continue
            r["tr_"+w]=bool(tr[k+i]); r[w]=a[k+j]/a[k+i]-1-cost - (spy.iat[k+j]/spy.iat[k+i]-1)
        rows.append(r)
T=pd.DataFrame(rows).dropna()
T["m"]=T.d.dt.to_period("M"); rng=np.random.default_rng(1)
def ci(d,c):
    g=d.groupby("m")[c].agg(["sum","count"]); s,cn=g["sum"].values,g["count"].values
    idx=rng.integers(0,len(g),(1000,len(g))); m=s[idx].sum(1)/cn[idx].sum(1)
    return f"{d[c].mean()*100:+.2f} [{np.percentile(m,2.5)*100:+.2f},{np.percentile(m,97.5)*100:+.2f}] w{(d[c]>0).mean():.0%}"

for lab in ["all","trend@entry","y>=1%&trend@entry"]:
    print("==",lab)
    for w in wins:
        d=T
        if "trend" in lab: d=d[d["tr_"+w]]
        if "y>=1%" in lab: d=d[d.y>=.01]
        dv=d[(d.d>="2016")&(d.d<"2022")]; ho=d[d.d>="2022"]
        print(f"{w:16} dev n{len(dv):5} {ci(dv,w):32} hold n{len(ho):5} {ci(ho,w)}")
