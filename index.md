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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-14</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 14, 2026
Live chain grading at 9:55 AM ET. Read only research, no trades placed.

Oil Drop Swing: OFF, WTI 5 day change down 4.1%, turns ON at $74.06.

## Regime
- The S&P 500 ETF is at 710.95, below its 200 day of 735. No Core call clears today.

## Best Available

## QQQ PUT: Best Available, Tactical
- Why: no named catalyst, trend only. Trend puts lost on average in the backtest, so keep it small.
- Trend: 649.23, 5.7% under a falling 50 day of 688.70. Up 1.35% today, wait for the bounce to fail.
- Contract: Jan 15 $650 put, mark $20.14, delta 0.47, IV 27.3%
- Liquidity: Spread 0.6%, open interest 55,374, volume today 447, volume to OI 0.01
- Plan: Jan 15 expiry, enter only if QQQ trades back under 645, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="QQQ contract detail"><div class="oc-title">QQQ $650 put, Jan 15, 32 days left, stock $649.23</div><div class="oc-facts"><div><span>Cost to buy</span><b>$2,014</b></div><div><span>Most you can lose</span><b>$2,014</b></div><div><span>Each $1 the stock moves</span><b>about $47</b></div><div><span>Breakeven at expiry</span><b>$629.86 (down 3.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$616.77</td><td class="up">$1,912</td><td class="up">$1,824</td></tr><tr><th scope="row">down 3%</th><td>$629.75</td><td class="up">$1,039</td><td class="up">$932</td></tr><tr><th scope="row">down 1%</th><td>$642.74</td><td class="up">$294</td><td class="up">$174</td></tr><tr><th scope="row">up 1%</th><td>$655.72</td><td class="dn">($320)</td><td class="dn">($444)</td></tr><tr><th scope="row">up 3%</th><td>$668.71</td><td class="dn">($809)</td><td class="dn">($926)</td></tr><tr><th scope="row">up 5%</th><td>$681.69</td><td class="dn">($1,182)</td><td class="dn">($1,288)</td></tr><tr><th scope="row">up 10%</th><td>$714.15</td><td class="dn">($1,727)</td><td class="dn">($1,789)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $10.07 costs about ($1,007). Target at $30.21 makes about $1,007.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

No call passed the Tactical tier. The closest, GE Jan 15 $340 call, failed on spread at 11.7%.

## Dropped for spread
- GE $340C 11.7%, UPS $110C 12.8%, CMCSA $26C 12.5%, XLE $59P 9.1%, XLF $55P 9.7%, SMH $435P 6.1%, AMZN $255P 4.0%

## Rejected
- GLD $338P: volume today 1.
- INTC $55P: IV 70.9%.
- SF, MTDR, UEC: insider buying, but all trade under falling 50 day averages.

### Corporate
- SF: CEO bought $1.0M on Dec 11 at $62.50.
- MTDR: Chairman and CEO bought twice, $641K total.
- UEC: CEO, CFO and EVP all bought Dec 11, about $252K combined.

Every call side sector ETF is still under its 50 day, so today's rally is a counter trend bounce. Tonight's ORCL report is the swing factor.

</div>
