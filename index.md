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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-07</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 7, 2026
Live chain grading at 10:43 AM ET. Read only research, no trades placed.

## Market Gate
- The S&P 500 is below its 200 day average, so no Core call clears today.
- No 45 to 60 day monthly expiry exists this week, so every contract below is Tactical.
- Trend puts lose on average in the backtest. Keep them small and short.

## Best Available

## IWM PUT: Best Available, Tactical
- Why: small caps lost the 50 day as Friday's chip rout spread to broad risk.
- Trend: 273.31, below the 50 day of 276.09, down 0.9% today.
- Contract: Jan 15 $275 put, mark $8.00, delta 0.50, IV 21.6%
- Liquidity: Spread 2.5%, open interest 35,876, volume today 928, volume to OI 0.03
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Exit if IWM closes above 276.10.

<aside class="oc" aria-label="IWM contract detail"><div class="oc-title">IWM $275 put, Jan 15, 39 days left, stock $273.31</div><div class="oc-facts"><div><span>Cost to buy</span><b>$800</b></div><div><span>Most you can lose</span><b>$800</b></div><div><span>Each $1 the stock moves</span><b>about $50</b></div><div><span>Breakeven at expiry</span><b>$267.00 (down 2.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$259.64</td><td class="up">$861</td><td class="up">$841</td></tr><tr><th scope="row">down 3%</th><td>$265.11</td><td class="up">$469</td><td class="up">$441</td></tr><tr><th scope="row">down 1%</th><td>$270.58</td><td class="up">$135</td><td class="up">$102</td></tr><tr><th scope="row">up 1%</th><td>$276.04</td><td class="dn">($137)</td><td class="dn">($172)</td></tr><tr><th scope="row">up 3%</th><td>$281.51</td><td class="dn">($348)</td><td class="dn">($382)</td></tr><tr><th scope="row">up 5%</th><td>$286.98</td><td class="dn">($504)</td><td class="dn">($535)</td></tr><tr><th scope="row">up 10%</th><td>$300.64</td><td class="dn">($715)</td><td class="dn">($731)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.00 costs about ($400). Target at $12.00 makes about $400.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## BAC PUT: Best Available, Tactical
- Why: banks are breaking down inside a flat financials ETF.
- Trend: 46.75, below the 50 day of 51.00, RSI 32, near its 52 week low of 46.12.
- Contract: Jan 15 $47 put, mark $1.87, delta 0.49, IV 30.1%
- Liquidity: Spread 2.1%, open interest 36,806, volume today 239, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Reports mid January, sell before it.

<aside class="oc" aria-label="BAC contract detail"><div class="oc-title">BAC $47 put, Jan 15, 39 days left, stock $46.75</div><div class="oc-facts"><div><span>Cost to buy</span><b>$187</b></div><div><span>Most you can lose</span><b>$187</b></div><div><span>Each $1 the stock moves</span><b>about $49</b></div><div><span>Breakeven at expiry</span><b>$45.13 (down 3.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$44.41</td><td class="up">$135</td><td class="up">$128</td></tr><tr><th scope="row">down 3%</th><td>$45.35</td><td class="up">$75</td><td class="up">$67</td></tr><tr><th scope="row">down 1%</th><td>$46.28</td><td class="up">$22</td><td class="up">$13</td></tr><tr><th scope="row">up 1%</th><td>$47.22</td><td class="dn">($24)</td><td class="dn">($33)</td></tr><tr><th scope="row">up 3%</th><td>$48.15</td><td class="dn">($62)</td><td class="dn">($71)</td></tr><tr><th scope="row">up 5%</th><td>$49.09</td><td class="dn">($93)</td><td class="dn">($101)</td></tr><tr><th scope="row">up 10%</th><td>$51.43</td><td class="dn">($144)</td><td class="dn">($150)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $0.94 costs about ($93). Target at $2.81 makes about $94.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## QQQ PUT: Best Available, Tactical
- Why: the Nasdaq 100 leads the selloff, down 1.3% today.
- Trend: 645.95, well below the 50 day of 698.30.
- Contract: Jan 15 $645 put, mark $22.11, delta 0.46, IV 28.4%
- Liquidity: Spread 0.7%, open interest 11,210, volume today 750, volume to OI 0.07
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Exit if QQQ closes above 654.41.

<aside class="oc" aria-label="QQQ contract detail"><div class="oc-title">QQQ $645 put, Jan 15, 39 days left, stock $645.95</div><div class="oc-facts"><div><span>Cost to buy</span><b>$2,211</b></div><div><span>Most you can lose</span><b>$2,211</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$622.89 (down 3.6%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$613.65</td><td class="up">$1,802</td><td class="up">$1,713</td></tr><tr><th scope="row">down 3%</th><td>$626.57</td><td class="up">$986</td><td class="up">$883</td></tr><tr><th scope="row">down 1%</th><td>$639.49</td><td class="up">$282</td><td class="up">$170</td></tr><tr><th scope="row">up 1%</th><td>$652.41</td><td class="dn">($309)</td><td class="dn">($423)</td></tr><tr><th scope="row">up 3%</th><td>$665.33</td><td class="dn">($792)</td><td class="dn">($901)</td></tr><tr><th scope="row">up 5%</th><td>$678.25</td><td class="dn">($1,175)</td><td class="dn">($1,276)</td></tr><tr><th scope="row">up 10%</th><td>$710.55</td><td class="dn">($1,784)</td><td class="dn">($1,851)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $11.05 costs about ($1,106). Target at $33.16 makes about $1,105.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AMZN CALL: Best Available, Tactical
- Why: relative strength, green on a red tape and holding a rising 50 day.
- Trend: 256.36, above the 50 day of 255.80, RSI 48.
- Contract: Jan 15 $255 call, mark $13.25, delta 0.56, IV 35.8%
- Liquidity: Spread 2.3%, open interest 14,897, volume today 1,351, volume to OI 0.09
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Exit if AMZN closes below 254.50.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $255 call, Jan 15, 39 days left, stock $256.36</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,325</b></div><div><span>Most you can lose</span><b>$1,325</b></div><div><span>Each $1 the stock moves</span><b>about $56</b></div><div><span>Breakeven at expiry</span><b>$268.25 (up 4.6%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$243.54</td><td class="dn">($618)</td><td class="dn">($680)</td></tr><tr><th scope="row">down 3%</th><td>$248.67</td><td class="dn">($404)</td><td class="dn">($471)</td></tr><tr><th scope="row">down 1%</th><td>$253.80</td><td class="dn">($155)</td><td class="dn">($224)</td></tr><tr><th scope="row">up 1%</th><td>$258.92</td><td class="up">$130</td><td class="up">$61</td></tr><tr><th scope="row">up 3%</th><td>$264.05</td><td class="up">$449</td><td class="up">$381</td></tr><tr><th scope="row">up 5%</th><td>$269.18</td><td class="up">$799</td><td class="up">$734</td></tr><tr><th scope="row">up 10%</th><td>$282.00</td><td class="up">$1,792</td><td class="up">$1,740</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.63 costs about ($662). Target at $19.88 makes about $663.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- Only one call passed. The closest blocked call was XLF $56, spread 4.5% and volume 44.

## Dropped for spread
- SMH $425P 6.8%, XLK $160P 5.6%, C $115P 6.9%, DAL $82.50P 7.5%, XLV $185C 11.8%, ABBV $290C 6.3%, JNJ $270C 10.6%, LLY $1420C 4.9%, COP $140C 4.8%, XLF $56C 4.5%

## Rejected
- **JPM** put: open interest 270.
- **ORCL** put: reports Dec 14, inside the holding window.


</div>
