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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-01</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 1, 2026
Live chain grading at 10:41 AM ET. Read only research, no trades placed.

## Market Gate
- **SPY** $738.86 live, above its 200 day (about $731). Core calls are open.
- **SPY** is still under its 50 day ($756.63). This is a bounce inside the November correction.
- Broker quotes dropped from about 10:45 AM, so sector contracts were not graded.

## Best Available
- No Core trade cleared. Tactical tier only, short holds.

## AAPL CALL: Best Available, Tactical
- Why: closest to clearing Core. Fails only on break even 3.5% away and delta 0.557. No dated catalyst.
- Trend: $350.36, down 1.0% today, above a rising 50 day ($343.83), RSI 55.
- Contract: Jan 15 $350 call, mark $12.55, delta 0.56, IV 22.5%
- Liquidity: Spread 1.6%, open interest 58,246, volume today 502, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($18.83), stop at 50% down ($6.28). Cost $1,255.

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $350 call, Jan 15, 45 days left, stock $350.36</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,255</b></div><div><span>Most you can lose</span><b>$1,255</b></div><div><span>Each $1 the stock moves</span><b>about $56</b></div><div><span>Breakeven at expiry</span><b>$362.55 (up 3.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$332.84</td><td class="dn">($754)</td><td class="dn">($802)</td></tr><tr><th scope="row">down 3%</th><td>$339.85</td><td class="dn">($510)</td><td class="dn">($565)</td></tr><tr><th scope="row">down 1%</th><td>$346.86</td><td class="dn">($197)</td><td class="dn">($257)</td></tr><tr><th scope="row">up 1%</th><td>$353.86</td><td class="up">$185</td><td class="up">$124</td></tr><tr><th scope="row">up 3%</th><td>$360.87</td><td class="up">$632</td><td class="up">$573</td></tr><tr><th scope="row">up 5%</th><td>$367.88</td><td class="up">$1,139</td><td class="up">$1,085</td></tr><tr><th scope="row">up 10%</th><td>$385.40</td><td class="up">$2,607</td><td class="up">$2,568</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.28 costs about ($627). Target at $18.83 makes about $628.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## GOOGL PUT: Best Available, Tactical
- Why: below a falling 50 day with a liquid chain. Trend puts lose on average in the backtest, so keep it small.
- Trend: $296.78, up 0.5% today, under a falling 50 day ($315.71), RSI 51.
- Contract: Jan 15 $295 put, mark $12.50, delta 0.44, IV 34.6%
- Liquidity: Spread 1.6%, open interest 5,819, volume today 157, volume to OI 0.03
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($18.75), stop at 50% down ($6.25). Cost $1,250.

<aside class="oc" aria-label="GOOGL contract detail"><div class="oc-title">GOOGL $295 put, Jan 15, 45 days left, stock $296.78</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,250</b></div><div><span>Most you can lose</span><b>$1,250</b></div><div><span>Each $1 the stock moves</span><b>about $44</b></div><div><span>Breakeven at expiry</span><b>$282.50 (down 4.8%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$281.94</td><td class="up">$766</td><td class="up">$715</td></tr><tr><th scope="row">down 3%</th><td>$287.88</td><td class="up">$423</td><td class="up">$368</td></tr><tr><th scope="row">down 1%</th><td>$293.81</td><td class="up">$122</td><td class="up">$64</td></tr><tr><th scope="row">up 1%</th><td>$299.75</td><td class="dn">($140)</td><td class="dn">($198)</td></tr><tr><th scope="row">up 3%</th><td>$305.68</td><td class="dn">($362)</td><td class="dn">($419)</td></tr><tr><th scope="row">up 5%</th><td>$311.62</td><td class="dn">($549)</td><td class="dn">($603)</td></tr><tr><th scope="row">up 10%</th><td>$326.46</td><td class="dn">($882)</td><td class="dn">($924)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.25 costs about ($625). Target at $18.75 makes about $625.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Blocked
- Calls: **AMZN** Jan 15 $255 call, break even 5.3% away (tactical cap 5%). **TGT** $170 call, volume 9.
- Puts: **NVDA** Jan 15 $155 put, break even 7.5% away. **NOW** $90 put, volume 15. **QCOM** $170 put, volume 14.

## Dropped for spread
- **TGT** $170C 8.2%, **QCOM** $170P 4.8%

## Sector Check
- Confirmed: **SMH** up 3.0%, **XLK** up 1.9%, **XLE** up 1.8%, **IWM** up 0.6%, **XLP** down 0.6%. Contradicted: **GLD** down 0.5%.
- Every chip and tech fund is still under its 50 day (**SMH** down 13.7%). Only **XBI** passes on the call side.


</div>
