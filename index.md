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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-04</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 4, 2026
Live chain grading at 10:32 ET. Read only research, no trades placed.

- **SPY** at $730.35, down 1.2%, below its 200 day ($734.43). Core calls closed today, Tactical tier only.
- Tape: SMH down 6.4%, XLK down 3.8%, QQQ down 2.5%. XLP up 2.1%, XLV up 1.7%.
- Fed decision Wed Dec 9 sits inside any 3 to 5 day hold. Sell before it.

## Best Available
Tactical only. Trend puts lose on average in the backtest, so keep them small.

## QQQ PUT: Best Available, Tactical
- Why: chip led tech unwind, QQQ 6.4% under a falling 50 day.
- Trend: $655.36 vs 50 day $700.03.
- Contract: Jan 15 $655 put, mark $21.98, delta 0.46, IV 26.7%, cost $2,198.
- Liquidity: Spread 0.8%, open interest 15,006, volume today 2,806, volume to OI 0.19
- Plan: Jan 15 expiry, sell within about 3 trading days and before Dec 9, or at +50%, stop at 50% down. Enter only on a failed bounce under $660.

<aside class="oc" aria-label="QQQ contract detail"><div class="oc-title">QQQ $655 put, Jan 15, 42 days left, stock $655.36</div><div class="oc-facts"><div><span>Cost to buy</span><b>$2,198</b></div><div><span>Most you can lose</span><b>$2,198</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$633.02 (down 3.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$622.59</td><td class="up">$1,848</td><td class="up">$1,770</td></tr><tr><th scope="row">down 3%</th><td>$635.70</td><td class="up">$1,011</td><td class="up">$919</td></tr><tr><th scope="row">down 1%</th><td>$648.81</td><td class="up">$291</td><td class="up">$191</td></tr><tr><th scope="row">up 1%</th><td>$661.91</td><td class="dn">($312)</td><td class="dn">($414)</td></tr><tr><th scope="row">up 3%</th><td>$675.02</td><td class="dn">($802)</td><td class="dn">($901)</td></tr><tr><th scope="row">up 5%</th><td>$688.13</td><td class="dn">($1,189)</td><td class="dn">($1,280)</td></tr><tr><th scope="row">up 10%</th><td>$720.90</td><td class="dn">($1,794)</td><td class="dn">($1,854)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $10.99 costs about ($1,099). Target at $32.97 makes about $1,099.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## MSFT PUT: Best Available, Tactical
- Why: down 2.9% today in the AI unwind, 12.4% under a falling 50 day. RSI near 31, stretched.
- Trend: $453.55 vs 50 day $517.70.
- Contract: Jan 15 $455 put, mark $19.90, delta 0.47, IV 33.3%, cost $1,990.
- Liquidity: Spread 2.0%, open interest 7,277, volume today 426, volume to OI 0.06
- Plan: Jan 15 expiry, sell within about 3 trading days and before Dec 9, or at +50%, stop at 50% down.

<aside class="oc" aria-label="MSFT contract detail"><div class="oc-title">MSFT $455 put, Jan 15, 42 days left, stock $453.55</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,990</b></div><div><span>Most you can lose</span><b>$1,990</b></div><div><span>Each $1 the stock moves</span><b>about $47</b></div><div><span>Breakeven at expiry</span><b>$435.10 (down 4.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$430.87</td><td class="up">$1,258</td><td class="up">$1,184</td></tr><tr><th scope="row">down 3%</th><td>$439.94</td><td class="up">$697</td><td class="up">$614</td></tr><tr><th scope="row">down 1%</th><td>$449.01</td><td class="up">$201</td><td class="up">$113</td></tr><tr><th scope="row">up 1%</th><td>$458.09</td><td class="dn">($228)</td><td class="dn">($318)</td></tr><tr><th scope="row">up 3%</th><td>$467.16</td><td class="dn">($594)</td><td class="dn">($683)</td></tr><tr><th scope="row">up 5%</th><td>$476.23</td><td class="dn">($899)</td><td class="dn">($984)</td></tr><tr><th scope="row">up 10%</th><td>$498.91</td><td class="dn">($1,437)</td><td class="dn">($1,503)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $9.95 costs about ($995). Target at $29.85 makes about $995.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Calls
- No call listed today. Closest is XLV Jan 15 $185 call, blocked by spread 5.8% and volume 53.

## Dropped for spread
- XLV $185C 5.8%, XLP $94C 7.1%, XLB $52C 37%, XLK $160P 8.6%, SMH $440P 4.2%, CGON $85C 43%

## Rejected, and why
- **AMZN** call: under its rising 50 day.
- **KRT** call: CEO bought twice this week, but the stock is under a falling 50 day.
- **GPRE** call: five insider buying cluster, but under a falling 50 day.
- **CGON** call: CEO bought $1.71M, trend passes, chain is dead (open interest 122, volume 0).


</div>
