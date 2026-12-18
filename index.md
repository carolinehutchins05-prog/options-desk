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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-18</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 18, 2026

Oil Drop Swing: OFF, WTI 5 day change up 4.6%, turns ON at $69.77.

Live chain grading at 12:05 PM ET. Read only research, no trades placed.

## Market Gate
- **SPY** $728.11 vs 200 day $733.66, below it. No Core call clears. Puts are Tactical only.

## Rejected
- **CCL** Jan 15 $31 call: spread 5.2%.
- **NKE** Jan 15 $32.5 put: spread 10.0%.
- **DRI**: new 52 week high today.
- **ACN**, **KMX**: under or on a falling 50 day.
- **LIF**, **USAR**, **XPRO**: insider buys, but each sits below a falling 50 day.

## Dropped for spread
- CCL $31C 5.2%, NKE $32.5P 10.0%, Dec 31 screen puts 7% to 12%

## Best Available

## AMZN CALL: Best Available, Tactical
- Why: dip in an uptrend, reports after expiry.
- Trend: $266.01 above a flat 50 day $256.39, RSI 53.
- Contract: Jan 15 $265 call, mark $9.93, delta 0.55, IV 30.8%
- Liquidity: Spread 2.5%, open interest 16,315, volume today 2,120, volume to OI 0.13
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($14.89), stop at 50% down ($4.96).

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $265 call, Jan 15, 28 days left, stock $266.01</div><div class="oc-facts"><div><span>Cost to buy</span><b>$993</b></div><div><span>Most you can lose</span><b>$993</b></div><div><span>Each $1 the stock moves</span><b>about $55</b></div><div><span>Breakeven at expiry</span><b>$274.93 (up 3.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$252.71</td><td class="dn">($588)</td><td class="dn">($648)</td></tr><tr><th scope="row">down 3%</th><td>$258.03</td><td class="dn">($398)</td><td class="dn">($466)</td></tr><tr><th scope="row">down 1%</th><td>$263.35</td><td class="dn">($157)</td><td class="dn">($230)</td></tr><tr><th scope="row">up 1%</th><td>$268.67</td><td class="up">$135</td><td class="up">$61</td></tr><tr><th scope="row">up 3%</th><td>$273.99</td><td class="up">$475</td><td class="up">$405</td></tr><tr><th scope="row">up 5%</th><td>$279.31</td><td class="up">$860</td><td class="up">$796</td></tr><tr><th scope="row">up 10%</th><td>$292.61</td><td class="up">$1,971</td><td class="up">$1,928</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.96 costs about ($497). Target at $14.89 makes about $496.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## XOM PUT: Best Available, Tactical
- Why: below a falling 50 day with oil near $80.
- Trend: $154.00 vs 50 day $167.50, up 2.6% today.
- Contract: Jan 15 $155 put, mark $4.45, delta 0.51, IV 24.6%
- Liquidity: Spread 2.2%, open interest 4,223, volume today 130, volume to OI 0.03
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($6.68), stop at 50% down ($2.23).

<aside class="oc" aria-label="XOM contract detail"><div class="oc-title">XOM $155 put, Jan 15, 28 days left, stock $154.00</div><div class="oc-facts"><div><span>Cost to buy</span><b>$445</b></div><div><span>Most you can lose</span><b>$445</b></div><div><span>Each $1 the stock moves</span><b>about $51</b></div><div><span>Breakeven at expiry</span><b>$150.55 (down 2.2%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$146.30</td><td class="up">$495</td><td class="up">$480</td></tr><tr><th scope="row">down 3%</th><td>$149.38</td><td class="up">$269</td><td class="up">$247</td></tr><tr><th scope="row">down 1%</th><td>$152.46</td><td class="up">$76</td><td class="up">$49</td></tr><tr><th scope="row">up 1%</th><td>$155.54</td><td class="dn">($80)</td><td class="dn">($109)</td></tr><tr><th scope="row">up 3%</th><td>$158.62</td><td class="dn">($201)</td><td class="dn">($228)</td></tr><tr><th scope="row">up 5%</th><td>$161.70</td><td class="dn">($289)</td><td class="dn">($312)</td></tr><tr><th scope="row">up 10%</th><td>$169.40</td><td class="dn">($403)</td><td class="dn">($415)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $2.23 costs about ($222). Target at $6.68 makes about $223.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## MSFT PUT: Best Available, Tactical
- Why: below a falling 50 day, RSI weak. Large bullish call flow is the risk.
- Trend: $449.49 vs 50 day $503.24.
- Contract: Jan 15 $450 put, mark $15.45, delta 0.47, IV 32.0%
- Liquidity: Spread 1.9%, open interest 18,783, volume today 251, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($23.18), stop at 50% down ($7.73).

<aside class="oc" aria-label="MSFT contract detail"><div class="oc-title">MSFT $450 put, Jan 15, 28 days left, stock $449.49</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,545</b></div><div><span>Most you can lose</span><b>$1,545</b></div><div><span>Each $1 the stock moves</span><b>about $47</b></div><div><span>Breakeven at expiry</span><b>$434.55 (down 3.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$427.02</td><td class="up">$1,297</td><td class="up">$1,213</td></tr><tr><th scope="row">down 3%</th><td>$436.01</td><td class="up">$707</td><td class="up">$608</td></tr><tr><th scope="row">down 1%</th><td>$445.00</td><td class="up">$197</td><td class="up">$89</td></tr><tr><th scope="row">up 1%</th><td>$453.98</td><td class="dn">($229)</td><td class="dn">($340)</td></tr><tr><th scope="row">up 3%</th><td>$462.97</td><td class="dn">($576)</td><td class="dn">($682)</td></tr><tr><th scope="row">up 5%</th><td>$471.96</td><td class="dn">($849)</td><td class="dn">($946)</td></tr><tr><th scope="row">up 10%</th><td>$494.44</td><td class="dn">($1,272)</td><td class="dn">($1,334)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $7.73 costs about ($772). Target at $23.18 makes about $773.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>


</div>
