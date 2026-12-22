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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-22</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 22, 2026
Oil Drop Swing: OFF, WTI 5 day change up 10.6%, turns ON at $70.51.
> Live chain grading at 10:43 ET. Read only research, no trades placed.

## Market Gate
- **SPY** $727.84, 1.1% below its 200 day ($736.18). Caution zone: calls only on names above both averages, half size.
- Chip export bill (S.6088) hit semis: SMH down 5.3%, NVDA down 4.0%, AMD down 7.2%.

## Gapped Past Entry
- **NVDA PUT: gapped**. Stock down 4.0% to $135.81, Jan $135 put break even now 5.3% away. Wait for a bounce.
- **AVGO CALL: dead chain**. Jan $385 call open interest 56.

## Rejected, and why
- **AVGO** Feb $380 call: break even 6.9% away, IV 43.6%.
- **AMZN** Feb $270 call: break even 5.9% away; every other gate passes.
- **META** Feb $730 call: IV 41.9%, volume 27.
- **PLTR** Jan $205 call: open interest 92.
- **AMD** Feb $470 put: IV 62.8%.
- **MU** Feb $770 put: IV 56.5%, open interest 873.
- **NVDA** Feb $135 put: IV 49.2%, break even 7.8% away.
- **MCHP**: CEO bought about $1.98M, but price sits under a falling 50 day.
- **DAL**: Berkshire bought about 3.1M shares, but price sits under its 50 day.

## Dropped for spread
- SMH Feb $440P 4.1%, XLK Feb $164P 9.8%

## Best Available

## AMZN CALL: Best Available, Tactical
- Why: no dated catalyst. Green 0.8% on a chip selloff day, above rising 50 and 200 day, RSI 61.
- Contract: Jan 15 $270 call, mark $9.33, delta 0.56, IV 28.9%
- Liquidity: Spread 1.6%, open interest 31,490, volume today 3,570, volume to OI 0.11
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Reports Feb 4, after expiry.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $270 call, Jan 15, 24 days left, stock $271.81</div><div class="oc-facts"><div><span>Cost to buy</span><b>$933</b></div><div><span>Most you can lose</span><b>$933</b></div><div><span>Each $1 the stock moves</span><b>about $56</b></div><div><span>Breakeven at expiry</span><b>$279.33 (up 2.8%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$258.22</td><td class="dn">($599)</td><td class="dn">($660)</td></tr><tr><th scope="row">down 3%</th><td>$263.66</td><td class="dn">($411)</td><td class="dn">($483)</td></tr><tr><th scope="row">down 1%</th><td>$269.09</td><td class="dn">($164)</td><td class="dn">($241)</td></tr><tr><th scope="row">up 1%</th><td>$274.53</td><td class="up">$142</td><td class="up">$66</td></tr><tr><th scope="row">up 3%</th><td>$279.96</td><td class="up">$506</td><td class="up">$435</td></tr><tr><th scope="row">up 5%</th><td>$285.40</td><td class="up">$918</td><td class="up">$857</td></tr><tr><th scope="row">up 10%</th><td>$298.99</td><td class="up">$2,103</td><td class="up">$2,068</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.67 costs about ($466). Target at $14.00 makes about $467.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## META CALL: Best Available, Tactical
- Why: no dated catalyst. Holding green 1.6% while chips sell.
- Contract: Jan 15 $735 call, mark $26.75, delta 0.52, IV 35.1%
- Liquidity: Spread 1.1%, open interest 2,772, volume today 113, volume to OI 0.04
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="META contract detail"><div class="oc-title">META $735 call, Jan 15, 24 days left, stock $733.90</div><div class="oc-facts"><div><span>Cost to buy</span><b>$2,675</b></div><div><span>Most you can lose</span><b>$2,675</b></div><div><span>Each $1 the stock moves</span><b>about $52</b></div><div><span>Breakeven at expiry</span><b>$761.75 (up 3.8%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$697.20</td><td class="dn">($1,561)</td><td class="dn">($1,760)</td></tr><tr><th scope="row">down 3%</th><td>$711.88</td><td class="dn">($1,059)</td><td class="dn">($1,287)</td></tr><tr><th scope="row">down 1%</th><td>$726.56</td><td class="dn">($426)</td><td class="dn">($672)</td></tr><tr><th scope="row">up 1%</th><td>$741.24</td><td class="up">$340</td><td class="up">$89</td></tr><tr><th scope="row">up 3%</th><td>$755.92</td><td class="up">$1,236</td><td class="up">$993</td></tr><tr><th scope="row">up 5%</th><td>$770.60</td><td class="up">$2,251</td><td class="up">$2,026</td></tr><tr><th scope="row">up 10%</th><td>$807.29</td><td class="up">$5,210</td><td class="up">$5,054</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $13.38 costs about ($1,337). Target at $40.13 makes about $1,338.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## SPY PUT: Best Available, Tactical
- Why: export bill selloff, 20 year auction today, PCE Dec 23. Below its 50 and 200 day.
- Contract: Jan 15 $730 put, mark $10.43, delta 0.50, IV 13.7%
- Liquidity: Spread 0.9%, open interest 19,285, volume today 1,156, volume to OI 0.06
- Plan: enter on a failed bounce into $731 to $733, sell within 3 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="SPY contract detail"><div class="oc-title">SPY $730 put, Jan 15, 24 days left, stock $727.84</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,043</b></div><div><span>Most you can lose</span><b>$1,043</b></div><div><span>Each $1 the stock moves</span><b>about $50</b></div><div><span>Breakeven at expiry</span><b>$719.57 (down 1.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$691.45</td><td class="up">$2,703</td><td class="up">$2,706</td></tr><tr><th scope="row">down 3%</th><td>$706.00</td><td class="up">$1,428</td><td class="up">$1,396</td></tr><tr><th scope="row">down 1%</th><td>$720.56</td><td class="up">$387</td><td class="up">$320</td></tr><tr><th scope="row">up 1%</th><td>$735.12</td><td class="dn">($339)</td><td class="dn">($415)</td></tr><tr><th scope="row">up 3%</th><td>$749.68</td><td class="dn">($754)</td><td class="dn">($812)</td></tr><tr><th scope="row">up 5%</th><td>$764.23</td><td class="dn">($946)</td><td class="dn">($977)</td></tr><tr><th scope="row">up 10%</th><td>$800.62</td><td class="dn">($1,040)</td><td class="dn">($1,042)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.21 costs about ($522). Target at $15.64 makes about $521.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AAPL PUT: Best Available, Tactical
- Why: no dated catalyst. Just under a flat 50 day, RSI 49. Weakest of the set.
- Contract: Jan 15 $345 put, mark $7.65, delta 0.51, IV 20.5%
- Liquidity: Spread 2.6%, open interest 12,212, volume today 177, volume to OI 0.01
- Plan: enter only below $342.58, sell within 3 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $345 put, Jan 15, 24 days left, stock $343.23</div><div class="oc-facts"><div><span>Cost to buy</span><b>$765</b></div><div><span>Most you can lose</span><b>$765</b></div><div><span>Each $1 the stock moves</span><b>about $51</b></div><div><span>Breakeven at expiry</span><b>$337.35 (down 1.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$326.07</td><td class="up">$1,173</td><td class="up">$1,152</td></tr><tr><th scope="row">down 3%</th><td>$332.93</td><td class="up">$629</td><td class="up">$590</td></tr><tr><th scope="row">down 1%</th><td>$339.80</td><td class="up">$175</td><td class="up">$123</td></tr><tr><th scope="row">up 1%</th><td>$346.66</td><td class="dn">($175)</td><td class="dn">($232)</td></tr><tr><th scope="row">up 3%</th><td>$353.53</td><td class="dn">($423)</td><td class="dn">($474)</td></tr><tr><th scope="row">up 5%</th><td>$360.39</td><td class="dn">($582)</td><td class="dn">($622)</td></tr><tr><th scope="row">up 10%</th><td>$377.55</td><td class="dn">($739)</td><td class="dn">($750)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.83 costs about ($382). Target at $11.48 makes about $383.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- Third call: none passed; AVGO Jan $385 call failed open interest. Third put: NVDA Jan $135 put break even 5.3%, over the 5% line.
- Trend puts lose on average in the backtest, so puts stay small.


</div>
