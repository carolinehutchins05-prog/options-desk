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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-10</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 10, 2026
> Provisional plan on opening minute marks. The 10:00 AM run confirms on live quotes.

## Today's Catalysts
- Fed hiked Wednesday, dot plot shows two more hikes in 2027. CPI printed this morning.
- **AVGO** beat with bullish AI guidance, up 8.3%, but still under a falling 50 day.
- **CIEN** down 7.1% and **BIRK** down 18.5% after earnings. **COST** reports tonight.
- **SPY** $722.20 vs its 200 day $735.21. No Core call today, Tactical tier only.

## AMZN CALL: Best Available, Tactical
- Why: cleanest liquid uptrend left, no dated catalyst, earnings late January.
- Trend: $257.64 above a rising 50 day $256.39, RSI 50.
- Contract: Jan 15 $260 call, mark $10.60, delta 0.50, IV 34.7%
- Liquidity: Spread 3.8%, open interest 23,164, volume today 220, volume to OI 0.01
- Plan: Jan 15 expiry, limit $10.50, sell within about 3 to 5 trading days, or at +50% ($15.75), stop at 50% down ($5.25).

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $260 call, Jan 15, 36 days left, stock $257.64</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,060</b></div><div><span>Most you can lose</span><b>$1,060</b></div><div><span>Each $1 the stock moves</span><b>about $50</b></div><div><span>Breakeven at expiry</span><b>$270.60 (up 5.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$244.76</td><td class="dn">($544)</td><td class="dn">($603)</td></tr><tr><th scope="row">down 3%</th><td>$249.91</td><td class="dn">($362)</td><td class="dn">($426)</td></tr><tr><th scope="row">down 1%</th><td>$255.06</td><td class="dn">($142)</td><td class="dn">($211)</td></tr><tr><th scope="row">up 1%</th><td>$260.22</td><td class="up">$117</td><td class="up">$46</td></tr><tr><th scope="row">up 3%</th><td>$265.37</td><td class="up">$413</td><td class="up">$342</td></tr><tr><th scope="row">up 5%</th><td>$270.52</td><td class="up">$745</td><td class="up">$676</td></tr><tr><th scope="row">up 10%</th><td>$283.40</td><td class="up">$1,709</td><td class="up">$1,653</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.25 costs about ($525). Target at $15.75 makes about $525.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Puts
- Trend puts lost money on average in the backtest, so puts stay Tactical and small.
- No put cleared the Tactical tier. Closest was **GOOGL** Jan $280 put, blocked by a 4.3% spread at the open.

## Dropped for spread
- GOOGL $280P 4.3%, MSFT $460P 7.1%, AMD $440P 5.1%, HAS $120C 10.5%, CIEN $250P 19.6%

## Rejected
- **AAPL** $355C: breakeven $363.70 sits above the 52 week high $360.83.
- **PLTR** $190C: breakeven 6.4% above spot.
- **TSLA** $360P: breakeven 5.8% below spot, stock up 3.4% today.
- **AVGO**, **META** calls: 50 day is falling.
- **NVDA** put: RSI 34, already oversold. **MU**: earnings inside the holding window.

Hawkish Fed keeps the tape risk off, but the AVGO beat is lifting chips intraday. A break below SPY $715 would invalidate the call.

</div>
