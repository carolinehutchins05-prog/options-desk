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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-04</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 4, 2026
Run fired late, about 10:25 AM ET, so prices are live quotes. Read only research, not advice.

## Market
- SPY $730.15, down 1.2%, below its 200 day ($734.43). No Core calls today.
- NVDA down 8.7%, MSFT down 3.1%, AMZN down 2.3%.
- Fed decision Dec 9 falls inside a 3 to 5 day hold.

## Best Available
## AAPL CALL: Best Available, Tactical
- Why: no dated catalyst. Only call still over a rising 50 day.
- Trend: $347.65 vs rising 50 day $344.50, RSI 48
- Contract: Jan 15 $350 call, mark $10.48, delta 0.50, IV 23.0%
- Liquidity: Spread 2.4%, open interest 58,931, volume today 393, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($15.72), stop at 50% down ($5.24). Out before the Dec 9 Fed.

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $350 call, Jan 15, 42 days left, stock $347.65</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,048</b></div><div><span>Most you can lose</span><b>$1,048</b></div><div><span>Each $1 the stock moves</span><b>about $50</b></div><div><span>Breakeven at expiry</span><b>$360.48 (up 3.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$330.27</td><td class="dn">($670)</td><td class="dn">($714)</td></tr><tr><th scope="row">down 3%</th><td>$337.22</td><td class="dn">($460)</td><td class="dn">($512)</td></tr><tr><th scope="row">down 1%</th><td>$344.17</td><td class="dn">($181)</td><td class="dn">($240)</td></tr><tr><th scope="row">up 1%</th><td>$351.13</td><td class="up">$169</td><td class="up">$108</td></tr><tr><th scope="row">up 3%</th><td>$358.08</td><td class="up">$590</td><td class="up">$529</td></tr><tr><th scope="row">up 5%</th><td>$365.03</td><td class="up">$1,074</td><td class="up">$1,018</td></tr><tr><th scope="row">up 10%</th><td>$382.42</td><td class="up">$2,507</td><td class="up">$2,467</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.24 costs about ($524). Target at $15.72 makes about $524.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## MSFT PUT: Best Available, Tactical
- Why: down 3.1% today, 12.6% under a falling 50 day. Trend puts lose on average, keep it small.
- Trend: $452.47 vs falling 50 day $517.70, RSI 31 and stretched
- Contract: Jan 15 $450 put, mark $17.93, delta 0.44, IV 33.7%
- Liquidity: Spread 2.5%, open interest 19,578, volume today 658, volume to OI 0.03
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($26.89), stop at 50% down ($8.96).

<aside class="oc" aria-label="MSFT contract detail"><div class="oc-title">MSFT $450 put, Jan 15, 42 days left, stock $452.47</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,793</b></div><div><span>Most you can lose</span><b>$1,793</b></div><div><span>Each $1 the stock moves</span><b>about $44</b></div><div><span>Breakeven at expiry</span><b>$432.07 (down 4.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$429.85</td><td class="up">$1,185</td><td class="up">$1,108</td></tr><tr><th scope="row">down 3%</th><td>$438.90</td><td class="up">$653</td><td class="up">$568</td></tr><tr><th scope="row">down 1%</th><td>$447.95</td><td class="up">$187</td><td class="up">$98</td></tr><tr><th scope="row">up 1%</th><td>$456.99</td><td class="dn">($214)</td><td class="dn">($303)</td></tr><tr><th scope="row">up 3%</th><td>$466.04</td><td class="dn">($551)</td><td class="dn">($638)</td></tr><tr><th scope="row">up 5%</th><td>$475.09</td><td class="dn">($831)</td><td class="dn">($913)</td></tr><tr><th scope="row">up 10%</th><td>$497.72</td><td class="dn">($1,315)</td><td class="dn">($1,377)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $8.96 costs about ($897). Target at $26.89 makes about $896.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## META PUT: Best Available, Tactical
- Why: under a falling 50 day while megacap tech sells off. Volume 71 is under the 100 bar so far.
- Trend: $629.38 vs falling 50 day $664.70, RSI 49
- Contract: Jan 15 $640 put, mark $38.23, delta 0.51, IV 39.8%
- Liquidity: Spread 2.0%, open interest 5,478, volume today 71, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($57.34), stop at 50% down ($19.11).

<aside class="oc" aria-label="META contract detail"><div class="oc-title">META $640 put, Jan 15, 42 days left, stock $629.38</div><div class="oc-facts"><div><span>Cost to buy</span><b>$3,823</b></div><div><span>Most you can lose</span><b>$3,823</b></div><div><span>Each $1 the stock moves</span><b>about $51</b></div><div><span>Breakeven at expiry</span><b>$601.77 (down 4.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$597.91</td><td class="up">$1,802</td><td class="up">$1,675</td></tr><tr><th scope="row">down 3%</th><td>$610.50</td><td class="up">$1,010</td><td class="up">$870</td></tr><tr><th scope="row">down 1%</th><td>$623.09</td><td class="up">$293</td><td class="up">$144</td></tr><tr><th scope="row">up 1%</th><td>$635.67</td><td class="dn">($348)</td><td class="dn">($503)</td></tr><tr><th scope="row">up 3%</th><td>$648.26</td><td class="dn">($916)</td><td class="dn">($1,073)</td></tr><tr><th scope="row">up 5%</th><td>$660.85</td><td class="dn">($1,412)</td><td class="dn">($1,568)</td></tr><tr><th scope="row">up 10%</th><td>$692.32</td><td class="dn">($2,370)</td><td class="dn">($2,507)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $19.11 costs about ($1,912). Target at $57.34 makes about $1,911.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## GOOGL PUT: Best Available, Tactical
- Why: under a falling 50 day. Volume 29 is under the 100 bar so far.
- Trend: $286.52 vs falling 50 day $312.49, RSI 49
- Contract: Jan 15 $285 put, mark $12.50, delta 0.45, IV 35.8%
- Liquidity: Spread 3.2%, open interest 8,681, volume today 29, volume to OI 0.00
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($18.75), stop at 50% down ($6.25).

<aside class="oc" aria-label="GOOGL contract detail"><div class="oc-title">GOOGL $285 put, Jan 15, 42 days left, stock $286.52</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,250</b></div><div><span>Most you can lose</span><b>$1,250</b></div><div><span>Each $1 the stock moves</span><b>about $45</b></div><div><span>Breakeven at expiry</span><b>$272.50 (down 4.9%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$272.19</td><td class="up">$741</td><td class="up">$686</td></tr><tr><th scope="row">down 3%</th><td>$277.92</td><td class="up">$409</td><td class="up">$350</td></tr><tr><th scope="row">down 1%</th><td>$283.65</td><td class="up">$117</td><td class="up">$55</td></tr><tr><th scope="row">up 1%</th><td>$289.39</td><td class="dn">($137)</td><td class="dn">($200)</td></tr><tr><th scope="row">up 3%</th><td>$295.12</td><td class="dn">($355)</td><td class="dn">($416)</td></tr><tr><th scope="row">up 5%</th><td>$300.85</td><td class="dn">($539)</td><td class="dn">($597)</td></tr><tr><th scope="row">up 10%</th><td>$315.17</td><td class="dn">($869)</td><td class="dn">($915)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.25 costs about ($625). Target at $18.75 makes about $625.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Rejected
- DOCU call: new 52 week high today after its earnings beat (Gate 5).
- AMZN call: slipped under its rising 50 day.
- NVDA put: bid size 1, break even 8.7% away, chasing an 8.7% drop.
- SNOW and CRM puts: fresh earnings beats, no put against a beat.

## Dropped for spread
- ULTA $680C 13.6%, TMO $700C 6.8%, NFLX $60P 4.9%

SPY back above $734 reopens calls and undercuts the put tilt.

</div>
