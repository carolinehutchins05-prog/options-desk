---
layout: default
title: Options Desk
---

<section class="hero">
<p class="eyebrow">Quantitative options research</p>
<h1 class="hero-title">Options Desk</h1>
<p class="hero-sub">A rules based daily screen for single leg calls and puts. Every rule was tested on ten years of S&amp;P 500 data, and every result, pass or fail, is published.</p>
<p class="hero-links"><a href="best-options/">Best options today</a><span>&middot;</span><a href="week-ahead/">Week ahead</a><span>&middot;</span><a href="methodology">Methodology</a><span>&middot;</span><a href="research/">Research</a></p>
<div class="figures">
<div><b>14</b><span>gates every contract must clear</span></div>
<div><b>503</b><span>S&amp;P 500 stocks in the backtest</span></div>
<div><b>10 years</b><span>of price history, 2016 to 2026</span></div>
<div><b>2 runs</b><span>every trading day, 8:30 and 10:00 ET</span></div>
</div>
</section>

<section class="block">
<h2>How it works</h2>
<p class="sub">Three steps, the same every day.</p>
<div class="steps">
<div class="step"><i>1</i><h3>Screen</h3><p>Scan the S&amp;P 500 for stocks with a clear trend, a named catalyst, and no earnings report inside the holding window.</p></div>
<div class="step"><i>2</i><h3>Verify</h3><p>Re grade each idea on live option chains against fourteen gates: spread, open interest, volume, delta, volatility and more.</p></div>
<div class="step"><i>3</i><h3>Publish</h3><p>Post the result with the reason, including every rejection. Most days nothing clears, and the log says so.</p></div>
</div>
</section>

<section class="block">
<h2>What the research found</h2>
<p class="sub">Tested on 503 stocks. The results did not all flatter the idea, and they changed the rules.</p>
<div class="finds">
<div class="find"><b>No edge</b><p><strong>A trend filter alone does not beat the index.</strong>Stocks passing the call trend gate returned 1.02% over 21 days against 1.03% for SPY.</p></div>
<div class="find"><b>3.6%</b><p><strong>The spread decides the outcome.</strong>Modeled calls broke even at a quoted spread near 3.6%, so the rule is 3% or less.</p></div>
<div class="find"><b>Puts lose</b><p><strong>The put side lost in every setting tested.</strong>Puts are tactical only, held for days and never the core idea.</p></div>
</div>
<p class="meta" style="margin-top:14px">Full write up in <a href="research/backtest.html">the backtest</a>. Option prices are modeled, not historical quotes, so treat results as an approximation.</p>
</section>

<section class="block">
<h2>Built with</h2>
<div class="stack"><span>Python</span><span>pandas</span><span>Black Scholes modeling</span><span>Live option chains</span><span>Jekyll</span><span>GitHub Pages</span></div>
</section>

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-21</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 21, 2026
> Provisional plan on Friday's closing chains. The 10:00 AM run confirms on live quotes.

## Market Gate
- **SPY** closed $727.39, below its 200 day at $735.88. No core call clears today.
- Premarket SPY near $731, still under the line. Holiday week, early close Thursday, PCE Wednesday.

## Today's Catalysts
- **GOOGL** Gemini Helium launch plus a $395.9M Army cloud extension, up about 3.7% premarket.
- **KMX** Q3 EPS $0.76 vs $0.40 expected.
- **CCL** beat at $0.24 vs $0.22.
- **ACN** beat at $4.06 vs $3.93.
- **DRI** missed at $2.21 vs $2.25. **NKE** only matched at $0.37 and printed a new 52 week low.

## Call Candidates
- None cleared every gate. KMX and CCL pass trend but their contracts fail spread.

## Put Candidates
- None cleared every gate. NKE has the setup but no closing quote came back on the contract.

## Rejected, and why
- **GOOGL**: below a falling 50 day ($297.49), close $282.49. Catalyst is real, trend is not.
- **KMX**: trend passes (RSI 68), but Feb $60 call spread 16.9% and Jan $60 call 13.6%.
- **CCL**: trend passes (RSI 63), but Jan $31 call spread 9.1%, Feb 10.9%.
- **ACN**: below its 50 day ($239.51), RSI 42.
- **MU**: above a falling 50 day ($791.85). Calls need a rising 50 day.
- **DRI**: a miss, but above a rising 50 day. No put setup.
- **NKE**: put trend passes (below 50 day $36.41, RSI 34), no closing quote on the Jan $31 put. Recheck live.
- **ANET**: fresh 52 week highs, gate 5.
- **META**: no catalyst of its own, 50 day drifting lower.

## Best Available
Tactical tier, provisional closing marks from Friday. Trend puts lose on average in the backtest, so keep any put small.

## AMZN CALL: Best Available, Tactical
- Why: AI megacap bid premarket, up about 1.5%. Above a rising 50 day ($256.59), RSI 58.
- Contract: Jan 15 $270 call, mark $6.80, delta 0.44, IV 29.5%
- Liquidity: Spread 1.5%, open interest 27,543, volume today 9,104, volume to OI 0.33
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($10.20), stop at 50% down ($3.40).

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $270 call, Jan 15, 25 days left, stock $264.38</div><div class="oc-facts"><div><span>Cost to buy</span><b>$680</b></div><div><span>Most you can lose</span><b>$680</b></div><div><span>Each $1 the stock moves</span><b>about $44</b></div><div><span>Breakeven at expiry</span><b>$276.80 (up 4.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$251.16</td><td class="dn">($437)</td><td class="dn">($490)</td></tr><tr><th scope="row">down 3%</th><td>$256.45</td><td class="dn">($304)</td><td class="dn">($370)</td></tr><tr><th scope="row">down 1%</th><td>$261.74</td><td class="dn">($126)</td><td class="dn">($202)</td></tr><tr><th scope="row">up 1%</th><td>$267.02</td><td class="up">$101</td><td class="up">$18</td></tr><tr><th scope="row">up 3%</th><td>$272.31</td><td class="up">$377</td><td class="up">$293</td></tr><tr><th scope="row">up 5%</th><td>$277.60</td><td class="up">$702</td><td class="up">$621</td></tr><tr><th scope="row">up 10%</th><td>$290.82</td><td class="up">$1,696</td><td class="up">$1,635</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.40 costs about ($340). Target at $10.20 makes about $340.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## TSLA CALL: Best Available, Tactical
- Why: up about 1.4% premarket with megacap tech. Above its 50 day ($381.61), RSI 55.
- Contract: Jan 15 $400 call, mark $12.72, delta 0.46, IV 35.0%
- Liquidity: Spread 2.0%, open interest 36,153, volume today 6,337, volume to OI 0.18
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($19.09), stop at 50% down ($6.36).

<aside class="oc" aria-label="TSLA contract detail"><div class="oc-title">TSLA $400 call, Jan 15, 25 days left, stock $393.33</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,272</b></div><div><span>Most you can lose</span><b>$1,272</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$412.72 (up 4.9%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$373.66</td><td class="dn">($736)</td><td class="dn">($839)</td></tr><tr><th scope="row">down 3%</th><td>$381.53</td><td class="dn">($502)</td><td class="dn">($621)</td></tr><tr><th scope="row">down 1%</th><td>$389.40</td><td class="dn">($205)</td><td class="dn">($337)</td></tr><tr><th scope="row">up 1%</th><td>$397.26</td><td class="up">$156</td><td class="up">$17</td></tr><tr><th scope="row">up 3%</th><td>$405.13</td><td class="up">$583</td><td class="up">$442</td></tr><tr><th scope="row">up 5%</th><td>$413.00</td><td class="up">$1,072</td><td class="up">$936</td></tr><tr><th scope="row">up 10%</th><td>$432.66</td><td class="up">$2,532</td><td class="up">$2,426</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.36 costs about ($636). Target at $19.09 makes about $637.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AVGO CALL: Best Available, Tactical
- Why: chip rally leader, above a rising 50 day ($334.78), RSI 67. Ex dividend today.
- Contract: Jan 15 $390 call, mark $18.32, delta 0.55, IV 38.7%
- Liquidity: Spread 1.9%, open interest 11,443, volume today 2,680, volume to OI 0.23
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($27.49), stop at 50% down ($9.16).

<aside class="oc" aria-label="AVGO contract detail"><div class="oc-title">AVGO $390 call, Jan 15, 25 days left, stock $391.05</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,832</b></div><div><span>Most you can lose</span><b>$1,832</b></div><div><span>Each $1 the stock moves</span><b>about $55</b></div><div><span>Breakeven at expiry</span><b>$408.32 (up 4.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$371.50</td><td class="dn">($914)</td><td class="dn">($1,049)</td></tr><tr><th scope="row">down 3%</th><td>$379.32</td><td class="dn">($607)</td><td class="dn">($754)</td></tr><tr><th scope="row">down 1%</th><td>$387.14</td><td class="dn">($241)</td><td class="dn">($395)</td></tr><tr><th scope="row">up 1%</th><td>$394.96</td><td class="up">$182</td><td class="up">$26</td></tr><tr><th scope="row">up 3%</th><td>$402.78</td><td class="up">$661</td><td class="up">$509</td></tr><tr><th scope="row">up 5%</th><td>$410.60</td><td class="up">$1,191</td><td class="up">$1,048</td></tr><tr><th scope="row">up 10%</th><td>$430.16</td><td class="up">$2,711</td><td class="up">$2,600</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $9.16 costs about ($916). Target at $27.49 makes about $917.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AAPL PUT: Best Available, Tactical
- Why: lagging megacap, flat premarket while tech rallies. Below a falling 50 day ($345.49), RSI 45.
- Contract: Jan 15 $335 put, mark $6.78, delta minus 0.42, IV 22.5%
- Liquidity: Spread 0.7%, open interest 10,305, volume today 1,239, volume to OI 0.12
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($10.16), stop at 50% down ($3.39).

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $335 put, Jan 15, 25 days left, stock $337.76</div><div class="oc-facts"><div><span>Cost to buy</span><b>$678</b></div><div><span>Most you can lose</span><b>$678</b></div><div><span>Each $1 the stock moves</span><b>about $42</b></div><div><span>Breakeven at expiry</span><b>$328.22 (down 2.8%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$320.87</td><td class="up">$962</td><td class="up">$917</td></tr><tr><th scope="row">down 3%</th><td>$327.63</td><td class="up">$507</td><td class="up">$449</td></tr><tr><th scope="row">down 1%</th><td>$334.38</td><td class="up">$137</td><td class="up">$72</td></tr><tr><th scope="row">up 1%</th><td>$341.14</td><td class="dn">($146)</td><td class="dn">($209)</td></tr><tr><th scope="row">up 3%</th><td>$347.89</td><td class="dn">($349)</td><td class="dn">($404)</td></tr><tr><th scope="row">up 5%</th><td>$354.65</td><td class="dn">($486)</td><td class="dn">($529)</td></tr><tr><th scope="row">up 10%</th><td>$371.54</td><td class="dn">($639)</td><td class="dn">($654)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.39 costs about ($339). Target at $10.16 makes about $338.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## NFLX PUT: Best Available, Tactical
- Why: below a falling 50 day ($62.90), RSI 52. Reports after expiry.
- Contract: Jan 15 $61 put, mark $1.97, delta minus 0.43, IV 34.2%
- Liquidity: Spread 1.0%, open interest 6,383, volume today 1,391, volume to OI 0.22
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($2.96), stop at 50% down ($0.98).

<aside class="oc" aria-label="NFLX contract detail"><div class="oc-title">NFLX $61 put, Jan 15, 25 days left, stock $61.53</div><div class="oc-facts"><div><span>Cost to buy</span><b>$197</b></div><div><span>Most you can lose</span><b>$197</b></div><div><span>Each $1 the stock moves</span><b>about $43</b></div><div><span>Breakeven at expiry</span><b>$59.03 (down 4.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$58.45</td><td class="up">$162</td><td class="up">$147</td></tr><tr><th scope="row">down 3%</th><td>$59.68</td><td class="up">$88</td><td class="up">$70</td></tr><tr><th scope="row">down 1%</th><td>$60.91</td><td class="up">$24</td><td class="up">$6</td></tr><tr><th scope="row">up 1%</th><td>$62.15</td><td class="dn">($30)</td><td class="dn">($48)</td></tr><tr><th scope="row">up 3%</th><td>$63.38</td><td class="dn">($73)</td><td class="dn">($90)</td></tr><tr><th scope="row">up 5%</th><td>$64.61</td><td class="dn">($107)</td><td class="dn">($122)</td></tr><tr><th scope="row">up 10%</th><td>$67.68</td><td class="dn">($160)</td><td class="dn">($170)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $0.98 costs about ($99). Target at $2.96 makes about $99.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## MSFT PUT: Best Available, Tactical
- Why: well below a falling 50 day ($501.83), RSI 43. Up 1.4% premarket, so wait for the bounce to fade.
- Contract: Jan 15 $450 put, mark $13.35, delta minus 0.45, IV 30.3%
- Liquidity: Spread 2.2%, open interest 19,406, volume today 666, volume to OI 0.03
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($20.02), stop at 50% down ($6.67).

<aside class="oc" aria-label="MSFT contract detail"><div class="oc-title">MSFT $450 put, Jan 15, 25 days left, stock $452.15</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,335</b></div><div><span>Most you can lose</span><b>$1,335</b></div><div><span>Each $1 the stock moves</span><b>about $45</b></div><div><span>Breakeven at expiry</span><b>$436.65 (down 3.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$429.54</td><td class="up">$1,261</td><td class="up">$1,169</td></tr><tr><th scope="row">down 3%</th><td>$438.59</td><td class="up">$680</td><td class="up">$572</td></tr><tr><th scope="row">down 1%</th><td>$447.63</td><td class="up">$186</td><td class="up">$69</td></tr><tr><th scope="row">up 1%</th><td>$456.67</td><td class="dn">($219)</td><td class="dn">($336)</td></tr><tr><th scope="row">up 3%</th><td>$465.71</td><td class="dn">($540)</td><td class="dn">($650)</td></tr><tr><th scope="row">up 5%</th><td>$474.76</td><td class="dn">($785)</td><td class="dn">($882)</td></tr><tr><th scope="row">up 10%</th><td>$497.37</td><td class="dn">($1,143)</td><td class="dn">($1,197)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.67 costs about ($668). Target at $20.02 makes about $667.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Dropped for spread
- KMX $60C Feb 16.9%, KMX $60C Jan 13.6%, CCL $31C Jan 9.1%, CCL $31C Feb 10.9%

The tape is bouncing hard off the Dec 10 low with megacaps leading, but SPY is still below its 200 day, so calls stay tactical. A close back above $736 on SPY would reopen the core tier; a PCE miss Wednesday would favor the puts.

</div>
