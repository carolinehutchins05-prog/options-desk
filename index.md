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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-16</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 16, 2026
Live chain grading at 9:53 ET. Read only research, no trades placed.

Oil Drop Swing: OFF. Turns ON if WTI closes at or below $73.72.

- SPY is under its 200 day, so no core call clears today.

## Best Available

## AMZN PUT: Best Available, Tactical
- Why: rate scare after the hot November core PPI on Dec 15.
- Trend: $247.06, under a flat 50 day of $256.52, RSI 45.
- Contract: Jan 15 $250 put, mark $11.55, delta 0.52, IV 36.3%
- Liquidity: Spread 2.6%, open interest 17,635, volume today 276, volume to OI 0.02
- Plan: Jan 15 expiry, enter only below $250.87, sell within about 3 to 5 trading days, or at +50% ($17.33), stop at 50% down ($5.78).

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $250 put, Jan 15, 30 days left, stock $247.06</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,155</b></div><div><span>Most you can lose</span><b>$1,155</b></div><div><span>Each $1 the stock moves</span><b>about $52</b></div><div><span>Breakeven at expiry</span><b>$238.45 (down 3.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$234.71</td><td class="up">$735</td><td class="up">$683</td></tr><tr><th scope="row">down 3%</th><td>$239.65</td><td class="up">$407</td><td class="up">$347</td></tr><tr><th scope="row">down 1%</th><td>$244.59</td><td class="up">$115</td><td class="up">$50</td></tr><tr><th scope="row">up 1%</th><td>$249.53</td><td class="dn">($138)</td><td class="dn">($206)</td></tr><tr><th scope="row">up 3%</th><td>$254.47</td><td class="dn">($354)</td><td class="dn">($422)</td></tr><tr><th scope="row">up 5%</th><td>$259.41</td><td class="dn">($534)</td><td class="dn">($600)</td></tr><tr><th scope="row">up 10%</th><td>$271.77</td><td class="dn">($849)</td><td class="dn">($900)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.78 costs about ($577). Target at $17.33 makes about $578.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

Trend puts lost on average in the backtest, so keep it small and short.

Calls: none pass the tactical tier. The closest call contract failed on a 6.7% spread and 50% IV.

## Dropped for spread
- NEM Feb 19 $100P 9.4%

## Rejected
- **GLD** put: Jan 15 $335 volume 6, Feb 19 $335 volume 10. Open interest without trading.
- **JBL**: up 14% on its print, under a falling 50 day. Not chased.
- **LEN**: reports tonight.
- **LMND**, **MTDR**, **CLF**: insider buys, but all under falling 50 day lines.
- **IBM** calls: spreads 9% to 13%.


</div>
