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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-09</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 9, 2026
Live chain grading at 10:14 ET. Read only research, no trades placed.

## Market
- SPY $727.29 vs 200 day $735.02. Below it, so no Core call clears today.
- Tape bounced at the open: SPY up 0.4%, QQQ up 0.8%, SMH up 2.3%.
- Fed decision 2 PM today and CPI Thursday 8:30 AM. Earliest entry is Thursday after CPI.

## Best Available

## AMZN CALL: Best Available, Tactical
- Why: cleanest liquid uptrend left. No dated catalyst, so keep it small.
- Trend: $259.74 above a rising 50 day of $256.18, RSI 52.
- Contract: Jan 15 $260 call, mark $11.88, delta 0.53, IV 35.2%
- Liquidity: Spread 2.9%, open interest 23,603, volume today 626, volume to OI 0.03
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $260 call, Jan 15, 37 days left, stock $259.74</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,188</b></div><div><span>Most you can lose</span><b>$1,188</b></div><div><span>Each $1 the stock moves</span><b>about $53</b></div><div><span>Breakeven at expiry</span><b>$271.88 (up 4.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$246.75</td><td class="dn">($589)</td><td class="dn">($650)</td></tr><tr><th scope="row">down 3%</th><td>$251.95</td><td class="dn">($389)</td><td class="dn">($455)</td></tr><tr><th scope="row">down 1%</th><td>$257.14</td><td class="dn">($151)</td><td class="dn">($220)</td></tr><tr><th scope="row">up 1%</th><td>$262.34</td><td class="up">$126</td><td class="up">$55</td></tr><tr><th scope="row">up 3%</th><td>$267.53</td><td class="up">$439</td><td class="up">$370</td></tr><tr><th scope="row">up 5%</th><td>$272.73</td><td class="up">$787</td><td class="up">$721</td></tr><tr><th scope="row">up 10%</th><td>$285.71</td><td class="up">$1,786</td><td class="up">$1,733</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.94 costs about ($594). Target at $17.82 makes about $594.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AAPL CALL: Best Available, Tactical
- Why: holding above its 50 day while tech sold off. No dated catalyst.
- Trend: $352.54 above a rising 50 day of $345.18, RSI 55.
- Contract: Jan 15 $355 call, mark $9.80, delta 0.50, IV 22.9%
- Liquidity: Spread 3.1%, open interest 37,462, volume today 150, volume to OI 0.004
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $355 call, Jan 15, 37 days left, stock $352.54</div><div class="oc-facts"><div><span>Cost to buy</span><b>$980</b></div><div><span>Most you can lose</span><b>$980</b></div><div><span>Each $1 the stock moves</span><b>about $50</b></div><div><span>Breakeven at expiry</span><b>$364.80 (up 3.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$334.91</td><td class="dn">($656)</td><td class="dn">($701)</td></tr><tr><th scope="row">down 3%</th><td>$341.96</td><td class="dn">($455)</td><td class="dn">($511)</td></tr><tr><th scope="row">down 1%</th><td>$349.01</td><td class="dn">($182)</td><td class="dn">($245)</td></tr><tr><th scope="row">up 1%</th><td>$356.07</td><td class="up">$169</td><td class="up">$103</td></tr><tr><th scope="row">up 3%</th><td>$363.12</td><td class="up">$596</td><td class="up">$532</td></tr><tr><th scope="row">up 5%</th><td>$370.17</td><td class="up">$1,093</td><td class="up">$1,033</td></tr><tr><th scope="row">up 10%</th><td>$387.79</td><td class="up">$2,566</td><td class="up">$2,527</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.90 costs about ($490). Target at $14.70 makes about $490.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## SPY PUT: Best Available, Tactical
- Why: index below both its 50 day and 200 day into Fed and CPI. Trend puts lost on average in the backtest.
- Trend: $727.29 below a falling 50 day of $752.06, RSI 44.
- Contract: Jan 15 $725 put, mark $14.58, delta 0.44, IV 18.4%
- Liquidity: Spread 0.9%, open interest 17,489, volume today 208, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down or a close above $735.

<aside class="oc" aria-label="SPY contract detail"><div class="oc-title">SPY $725 put, Jan 15, 37 days left, stock $727.29</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,458</b></div><div><span>Most you can lose</span><b>$1,458</b></div><div><span>Each $1 the stock moves</span><b>about $44</b></div><div><span>Breakeven at expiry</span><b>$710.42 (down 2.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$690.93</td><td class="up">$2,195</td><td class="up">$2,151</td></tr><tr><th scope="row">down 3%</th><td>$705.47</td><td class="up">$1,165</td><td class="up">$1,100</td></tr><tr><th scope="row">down 1%</th><td>$720.02</td><td class="up">$325</td><td class="up">$247</td></tr><tr><th scope="row">up 1%</th><td>$734.56</td><td class="dn">($315)</td><td class="dn">($395)</td></tr><tr><th scope="row">up 3%</th><td>$749.11</td><td class="dn">($770)</td><td class="dn">($841)</td></tr><tr><th scope="row">up 5%</th><td>$763.65</td><td class="dn">($1,069)</td><td class="dn">($1,125)</td></tr><tr><th scope="row">up 10%</th><td>$800.02</td><td class="dn">($1,388)</td><td class="dn">($1,407)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $7.29 costs about ($729). Target at $21.87 makes about $729.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## QQQ PUT: Best Available, Tactical
- Why: Nasdaq below a falling 50 day with megacap software weak. Bid size was 1, check it first.
- Trend: $654.98 below a falling 50 day of $694.55, RSI 45.
- Contract: Jan 15 $655 put, mark $20.84, delta 0.47, IV 26.5%
- Liquidity: Spread 0.3%, open interest 14,184, volume today 161, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down or a close above $665.

<aside class="oc" aria-label="QQQ contract detail"><div class="oc-title">QQQ $655 put, Jan 15, 37 days left, stock $654.98</div><div class="oc-facts"><div><span>Cost to buy</span><b>$2,084</b></div><div><span>Most you can lose</span><b>$2,084</b></div><div><span>Each $1 the stock moves</span><b>about $47</b></div><div><span>Breakeven at expiry</span><b>$634.16 (down 3.2%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$622.23</td><td class="up">$1,886</td><td class="up">$1,804</td></tr><tr><th scope="row">down 3%</th><td>$635.33</td><td class="up">$1,028</td><td class="up">$930</td></tr><tr><th scope="row">down 1%</th><td>$648.43</td><td class="up">$293</td><td class="up">$185</td></tr><tr><th scope="row">up 1%</th><td>$661.53</td><td class="dn">($315)</td><td class="dn">($426)</td></tr><tr><th scope="row">up 3%</th><td>$674.63</td><td class="dn">($804)</td><td class="dn">($910)</td></tr><tr><th scope="row">up 5%</th><td>$687.73</td><td class="dn">($1,183)</td><td class="dn">($1,279)</td></tr><tr><th scope="row">up 10%</th><td>$720.48</td><td class="dn">($1,752)</td><td class="dn">($1,811)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $10.42 costs about ($1,042). Target at $31.26 makes about $1,042.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- No third call: XLV Jan $185C spread 13.6%, XLC Jan $112C open interest 66.
- No third put: TSLA Jan $360P breakeven 5.7% away, volume 46.

## Dropped for spread
- MSFT $465P 4.8%, ADM $65P 11%, SMH $430P 6.5%, XLV $185C 13.6%

## Rejected
- **GOOGL PUT**: volume today 37.
- **ADBE PUT**: earnings tonight, inside the holding window.
- **SNDK PUT**: IV 181%.
- **AMD PUT**: IV 71%.
- **XLK PUT**: volume today 4.
- **LUMN**, **BBW** calls: below a falling 50 day despite CEO buys.
- **WHD CALL**: falling 50 day, up 4.4% today is a chase.


</div>
