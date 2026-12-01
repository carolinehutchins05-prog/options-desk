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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-01</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 1, 2026
Provisional plan on last night's closing chains. The 10:00 AM run confirms on live quotes.

## Today's Catalysts
- **SPY** closed $732.92 vs its 200 day $731.27, premarket $735.46. Core calls are open again.
- **RBRK** beat but trades down 15.7% premarket. **NIO** beat, down 4.5%. **CPRT** reported, down 4.1%.
- **MRVL**, **CRDO**, **MDB**, **OKTA** report after the close.
- ISM Manufacturing and JOLTS at 10 AM, payrolls Friday. No new entry before ISM prints.

## Best Available
Tactical tier, closing marks. The backtest showed trend puts lose on average, so puts stay small and short.

## AMZN CALL: Best Available, Tactical
- Why: best liquid call on the board, no dated catalyst.
- Trend: premarket $255.36, right on its 50 day $255.27, RSI 51.
- Contract: Jan 15 $260 call, mark $12.93, delta 0.54, IV 33.1%
- Liquidity: Spread 1.9%, open interest 19,623, volume 2,215, volume to OI 0.11
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($19.39), stop at 50% down ($6.46). Enter only if it holds the 50 day.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $260 call, Jan 15, 45 days left, stock $260.22</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,293</b></div><div><span>Most you can lose</span><b>$1,293</b></div><div><span>Each $1 the stock moves</span><b>about $54</b></div><div><span>Breakeven at expiry</span><b>$272.93 (up 4.9%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$247.21</td><td class="dn">($608)</td><td class="dn">($662)</td></tr><tr><th scope="row">down 3%</th><td>$252.41</td><td class="dn">($398)</td><td class="dn">($456)</td></tr><tr><th scope="row">down 1%</th><td>$257.62</td><td class="dn">($152)</td><td class="dn">($213)</td></tr><tr><th scope="row">up 1%</th><td>$262.82</td><td class="up">$131</td><td class="up">$69</td></tr><tr><th scope="row">up 3%</th><td>$268.03</td><td class="up">$448</td><td class="up">$387</td></tr><tr><th scope="row">up 5%</th><td>$273.23</td><td class="up">$797</td><td class="up">$738</td></tr><tr><th scope="row">up 10%</th><td>$286.24</td><td class="up">$1,793</td><td class="up">$1,744</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.46 costs about ($647). Target at $19.39 makes about $646.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## NOW PUT: Best Available, Tactical
- Why: deep downtrend, no dated catalyst.
- Trend: $90.97 vs falling 50 day $123.10, RSI 30, oversold.
- Contract: Jan 15 $95 put, mark $8.60, delta 0.56, IV 49.7%
- Liquidity: Spread 1.2%, open interest 3,409, volume 388, volume to OI 0.11
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($12.90), stop at 50% down ($4.30). Wait for a failed bounce.

<aside class="oc" aria-label="NOW contract detail"><div class="oc-title">NOW $95 put, Jan 15, 45 days left, stock $90.68</div><div class="oc-facts"><div><span>Cost to buy</span><b>$860</b></div><div><span>Most you can lose</span><b>$860</b></div><div><span>Each $1 the stock moves</span><b>about $56</b></div><div><span>Breakeven at expiry</span><b>$86.40 (down 4.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$86.15</td><td class="up">$273</td><td class="up">$251</td></tr><tr><th scope="row">down 3%</th><td>$87.96</td><td class="up">$155</td><td class="up">$131</td></tr><tr><th scope="row">down 1%</th><td>$89.77</td><td class="up">$45</td><td class="up">$20</td></tr><tr><th scope="row">up 1%</th><td>$91.59</td><td class="dn">($56)</td><td class="dn">($83)</td></tr><tr><th scope="row">up 3%</th><td>$93.40</td><td class="dn">($150)</td><td class="dn">($178)</td></tr><tr><th scope="row">up 5%</th><td>$95.21</td><td class="dn">($235)</td><td class="dn">($264)</td></tr><tr><th scope="row">up 10%</th><td>$99.75</td><td class="dn">($415)</td><td class="dn">($443)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.30 costs about ($430). Target at $12.90 makes about $430.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## QCOM PUT: Best Available, Tactical
- Why: under its 50 day, chips bouncing premarket.
- Trend: $172.02 premarket, RSI 51.
- Contract: Jan 15 $180 put, mark $17.25, delta 0.57, IV 51.1%
- Liquidity: Spread 3.5%, open interest 5,468, volume 192, volume to OI 0.04
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($25.88), stop at 50% down ($8.62). Wait for the bounce to fail.

<aside class="oc" aria-label="QCOM contract detail"><div class="oc-title">QCOM $180 put, Jan 15, 45 days left, stock $170.73</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,725</b></div><div><span>Most you can lose</span><b>$1,725</b></div><div><span>Each $1 the stock moves</span><b>about $57</b></div><div><span>Breakeven at expiry</span><b>$162.75 (down 4.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$162.19</td><td class="up">$522</td><td class="up">$479</td></tr><tr><th scope="row">down 3%</th><td>$165.61</td><td class="up">$297</td><td class="up">$251</td></tr><tr><th scope="row">down 1%</th><td>$169.02</td><td class="up">$87</td><td class="up">$38</td></tr><tr><th scope="row">up 1%</th><td>$172.44</td><td class="dn">($108)</td><td class="dn">($160)</td></tr><tr><th scope="row">up 3%</th><td>$175.85</td><td class="dn">($288)</td><td class="dn">($342)</td></tr><tr><th scope="row">up 5%</th><td>$179.27</td><td class="dn">($453)</td><td class="dn">($508)</td></tr><tr><th scope="row">up 10%</th><td>$187.80</td><td class="dn">($804)</td><td class="dn">($860)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $8.62 costs about ($863). Target at $25.88 makes about $863.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Rejected, and why
- **RBRK**: gapping down 15.7% under its 50 day. A put would chase the gap.
- **NIO**: under a falling 50 day, stock under $5.
- **CPRT**: print is a down gap, no call into it.
- **COIN**: far under a falling 50 day, crypto bounce argues against a put.
- **MRVL**: reports tonight, inside the holding window.
- **ZS**: trend passes, Jan chain spread 7.6% to 10% on yesterday's live quotes.
- **TGT** call: volume 63, under the tactical floor of 100.

SPY reclaimed its 200 day on a chip and crypto led bounce inside a correction. A hot ISM or a MRVL miss would favor the puts.

</div>
