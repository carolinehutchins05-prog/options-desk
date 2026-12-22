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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-22</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 22, 2026
Provisional plan on last night's closing chains. The 10:00 AM run confirms on live quotes.

## Today's Catalysts
- The House passed the chip export bill 331 to 0. Semis are down 4% to 5% premarket.
- **AVGO** reportedly agreed to backstop funding for OpenAI custom chips on Dec 21.
- **SPY caution zone**: closed $731.48 vs its 200 day near $736, about 0.6% below. Calls only on names above both averages, at half size.
- No contract clears every core gate today. Everything below is Tactical.

## Best Available

## AVGO CALL: Best Available, Tactical
- Why: OpenAI custom chip funding backstop, Dec 21. The export bill is today's headwind.
- Trend: $399.79 vs rising 50 day $335.54 and 200 day $368.59, RSI 69.
- Contract: Jan 15 $400 call, mark $15.05, delta 0.49, IV 40.2%
- Liquidity: Spread 1.3%, open interest 19,669, volume today 2,175, volume to OI 0.11
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down ($7.53). Premarket near $384, so use the live strike nearest the money.

<aside class="oc" aria-label="AVGO contract detail"><div class="oc-title">AVGO $400 call, Jan 15, 24 days left, stock $399.79</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,505</b></div><div><span>Most you can lose</span><b>$1,505</b></div><div><span>Each $1 the stock moves</span><b>about $49</b></div><div><span>Breakeven at expiry</span><b>$415.05 (up 3.8%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$379.80</td><td class="dn">($864)</td><td class="dn">($976)</td></tr><tr><th scope="row">down 3%</th><td>$387.80</td><td class="dn">($584)</td><td class="dn">($712)</td></tr><tr><th scope="row">down 1%</th><td>$395.79</td><td class="dn">($235)</td><td class="dn">($372)</td></tr><tr><th scope="row">up 1%</th><td>$403.79</td><td class="up">$186</td><td class="up">$47</td></tr><tr><th scope="row">up 3%</th><td>$411.78</td><td class="up">$676</td><td class="up">$542</td></tr><tr><th scope="row">up 5%</th><td>$419.78</td><td class="up">$1,230</td><td class="up">$1,105</td></tr><tr><th scope="row">up 10%</th><td>$439.77</td><td class="up">$2,840</td><td class="up">$2,753</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $7.53 costs about ($752). Target at $22.58 makes about $753.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AMZN CALL: Best Available, Tactical
- Why: no dated catalyst. Ranked on liquidity and trend only.
- Trend: $269.62 vs 50 day $256.74 and 200 day $249.99, RSI 60.
- Contract: Jan 15 $275 call, mark $5.78, delta 0.42, IV 28.0%
- Liquidity: Spread 0.9%, open interest 75,268, volume today 3,869, volume to OI 0.05
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down ($2.89).

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $275 call, Jan 15, 24 days left, stock $269.62</div><div class="oc-facts"><div><span>Cost to buy</span><b>$578</b></div><div><span>Most you can lose</span><b>$578</b></div><div><span>Each $1 the stock moves</span><b>about $42</b></div><div><span>Breakeven at expiry</span><b>$280.78 (up 4.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$256.14</td><td class="dn">($409)</td><td class="dn">($452)</td></tr><tr><th scope="row">down 3%</th><td>$261.53</td><td class="dn">($291)</td><td class="dn">($348)</td></tr><tr><th scope="row">down 1%</th><td>$266.92</td><td class="dn">($123)</td><td class="dn">($191)</td></tr><tr><th scope="row">up 1%</th><td>$272.32</td><td class="up">$103</td><td class="up">$27</td></tr><tr><th scope="row">up 3%</th><td>$277.71</td><td class="up">$388</td><td class="up">$311</td></tr><tr><th scope="row">up 5%</th><td>$283.10</td><td class="up">$730</td><td class="up">$657</td></tr><tr><th scope="row">up 10%</th><td>$296.58</td><td class="up">$1,790</td><td class="up">$1,741</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $2.89 costs about ($289). Target at $8.67 makes about $289.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## META CALL: Best Available, Tactical
- Why: green premarket while chips sell. No dated catalyst.
- Trend: $722.49 vs 50 day $649.78 and 200 day $628.45, RSI 67.
- Contract: Jan 15 $735 call, mark $20.73, delta 0.45, IV 33.8%
- Liquidity: Spread 0.7%, open interest 2,840, volume today 457, volume to OI 0.16
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down ($10.36).

<aside class="oc" aria-label="META contract detail"><div class="oc-title">META $735 call, Jan 15, 24 days left, stock $722.49</div><div class="oc-facts"><div><span>Cost to buy</span><b>$2,073</b></div><div><span>Most you can lose</span><b>$2,073</b></div><div><span>Each $1 the stock moves</span><b>about $45</b></div><div><span>Breakeven at expiry</span><b>$755.73 (up 4.6%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$686.37</td><td class="dn">($1,284)</td><td class="dn">($1,452)</td></tr><tr><th scope="row">down 3%</th><td>$700.82</td><td class="dn">($885)</td><td class="dn">($1,088)</td></tr><tr><th scope="row">down 1%</th><td>$715.27</td><td class="dn">($365)</td><td class="dn">($595)</td></tr><tr><th scope="row">up 1%</th><td>$729.71</td><td class="up">$285</td><td class="up">$41</td></tr><tr><th scope="row">up 3%</th><td>$744.16</td><td class="up">$1,066</td><td class="up">$820</td></tr><tr><th scope="row">up 5%</th><td>$758.61</td><td class="up">$1,974</td><td class="up">$1,737</td></tr><tr><th scope="row">up 10%</th><td>$794.74</td><td class="up">$4,712</td><td class="up">$4,536</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $10.36 costs about ($1,037). Target at $31.10 makes about $1,037.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## NVDA PUT: Best Available, Tactical
- Why: chip export bill. China and Hong Kong were 9.5% of revenue last quarter. Trend puts lose on average in the backtest, so keep it small.
- Trend: $141.44 vs falling 50 day $172.38, RSI 46.
- Contract: Jan 15 $145 put, mark $8.65, delta 0.55, IV 46.6%
- Liquidity: Spread 2.3%, open interest 41,117, volume today 1,785, volume to OI 0.04
- Plan: Jan 15 expiry, sell within about 3 trading days, or at +50%, stop at 50% down ($4.33). Premarket near $134, so do not buy the flush; enter on a bounce.

<aside class="oc" aria-label="NVDA contract detail"><div class="oc-title">NVDA $145 put, Jan 15, 24 days left, stock $141.44</div><div class="oc-facts"><div><span>Cost to buy</span><b>$865</b></div><div><span>Most you can lose</span><b>$865</b></div><div><span>Each $1 the stock moves</span><b>about $55</b></div><div><span>Breakeven at expiry</span><b>$136.35 (down 3.6%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$134.37</td><td class="up">$434</td><td class="up">$390</td></tr><tr><th scope="row">down 3%</th><td>$137.20</td><td class="up">$241</td><td class="up">$191</td></tr><tr><th scope="row">down 1%</th><td>$140.03</td><td class="up">$67</td><td class="up">$12</td></tr><tr><th scope="row">up 1%</th><td>$142.85</td><td class="dn">($89)</td><td class="dn">($147)</td></tr><tr><th scope="row">up 3%</th><td>$145.68</td><td class="dn">($226)</td><td class="dn">($286)</td></tr><tr><th scope="row">up 5%</th><td>$148.51</td><td class="dn">($345)</td><td class="dn">($404)</td></tr><tr><th scope="row">up 10%</th><td>$155.58</td><td class="dn">($569)</td><td class="dn">($621)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.33 costs about ($432). Target at $12.98 makes about $433.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## MSFT PUT: Best Available, Tactical
- Why: no dated catalyst. Below a steeply falling 50 day at $500.31.
- Contract: Jan 15 $455 put, mark $11.68, delta 0.43, IV 29.5%
- Liquidity: Spread 3.9%, open interest 6,929, volume today 177, volume to OI 0.03
- Plan: Jan 15 expiry, sell within about 3 trading days, or at +50%, stop at 50% down ($5.84).

<aside class="oc" aria-label="MSFT contract detail"><div class="oc-title">MSFT $455 put, Jan 15, 24 days left, stock $458.76</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,168</b></div><div><span>Most you can lose</span><b>$1,168</b></div><div><span>Each $1 the stock moves</span><b>about $43</b></div><div><span>Breakeven at expiry</span><b>$443.32 (down 3.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$435.82</td><td class="up">$1,260</td><td class="up">$1,171</td></tr><tr><th scope="row">down 3%</th><td>$445.00</td><td class="up">$672</td><td class="up">$566</td></tr><tr><th scope="row">down 1%</th><td>$454.17</td><td class="up">$182</td><td class="up">$68</td></tr><tr><th scope="row">up 1%</th><td>$463.35</td><td class="dn">($212)</td><td class="dn">($324)</td></tr><tr><th scope="row">up 3%</th><td>$472.52</td><td class="dn">($514)</td><td class="dn">($617)</td></tr><tr><th scope="row">up 5%</th><td>$481.70</td><td class="dn">($736)</td><td class="dn">($823)</td></tr><tr><th scope="row">up 10%</th><td>$504.64</td><td class="dn">($1,038)</td><td class="dn">($1,081)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.84 costs about ($584). Target at $17.52 makes about $584.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AAPL PUT: Best Available, Tactical
- Why: no dated catalyst. $342.47 under a flat 50 day at $345.60, but green premarket.
- Contract: Jan 15 $340 put, mark $6.15, delta 0.42, IV 21.7%
- Liquidity: Spread 1.6%, open interest 26,025, volume today 1,834, volume to OI 0.07
- Plan: Jan 15 expiry, sell within about 3 trading days, or at +50%, stop at 50% down ($3.08).

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $340 put, Jan 15, 24 days left, stock $342.47</div><div class="oc-facts"><div><span>Cost to buy</span><b>$615</b></div><div><span>Most you can lose</span><b>$615</b></div><div><span>Each $1 the stock moves</span><b>about $42</b></div><div><span>Breakeven at expiry</span><b>$333.85 (down 2.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$325.35</td><td class="up">$1,008</td><td class="up">$970</td></tr><tr><th scope="row">down 3%</th><td>$332.20</td><td class="up">$527</td><td class="up">$475</td></tr><tr><th scope="row">down 1%</th><td>$339.05</td><td class="up">$141</td><td class="up">$81</td></tr><tr><th scope="row">up 1%</th><td>$345.89</td><td class="dn">($146)</td><td class="dn">($205)</td></tr><tr><th scope="row">up 3%</th><td>$352.74</td><td class="dn">($344)</td><td class="dn">($394)</td></tr><tr><th scope="row">up 5%</th><td>$359.59</td><td class="dn">($469)</td><td class="dn">($506)</td></tr><tr><th scope="row">up 10%</th><td>$376.72</td><td class="dn">($593)</td><td class="dn">($602)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.08 costs about ($307). Target at $9.23 makes about $308.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Dropped for spread
- JBL Feb $310C 11.7%, KMX Feb $60C 14.9%, TSM Jan $355P 7.9%, TSM Feb $360P 8.4%, AVGO Feb $390C 3.6%

## Rejected
- **AMD**, **MU** puts: closed above the 50 day, below it only premarket.
- **GOOGL** call: below a falling 50 day.
- **LEN** put: RSI 24, oversold flush.
- **XOM** call: below its 50 day.
- **KBH**: reports tonight, inside the holding window.

Chips lead lower with dealers short gamma below SPY 733. A reclaim of 733 would undercut the put ideas.

</div>
