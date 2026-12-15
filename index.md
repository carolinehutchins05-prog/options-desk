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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-15</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 15, 2026
Oil Drop Swing: OFF, WTI 5 day change down 6.9%, turns ON at $73.81.
> Live chain grading at 9:51 AM ET. Read only research, no trades placed.

## Market Regime
- The S&P 500 is about 5% below its 200 day average. No Core call clears today.
- Puts are Tactical only. Trend puts lose on average in the backtest, so keep them small.

## Best Available
## IWM PUT: Best Available, Tactical
- Why: small caps lag the bounce, PPI today, the Fed hiked last week.
- Trend: $260.66, 5.1% under a falling 50 day ($274.55).
- Contract: Jan 15 $260 put, mark $5.98, delta 0.46, IV 22.0%
- Liquidity: Spread 0.8%, open interest 79,427, volume today 511, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($8.96), stop at 50% down ($2.99). Enter only below $260 after the PPI reaction.

<aside class="oc" aria-label="IWM contract detail"><div class="oc-title">IWM $260 put, Jan 15, 31 days left, stock $260.66</div><div class="oc-facts"><div><span>Cost to buy</span><b>$598</b></div><div><span>Most you can lose</span><b>$598</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$254.02 (down 2.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$247.63</td><td class="up">$780</td><td class="up">$755</td></tr><tr><th scope="row">down 3%</th><td>$252.84</td><td class="up">$417</td><td class="up">$383</td></tr><tr><th scope="row">down 1%</th><td>$258.05</td><td class="up">$116</td><td class="up">$77</td></tr><tr><th scope="row">up 1%</th><td>$263.27</td><td class="dn">($119)</td><td class="dn">($159)</td></tr><tr><th scope="row">up 3%</th><td>$268.48</td><td class="dn">($293)</td><td class="dn">($329)</td></tr><tr><th scope="row">up 5%</th><td>$273.69</td><td class="dn">($413)</td><td class="dn">($443)</td></tr><tr><th scope="row">up 10%</th><td>$286.73</td><td class="dn">($556)</td><td class="dn">($568)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $2.99 costs about ($299). Target at $8.96 makes about $298.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- Calls: nothing passed the Tactical tier. Closest was IBM Jan 15 $265 call, blocked by an 8.8% spread.
- Other puts: nothing else passed. BA Jan 15 $150 put was blocked by a 12% spread.

## Gapped Past Entry
- **IBM** fell 2.5% to $263.91. The premarket $270 call now needs a 7.2% move. Dead today.

## Dropped for spread
- IBM $265C 8.8%, BA $150P 12%, SMH $415P 7.6%, XLC $110C 21%

## Rejected, and why
- **MTDR** call: $42.82, 18% under its 50 day despite insider buying.
- **XBI** $156 call: open interest 22, volume 1.


</div>
