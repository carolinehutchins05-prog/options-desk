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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-08</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 8, 2026
Live chain grading at 10:51 AM ET. Read only research, no trades placed.

- SPY is below its 200 day (722.78 vs 734.81). No Core call clears today.
- No 45 to 60 day monthly exists, so contracts are graded on the Tactical tier.
- Fed decision Wed Dec 9 at 2 PM ET. Enter nothing before the print.

## Best Available

## IWM PUT: Best Available, Tactical
- Why: small caps lagging into a possibly hawkish Fed. Trend puts lose on average, keep it small.
- Trend: IWM 270.25, below a falling 50 day (275.88), RSI 46.6.
- Contract: Jan 15 $270 put, mark $7.74, delta 0.48, IV 23.1%
- Liquidity: Spread 1.9%, open interest 55,866, volume today 192, volume to OI 0.003
- Plan: Jan 15 expiry, enter after the Fed if IWM holds under $271.50, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="IWM contract detail"><div class="oc-title">IWM $270 put, Jan 15, 38 days left, stock $270.25</div><div class="oc-facts"><div><span>Cost to buy</span><b>$774</b></div><div><span>Most you can lose</span><b>$774</b></div><div><span>Each $1 the stock moves</span><b>about $48</b></div><div><span>Breakeven at expiry</span><b>$262.26 (down 3.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$256.74</td><td class="up">$785</td><td class="up">$756</td></tr><tr><th scope="row">down 3%</th><td>$262.14</td><td class="up">$426</td><td class="up">$390</td></tr><tr><th scope="row">down 1%</th><td>$267.55</td><td class="up">$121</td><td class="up">$82</td></tr><tr><th scope="row">up 1%</th><td>$272.95</td><td class="dn">($127)</td><td class="dn">($167)</td></tr><tr><th scope="row">up 3%</th><td>$278.36</td><td class="dn">($321)</td><td class="dn">($360)</td></tr><tr><th scope="row">up 5%</th><td>$283.76</td><td class="dn">($468)</td><td class="dn">($502)</td></tr><tr><th scope="row">up 10%</th><td>$297.28</td><td class="dn">($675)</td><td class="dn">($693)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.87 costs about ($387). Target at $11.61 makes about $387.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## QQQ PUT: Best Available, Tactical
- Why: Nasdaq bounce under a falling 50 day, Fed plus a major chip earnings report Wednesday.
- Trend: QQQ 647.09, 50 day 696.29, RSI 42.7.
- Contract: Jan 15 $645 put, mark $21.98, delta 0.46, IV 28.7%
- Liquidity: Spread 0.7%, open interest 11,363, volume today 418, volume to OI 0.04
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="QQQ contract detail"><div class="oc-title">QQQ $645 put, Jan 15, 38 days left, stock $647.09</div><div class="oc-facts"><div><span>Cost to buy</span><b>$2,198</b></div><div><span>Most you can lose</span><b>$2,198</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$623.02 (down 3.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$614.74</td><td class="up">$1,777</td><td class="up">$1,682</td></tr><tr><th scope="row">down 3%</th><td>$627.68</td><td class="up">$971</td><td class="up">$862</td></tr><tr><th scope="row">down 1%</th><td>$640.62</td><td class="up">$277</td><td class="up">$159</td></tr><tr><th scope="row">up 1%</th><td>$653.56</td><td class="dn">($306)</td><td class="dn">($425)</td></tr><tr><th scope="row">up 3%</th><td>$666.50</td><td class="dn">($783)</td><td class="dn">($897)</td></tr><tr><th scope="row">up 5%</th><td>$679.44</td><td class="dn">($1,162)</td><td class="dn">($1,267)</td></tr><tr><th scope="row">up 10%</th><td>$711.80</td><td class="dn">($1,766)</td><td class="dn">($1,836)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $10.99 costs about ($1,099). Target at $32.97 makes about $1,099.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## BAC PUT: Best Available, Tactical
- Why: new 52 week low today at 45.96, banks weak. RSI 30, bounce risk.
- Trend: BAC 46.59, below a falling 50 day (50.80).
- Contract: Jan 15 $47 put, mark $2.23, delta 0.54, IV 31.5%
- Liquidity: Spread 3.1%, open interest 36,883, volume today 189, volume to OI 0.005
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Earnings about Jan 14, sell before.

<aside class="oc" aria-label="BAC contract detail"><div class="oc-title">BAC $47 put, Jan 15, 38 days left, stock $46.59</div><div class="oc-facts"><div><span>Cost to buy</span><b>$223</b></div><div><span>Most you can lose</span><b>$223</b></div><div><span>Each $1 the stock moves</span><b>about $54</b></div><div><span>Breakeven at expiry</span><b>$44.77 (down 3.9%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$44.26</td><td class="up">$133</td><td class="up">$125</td></tr><tr><th scope="row">down 3%</th><td>$45.19</td><td class="up">$74</td><td class="up">$65</td></tr><tr><th scope="row">down 1%</th><td>$46.12</td><td class="up">$21</td><td class="up">$11</td></tr><tr><th scope="row">up 1%</th><td>$47.06</td><td class="dn">($25)</td><td class="dn">($35)</td></tr><tr><th scope="row">up 3%</th><td>$47.99</td><td class="dn">($64)</td><td class="dn">($75)</td></tr><tr><th scope="row">up 5%</th><td>$48.92</td><td class="dn">($98)</td><td class="dn">($108)</td></tr><tr><th scope="row">up 10%</th><td>$51.25</td><td class="dn">($158)</td><td class="dn">($166)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $1.12 costs about ($111). Target at $3.35 makes about $112.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Calls
- No call passes the Tactical tier. Closest: AMZN Jan 15 $260 call, spread 1.8%, open interest 21,226, volume 2,846, blocked by break even 5.3% away (limit 5%).

## Dropped for spread
- JPM $310P 5.7%, XLK $160P 5.9%, SMH $425P 4.6%, XLV $185C 6.3%

## Rejected
- TSLA $360 put: break even 5.9% away.
- GLXY, CUBI, FRME: insider buys, but all below the 50 day.


</div>
