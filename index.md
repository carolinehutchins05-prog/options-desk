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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-16</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 16, 2026
Provisional plan on last night's closing chains. The 10:00 AM run confirms on live quotes.

## Market Setup
- SPY closed 688.57, under its 200 day at 735.40. No core call clears today.
- Hot core PPI (0.4% in November, Dec 15) put a January hike on the table.
- Chips bouncing premarket, QQQ up 1.1%.

## Best Available

## AAPL PUT: Best Available, Tactical
- Why: rate scare from the Dec 15 PPI print. Macro reason, not a company print.
- Trend: 327.68, under a flat 50 day of 345.85, RSI 33.
- Contract: Jan 15 $325 put, mark $8.45, delta 0.42, IV 27.5%
- Liquidity: Spread 2.4%, open interest 14,143, volume today 2,835, volume to OI 0.20
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Earnings late January, outside the window.

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $325 put, Jan 15, 30 days left, stock $327.68</div><div class="oc-facts"><div><span>Cost to buy</span><b>$845</b></div><div><span>Most you can lose</span><b>$845</b></div><div><span>Each $1 the stock moves</span><b>about $42</b></div><div><span>Breakeven at expiry</span><b>$316.55 (down 3.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$311.30</td><td class="up">$895</td><td class="up">$845</td></tr><tr><th scope="row">down 3%</th><td>$317.85</td><td class="up">$480</td><td class="up">$420</td></tr><tr><th scope="row">down 1%</th><td>$324.40</td><td class="up">$133</td><td class="up">$68</td></tr><tr><th scope="row">up 1%</th><td>$330.96</td><td class="dn">($147)</td><td class="dn">($210)</td></tr><tr><th scope="row">up 3%</th><td>$337.51</td><td class="dn">($363)</td><td class="dn">($421)</td></tr><tr><th scope="row">up 5%</th><td>$344.06</td><td class="dn">($523)</td><td class="dn">($573)</td></tr><tr><th scope="row">up 10%</th><td>$360.45</td><td class="dn">($744)</td><td class="dn">($770)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.23 costs about ($422). Target at $12.68 makes about $423.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AMZN PUT: Best Available, Tactical
- Why: same rate scare from the Dec 15 PPI print.
- Trend: 250.87, under a flat 50 day of 256.52, RSI 45.7.
- Contract: Jan 15 $250 put, mark $9.85, delta 0.45, IV 37.6%
- Liquidity: Spread 1.0%, open interest 17,635, volume today 1,839, volume to OI 0.10
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Thin ask size, recheck at 10 AM.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $250 put, Jan 15, 30 days left, stock $250.87</div><div class="oc-facts"><div><span>Cost to buy</span><b>$985</b></div><div><span>Most you can lose</span><b>$985</b></div><div><span>Each $1 the stock moves</span><b>about $45</b></div><div><span>Breakeven at expiry</span><b>$240.15 (down 4.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$238.33</td><td class="up">$673</td><td class="up">$614</td></tr><tr><th scope="row">down 3%</th><td>$243.34</td><td class="up">$368</td><td class="up">$303</td></tr><tr><th scope="row">down 1%</th><td>$248.36</td><td class="up">$102</td><td class="up">$33</td></tr><tr><th scope="row">up 1%</th><td>$253.38</td><td class="dn">($126)</td><td class="dn">($195)</td></tr><tr><th scope="row">up 3%</th><td>$258.40</td><td class="dn">($317)</td><td class="dn">($384)</td></tr><tr><th scope="row">up 5%</th><td>$263.41</td><td class="dn">($474)</td><td class="dn">($537)</td></tr><tr><th scope="row">up 10%</th><td>$275.96</td><td class="dn">($741)</td><td class="dn">($787)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.93 costs about ($492). Target at $14.78 makes about $493.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Calls
- No call clears. Closest is IBM Jan 15 $270 call, blocked by a 9.0% spread and breakeven 5.4% above spot.
- Trend puts lost on average in the backtest, so keep puts small and short.

## Dropped for spread
- IBM $270C 9.0%, IBM $265C 13.3%, BA $150P 6.9%

## Rejected
- MU: earnings Dec 17, inside the holding window.
- META: falling 50 day.
- ORCL: under a falling 50 day despite the cloud beat.
- JBL: gapping 19% on its print under a falling 50 day.
- HEI: open interest 32 on the near strike.
- NVDA put: IV 69.9%, breakeven 6.8% away.

Chips are bouncing but SPY sits well under its 200 day. A close back above Tuesday's highs kills the put lean.

</div>
