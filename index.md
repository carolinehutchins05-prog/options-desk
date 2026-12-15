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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-15</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 15, 2026
Provisional plan on last night's closing chains. The 10:00 AM run confirms on live quotes.

## Today's Catalysts
- SPY closed at 697.43, below its 200 day at 733.32. No Core call clears today, tactical tier only.
- **ORCL** beat FQ2, EPS 2.04 vs 1.82 expected, cloud infrastructure up 146%. Up about 6% premarket.
- **NVDA** printed a 52 week low of 123.54 on Monday on the board probe overhang.
- **MU** reports Thursday Dec 17. PPI today, triple witching Friday.

## NVDA PUT: Tactical
- Why: board probe and late 10Q with material weaknesses, 52 week low on Dec 14.
- Trend: 123.62 vs a falling 50 day at 182.63, RSI 31, oversold.
- Contract: Jan 8 $130 put, mark $11.10, delta 0.59, IV 58.5%
- Liquidity: Spread 3.6%, open interest 4,382, volume today 724, volume to OI 0.17
- Plan: sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Wait for a bounce, never buy into a flush.

<aside class="oc" aria-label="NVDA contract detail"><div class="oc-title">NVDA $130 put, Jan 8, 24 days left, stock $123.62</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,110</b></div><div><span>Most you can lose</span><b>$1,110</b></div><div><span>Each $1 the stock moves</span><b>about $59</b></div><div><span>Breakeven at expiry</span><b>$118.90 (down 3.8%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$117.44</td><td class="up">$394</td><td class="up">$346</td></tr><tr><th scope="row">down 3%</th><td>$119.91</td><td class="up">$221</td><td class="up">$167</td></tr><tr><th scope="row">down 1%</th><td>$122.38</td><td class="up">$61</td><td class="up">$2</td></tr><tr><th scope="row">up 1%</th><td>$124.86</td><td class="dn">($87)</td><td class="dn">($150)</td></tr><tr><th scope="row">up 3%</th><td>$127.33</td><td class="dn">($221)</td><td class="dn">($287)</td></tr><tr><th scope="row">up 5%</th><td>$129.80</td><td class="dn">($343)</td><td class="dn">($411)</td></tr><tr><th scope="row">up 10%</th><td>$135.98</td><td class="dn">($594)</td><td class="dn">($660)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.55 costs about ($555). Target at $16.65 makes about $555.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Best Available

## IBM CALL: Best Available, Tactical
- Trend: 270.75 vs a rising 50 day at 246.40, RSI 60. No dated catalyst.
- Contract: Jan 15 $270 call, mark $12.80, delta 0.54, IV 37.5%
- Liquidity: Spread 3.9%, open interest 3,539, volume today 482, volume to OI 0.14
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="IBM contract detail"><div class="oc-title">IBM $270 call, Jan 15, 31 days left, stock $270.75</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,280</b></div><div><span>Most you can lose</span><b>$1,280</b></div><div><span>Each $1 the stock moves</span><b>about $54</b></div><div><span>Breakeven at expiry</span><b>$282.80 (up 4.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$257.21</td><td class="dn">($632)</td><td class="dn">($708)</td></tr><tr><th scope="row">down 3%</th><td>$262.63</td><td class="dn">($418)</td><td class="dn">($500)</td></tr><tr><th scope="row">down 1%</th><td>$268.04</td><td class="dn">($163)</td><td class="dn">($249)</td></tr><tr><th scope="row">up 1%</th><td>$273.46</td><td class="up">$131</td><td class="up">$44</td></tr><tr><th scope="row">up 3%</th><td>$278.87</td><td class="up">$464</td><td class="up">$379</td></tr><tr><th scope="row">up 5%</th><td>$284.29</td><td class="up">$832</td><td class="up">$752</td></tr><tr><th scope="row">up 10%</th><td>$297.83</td><td class="up">$1,886</td><td class="up">$1,822</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.40 costs about ($640). Target at $19.20 makes about $640.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## META CALL: Best Available, Tactical
- Trend: 659.14 vs a flattening 50 day at 653.12, RSI 55.
- Contract: Jan 15 $650 call, mark $40.00, delta 0.58, IV 44.1%
- Liquidity: Spread 3.8%, open interest 8,452, volume today 3,393, volume to OI 0.40
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="META contract detail"><div class="oc-title">META $650 call, Jan 15, 31 days left, stock $659.14</div><div class="oc-facts"><div><span>Cost to buy</span><b>$4,000</b></div><div><span>Most you can lose</span><b>$4,000</b></div><div><span>Each $1 the stock moves</span><b>about $58</b></div><div><span>Breakeven at expiry</span><b>$690.00 (up 4.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$626.18</td><td class="dn">($1,707)</td><td class="dn">($1,934)</td></tr><tr><th scope="row">down 3%</th><td>$639.37</td><td class="dn">($1,111)</td><td class="dn">($1,349)</td></tr><tr><th scope="row">down 1%</th><td>$652.55</td><td class="dn">($430)</td><td class="dn">($673)</td></tr><tr><th scope="row">up 1%</th><td>$665.73</td><td class="up">$333</td><td class="up">$90</td></tr><tr><th scope="row">up 3%</th><td>$678.91</td><td class="up">$1,173</td><td class="up">$937</td></tr><tr><th scope="row">up 5%</th><td>$692.10</td><td class="up">$2,086</td><td class="up">$1,862</td></tr><tr><th scope="row">up 10%</th><td>$725.05</td><td class="up">$4,642</td><td class="up">$4,458</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $20.00 costs about ($2,000). Target at $60.00 makes about $2,000.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AAPL PUT: Best Available, Tactical
- Trend: 332.67 vs its 50 day at 345.95, RSI 36.
- Contract: Jan 15 $330 put, mark $8.45, delta 0.43, IV 26.3%
- Liquidity: Spread 2.4%, open interest 15,337, volume today 3,199, volume to OI 0.21
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $330 put, Jan 15, 31 days left, stock $332.67</div><div class="oc-facts"><div><span>Cost to buy</span><b>$845</b></div><div><span>Most you can lose</span><b>$845</b></div><div><span>Each $1 the stock moves</span><b>about $43</b></div><div><span>Breakeven at expiry</span><b>$321.55 (down 3.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$316.04</td><td class="up">$912</td><td class="up">$864</td></tr><tr><th scope="row">down 3%</th><td>$322.69</td><td class="up">$489</td><td class="up">$432</td></tr><tr><th scope="row">down 1%</th><td>$329.34</td><td class="up">$136</td><td class="up">$74</td></tr><tr><th scope="row">up 1%</th><td>$336.00</td><td class="dn">($148)</td><td class="dn">($209)</td></tr><tr><th scope="row">up 3%</th><td>$342.65</td><td class="dn">($366)</td><td class="dn">($423)</td></tr><tr><th scope="row">up 5%</th><td>$349.30</td><td class="dn">($528)</td><td class="dn">($576)</td></tr><tr><th scope="row">up 10%</th><td>$365.94</td><td class="dn">($747)</td><td class="dn">($772)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.22 costs about ($423). Target at $12.67 makes about $422.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## BA PUT: Best Available, Tactical
- Trend: 151.17 below its 50 day, RSI 29, oversold, bounce risk.
- Contract: Jan 15 $150 put, mark $5.28, delta 0.44, IV 34.3%
- Liquidity: Spread 2.8%, open interest 12,369, volume today 705, volume to OI 0.06
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="BA contract detail"><div class="oc-title">BA $150 put, Jan 15, 31 days left, stock $151.17</div><div class="oc-facts"><div><span>Cost to buy</span><b>$528</b></div><div><span>Most you can lose</span><b>$528</b></div><div><span>Each $1 the stock moves</span><b>about $44</b></div><div><span>Breakeven at expiry</span><b>$144.72 (down 4.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$143.61</td><td class="up">$397</td><td class="up">$365</td></tr><tr><th scope="row">down 3%</th><td>$146.63</td><td class="up">$216</td><td class="up">$180</td></tr><tr><th scope="row">down 1%</th><td>$149.66</td><td class="up">$60</td><td class="up">$22</td></tr><tr><th scope="row">up 1%</th><td>$152.68</td><td class="dn">($72)</td><td class="dn">($110)</td></tr><tr><th scope="row">up 3%</th><td>$155.71</td><td class="dn">($181)</td><td class="dn">($217)</td></tr><tr><th scope="row">up 5%</th><td>$158.73</td><td class="dn">($269)</td><td class="dn">($302)</td></tr><tr><th scope="row">up 10%</th><td>$166.29</td><td class="dn">($413)</td><td class="dn">($435)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $2.64 costs about ($264). Target at $7.91 makes about $263.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- Only two calls passed the tactical tier. The closest third, CBOE, failed on spread.
- Trend puts lose on average in the backtest. Keep puts small.

## Rejected
- **ORCL** call: price under a falling 50 day.
- **AMD** call: price under a falling 50 day.
- **AVGO**, **ANET** calls: 50 day is falling, not rising.
- **MU**: earnings Dec 17, inside the holding window.
- **AMZN** put: back above its 50 day premarket.
- **ABT** put: volume 62.

## Dropped for spread
- CBOE $370C 15.0%

Bounce on Oracle inside a downtrend. A close above 711 kills the put side.

</div>
