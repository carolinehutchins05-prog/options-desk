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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-11</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 11, 2026
Live chain grading at 2:26 PM ET. Read only research, no trades placed.

## Regime
- The S&P 500 ETF is at $707.51, under its 200 day ($735.26). **No Core call today.**
- Everything below is Tactical. Trend puts lost about 6% a trade in the backtest, so keep them small and short.

## Best Available

## CVX PUT: Best Available, Tactical
- Why: oil down about 4% on recovering Gulf exports, CVX down 4.7% today.
- Trend: $200.20, 7.5% below its 50 day.
- Contract: Jan 15 $200 put, mark $5.78, delta 0.46, IV 25.3%
- Liquidity: Spread 2.6%, open interest 6,791, volume today 825, volume to OI 0.12
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Enter on a failed bounce under $203, not the low.

<aside class="oc" aria-label="CVX contract detail"><div class="oc-title">CVX $200 put, Jan 15, 35 days left, stock $200.20</div><div class="oc-facts"><div><span>Cost to buy</span><b>$578</b></div><div><span>Most you can lose</span><b>$578</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$194.22 (down 3.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$190.19</td><td class="up">$582</td><td class="up">$558</td></tr><tr><th scope="row">down 3%</th><td>$194.19</td><td class="up">$315</td><td class="up">$286</td></tr><tr><th scope="row">down 1%</th><td>$198.20</td><td class="up">$89</td><td class="up">$57</td></tr><tr><th scope="row">up 1%</th><td>$202.20</td><td class="dn">($95)</td><td class="dn">($128)</td></tr><tr><th scope="row">up 3%</th><td>$206.21</td><td class="dn">($240)</td><td class="dn">($271)</td></tr><tr><th scope="row">up 5%</th><td>$210.21</td><td class="dn">($349)</td><td class="dn">($376)</td></tr><tr><th scope="row">up 10%</th><td>$220.22</td><td class="dn">($503)</td><td class="dn">($519)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $2.89 costs about ($289). Target at $8.67 makes about $289.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## COP PUT: Best Available, Tactical
- Why: same oil driver, COP down 3.7% today.
- Trend: $130.23, 6.4% below its 50 day.
- Contract: Jan 15 $130 put, mark $4.53, delta 0.46, IV 30.1%
- Liquidity: Spread 3.3%, open interest 2,679, volume today 607, volume to OI 0.23
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Enter on a failed bounce under $132.

<aside class="oc" aria-label="COP contract detail"><div class="oc-title">COP $130 put, Jan 15, 35 days left, stock $130.23</div><div class="oc-facts"><div><span>Cost to buy</span><b>$453</b></div><div><span>Most you can lose</span><b>$453</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$125.47 (down 3.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$123.72</td><td class="up">$362</td><td class="up">$341</td></tr><tr><th scope="row">down 3%</th><td>$126.32</td><td class="up">$198</td><td class="up">$174</td></tr><tr><th scope="row">down 1%</th><td>$128.93</td><td class="up">$56</td><td class="up">$30</td></tr><tr><th scope="row">up 1%</th><td>$131.53</td><td class="dn">($63)</td><td class="dn">($90)</td></tr><tr><th scope="row">up 3%</th><td>$134.14</td><td class="dn">($161)</td><td class="dn">($186)</td></tr><tr><th scope="row">up 5%</th><td>$136.74</td><td class="dn">($239)</td><td class="dn">($262)</td></tr><tr><th scope="row">up 10%</th><td>$143.25</td><td class="dn">($363)</td><td class="dn">($379)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $2.27 costs about ($226). Target at $6.80 makes about $227.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AMZN PUT: Best Available, Tactical
- Why: no fresh catalyst, the weakest of the three. Below its 50 day but up 0.9% today.
- Trend: $252.03, 1.7% below its 50 day.
- Contract: Jan 15 $250 put, mark $9.88, delta 0.44, IV 36.6%
- Liquidity: Spread 2.5%, open interest 18,842, volume today 1,095, volume to OI 0.06
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Enter only on a break under $250.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $250 put, Jan 15, 35 days left, stock $252.03</div><div class="oc-facts"><div><span>Cost to buy</span><b>$988</b></div><div><span>Most you can lose</span><b>$988</b></div><div><span>Each $1 the stock moves</span><b>about $44</b></div><div><span>Breakeven at expiry</span><b>$240.12 (down 4.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$239.43</td><td class="up">$648</td><td class="up">$594</td></tr><tr><th scope="row">down 3%</th><td>$244.47</td><td class="up">$355</td><td class="up">$296</td></tr><tr><th scope="row">down 1%</th><td>$249.51</td><td class="up">$99</td><td class="up">$38</td></tr><tr><th scope="row">up 1%</th><td>$254.55</td><td class="dn">($120)</td><td class="dn">($182)</td></tr><tr><th scope="row">up 3%</th><td>$259.59</td><td class="dn">($306)</td><td class="dn">($365)</td></tr><tr><th scope="row">up 5%</th><td>$264.63</td><td class="dn">($459)</td><td class="dn">($515)</td></tr><tr><th scope="row">up 10%</th><td>$277.23</td><td class="dn">($725)</td><td class="dn">($766)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.94 costs about ($494). Target at $14.82 makes about $494.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Calls
- No call passes Tactical. Closest: UPS Jan 15 $110 call, blocked by spread 4.8%.

## Dropped for spread
- UPS $110C 4.8%, HD $350C 4.7%, DIS $135C 5.0%, XLE $59P 4.6%, XOM $155P 12.1%, OXY $50P 7.5%, SLB $45P 5.2%, NFLX $62P 5.6%, C $110P 4.7%

## Rejected
- SMH, XLK, LRCX, AMAT, MRVL, QCOM calls: all below their 50 day. Counter trend bounce.
- DIS call: RSI 72, above 70.
- NEM $110 put: volume today 62.
- CLF, SF, UEC: insider buys, but all below their 50 day.
- BORR: no listed Jan 15 strike near the money.


</div>
