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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-10</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 10, 2026
Live chain grading at 10:14 AM ET. Read only research, no trades placed.

- SPY is below its 200 day (719.03 vs 735.21). No Core call clears today.
- Fed hiked Wednesday and signaled two more hikes in 2027. CPI is out. Small caps, chips and gold lead the drop.
- All contracts are Jan 15 (36 days), graded on the Tactical tier.

## Best Available

## IWM PUT: Best Available, Tactical
- Why: small caps are the most rate sensitive index, down 1.4% the day after a hike. Trend puts lose on average, keep it small.
- Trend: IWM 268.69, below a falling 50 day (275.56).
- Contract: Jan 15 $270 put, mark $7.70, delta 0.50, IV 22.0%
- Liquidity: Spread 2.5%, open interest 53,885, volume today 1,185, volume to OI 0.02
- Plan: limit $7.40 on a bounce toward $270, sell within about 3 to 5 trading days, or at +50%, stop at 50% down or an IWM close above $272.50.

<aside class="oc" aria-label="IWM contract detail"><div class="oc-title">IWM $270 put, Jan 15, 36 days left, stock $268.69</div><div class="oc-facts"><div><span>Cost to buy</span><b>$770</b></div><div><span>Most you can lose</span><b>$770</b></div><div><span>Each $1 the stock moves</span><b>about $50</b></div><div><span>Breakeven at expiry</span><b>$262.30 (down 2.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$255.26</td><td class="up">$840</td><td class="up">$818</td></tr><tr><th scope="row">down 3%</th><td>$260.63</td><td class="up">$457</td><td class="up">$426</td></tr><tr><th scope="row">down 1%</th><td>$266.00</td><td class="up">$131</td><td class="up">$95</td></tr><tr><th scope="row">up 1%</th><td>$271.38</td><td class="dn">($134)</td><td class="dn">($172)</td></tr><tr><th scope="row">up 3%</th><td>$276.75</td><td class="dn">($338)</td><td class="dn">($375)</td></tr><tr><th scope="row">up 5%</th><td>$282.12</td><td class="dn">($489)</td><td class="dn">($521)</td></tr><tr><th scope="row">up 10%</th><td>$295.56</td><td class="dn">($690)</td><td class="dn">($707)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.85 costs about ($355). Target at $11.55 makes about $415.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## SPY PUT: Best Available, Tactical
- Why: broad risk off after the hike, index under both its 50 day and 200 day.
- Trend: SPY 719.03, 50 day 751.28.
- Contract: Jan 15 $720 put, mark $16.75, delta 0.49, IV 18.9%
- Liquidity: Spread 1.3%, open interest 30,672, volume today 1,484, volume to OI 0.05
- Plan: sell within about 3 to 5 trading days, or at +50%, stop at 50% down or a SPY close above $725.

<aside class="oc" aria-label="SPY contract detail"><div class="oc-title">SPY $720 put, Jan 15, 36 days left, stock $719.03</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,675</b></div><div><span>Most you can lose</span><b>$1,675</b></div><div><span>Each $1 the stock moves</span><b>about $49</b></div><div><span>Breakeven at expiry</span><b>$703.25 (down 2.2%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$683.08</td><td class="up">$2,251</td><td class="up">$2,205</td></tr><tr><th scope="row">down 3%</th><td>$697.46</td><td class="up">$1,208</td><td class="up">$1,140</td></tr><tr><th scope="row">down 1%</th><td>$711.84</td><td class="up">$342</td><td class="up">$259</td></tr><tr><th scope="row">up 1%</th><td>$726.22</td><td class="dn">($337)</td><td class="dn">($424)</td></tr><tr><th scope="row">up 3%</th><td>$740.60</td><td class="dn">($835)</td><td class="dn">($915)</td></tr><tr><th scope="row">up 5%</th><td>$754.98</td><td class="dn">($1,177)</td><td class="dn">($1,243)</td></tr><tr><th scope="row">up 10%</th><td>$790.93</td><td class="dn">($1,571)</td><td class="dn">($1,596)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $8.38 costs about ($837). Target at $25.13 makes about $838.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## QQQ PUT: Best Available, Tactical
- Why: Nasdaq under a falling 50 day as rate fears return.
- Trend: QQQ 650.55, 50 day 692.87.
- Contract: Jan 15 $650 put, mark $21.72, delta 0.48, IV 27.5%
- Liquidity: Spread 1.1%, open interest 60,152, volume today 1,157, volume to OI 0.02
- Plan: sell within about 3 to 5 trading days, or at +50%, stop at 50% down or a QQQ close above $660.

<aside class="oc" aria-label="QQQ contract detail"><div class="oc-title">QQQ $650 put, Jan 15, 36 days left, stock $650.55</div><div class="oc-facts"><div><span>Cost to buy</span><b>$2,172</b></div><div><span>Most you can lose</span><b>$2,172</b></div><div><span>Each $1 the stock moves</span><b>about $48</b></div><div><span>Breakeven at expiry</span><b>$628.28 (down 3.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$618.02</td><td class="up">$1,839</td><td class="up">$1,746</td></tr><tr><th scope="row">down 3%</th><td>$631.03</td><td class="up">$1,004</td><td class="up">$895</td></tr><tr><th scope="row">down 1%</th><td>$644.04</td><td class="up">$286</td><td class="up">$167</td></tr><tr><th scope="row">up 1%</th><td>$657.06</td><td class="dn">($315)</td><td class="dn">($435)</td></tr><tr><th scope="row">up 3%</th><td>$670.07</td><td class="dn">($802)</td><td class="dn">($918)</td></tr><tr><th scope="row">up 5%</th><td>$683.08</td><td class="dn">($1,186)</td><td class="dn">($1,292)</td></tr><tr><th scope="row">up 10%</th><td>$715.61</td><td class="dn">($1,782)</td><td class="dn">($1,850)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $10.86 costs about ($1,086). Target at $32.58 makes about $1,086.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AMZN CALL: Best Available, Tactical
- Why: no dated catalyst. Cleanest liquid uptrend left, but red with the tape today.
- Trend: AMZN 256.97, just above a rising 50 day (256.39), RSI 50.
- Contract: Jan 15 $255 call, mark $12.75, delta 0.56, IV 35.8%
- Liquidity: Spread 3.1%, open interest 14,875, volume today 158, volume to OI 0.01
- Plan: enter only while AMZN holds above $256.39, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $255 call, Jan 15, 36 days left, stock $256.97</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,275</b></div><div><span>Most you can lose</span><b>$1,275</b></div><div><span>Each $1 the stock moves</span><b>about $56</b></div><div><span>Breakeven at expiry</span><b>$267.75 (up 4.2%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$244.12</td><td class="dn">($622)</td><td class="dn">($685)</td></tr><tr><th scope="row">down 3%</th><td>$249.26</td><td class="dn">($409)</td><td class="dn">($476)</td></tr><tr><th scope="row">down 1%</th><td>$254.40</td><td class="dn">($157)</td><td class="dn">($227)</td></tr><tr><th scope="row">up 1%</th><td>$259.54</td><td class="up">$132</td><td class="up">$62</td></tr><tr><th scope="row">up 3%</th><td>$264.68</td><td class="up">$458</td><td class="up">$390</td></tr><tr><th scope="row">up 5%</th><td>$269.82</td><td class="up">$818</td><td class="up">$753</td></tr><tr><th scope="row">up 10%</th><td>$282.67</td><td class="up">$1,838</td><td class="up">$1,788</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.38 costs about ($637). Target at $19.13 makes about $638.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AAPL CALL: Best Available, Tactical
- Why: no dated catalyst. Holding above a rising 50 day.
- Trend: AAPL 350.15, 50 day 345.64, RSI 53.
- Contract: Jan 15 $350 call, mark $11.00, delta 0.54, IV 23.3%
- Liquidity: Spread 3.6%, open interest 59,925, volume today 116, volume to OI 0.002
- Plan: breakeven $361.00 sits at the 52 week high, so it needs a new high. Sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $350 call, Jan 15, 36 days left, stock $350.15</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,100</b></div><div><span>Most you can lose</span><b>$1,100</b></div><div><span>Each $1 the stock moves</span><b>about $54</b></div><div><span>Breakeven at expiry</span><b>$361.00 (up 3.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$332.64</td><td class="dn">($718)</td><td class="dn">($768)</td></tr><tr><th scope="row">down 3%</th><td>$339.65</td><td class="dn">($494)</td><td class="dn">($554)</td></tr><tr><th scope="row">down 1%</th><td>$346.65</td><td class="dn">($195)</td><td class="dn">($261)</td></tr><tr><th scope="row">up 1%</th><td>$353.65</td><td class="up">$182</td><td class="up">$115</td></tr><tr><th scope="row">up 3%</th><td>$360.65</td><td class="up">$632</td><td class="up">$568</td></tr><tr><th scope="row">up 5%</th><td>$367.66</td><td class="up">$1,149</td><td class="up">$1,091</td></tr><tr><th scope="row">up 10%</th><td>$385.17</td><td class="up">$2,653</td><td class="up">$2,616</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.50 costs about ($550). Target at $16.50 makes about $550.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- Third call blocked: PLTR Jan $190C breakeven 6.6% away, past the 5% limit.

## Dropped for spread
- GOOGL $280P 4.1%, MSFT $460P 5.4%, SMH $430P 8.2%, XLK $160P 10.4%, ABBV $290C 7.6%, XLV $182C 16.8%

## Rejected
- AMD put: IV 69%.
- GLD put: volume 20, and down 2.3% today is a flush.
- TSLA put: open interest 821, stock up 2.5%.
- NVDA put: RSI 34, oversold.
- META, AVGO calls: falling 50 day.
- MU call: earnings Dec 17, inside the holding window.


</div>
