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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-17</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 17, 2026
Provisional plan on last night's closing chains. The 10:00 AM run confirms on live quotes.

## Today's Catalysts
- **SPY** closed $696.15, under its 200 day at $733.47. No core call can clear today.
- Chips gap up on China's claim of more chip exports. The White House has not confirmed it.
- **MU** and **NKE** report tonight. Lutnick testifies on export controls today.
- **KMX** beat, $0.76 vs $0.40 estimated, up about 8.6% premarket.

## Best Available

## TGT CALL: Best Available, Tactical
- Why: no dated catalyst, trend only, so tactical.
- Trend: $162.37 above a rising 50 day of $161.49, RSI 44.6.
- Contract: Jan 15 $160 call, mark $7.50, delta 0.59, IV 32.4%
- Liquidity: Spread 2.7%, open interest 3,647, volume 111, volume to OI 0.03
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Earnings Mar 2.

<aside class="oc" aria-label="TGT contract detail"><div class="oc-title">TGT $160 call, Jan 15, 29 days left, stock $162.37</div><div class="oc-facts"><div><span>Cost to buy</span><b>$750</b></div><div><span>Most you can lose</span><b>$750</b></div><div><span>Each $1 the stock moves</span><b>about $59</b></div><div><span>Breakeven at expiry</span><b>$167.50 (up 3.2%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$154.25</td><td class="dn">($405)</td><td class="dn">($446)</td></tr><tr><th scope="row">down 3%</th><td>$157.50</td><td class="dn">($269)</td><td class="dn">($314)</td></tr><tr><th scope="row">down 1%</th><td>$160.75</td><td class="dn">($104)</td><td class="dn">($151)</td></tr><tr><th scope="row">up 1%</th><td>$163.99</td><td class="up">$89</td><td class="up">$43</td></tr><tr><th scope="row">up 3%</th><td>$167.24</td><td class="up">$308</td><td class="up">$266</td></tr><tr><th scope="row">up 5%</th><td>$170.49</td><td class="up">$552</td><td class="up">$513</td></tr><tr><th scope="row">up 10%</th><td>$178.61</td><td class="up">$1,239</td><td class="up">$1,213</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.75 costs about ($375). Target at $11.25 makes about $375.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## CVX PUT: Best Available, Tactical
- Why: oil weakness, stock far under its 50 day. Trend puts lost on average in the backtest, keep it small.
- Trend: $192.81 under a falling 50 day of $215.45, RSI 27, bounce risk.
- Contract: Jan 15 $195 put, mark $6.50, delta 0.53, IV 25.7%
- Liquidity: Spread 1.5%, open interest 3,159, volume 164, volume to OI 0.05
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Earnings Jan 29.

<aside class="oc" aria-label="CVX contract detail"><div class="oc-title">CVX $195 put, Jan 15, 29 days left, stock $192.81</div><div class="oc-facts"><div><span>Cost to buy</span><b>$650</b></div><div><span>Most you can lose</span><b>$650</b></div><div><span>Each $1 the stock moves</span><b>about $53</b></div><div><span>Breakeven at expiry</span><b>$188.50 (down 2.2%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$183.17</td><td class="up">$631</td><td class="up">$610</td></tr><tr><th scope="row">down 3%</th><td>$187.03</td><td class="up">$346</td><td class="up">$317</td></tr><tr><th scope="row">down 1%</th><td>$190.88</td><td class="up">$99</td><td class="up">$65</td></tr><tr><th scope="row">up 1%</th><td>$194.74</td><td class="dn">($106)</td><td class="dn">($143)</td></tr><tr><th scope="row">up 3%</th><td>$198.59</td><td class="dn">($269)</td><td class="dn">($305)</td></tr><tr><th scope="row">up 5%</th><td>$202.45</td><td class="dn">($393)</td><td class="dn">($426)</td></tr><tr><th scope="row">up 10%</th><td>$212.09</td><td class="dn">($569)</td><td class="dn">($587)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.25 costs about ($325). Target at $9.75 makes about $325.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AAPL PUT: Best Available, Tactical
- Why: rate hike talk from the Fed, no company print.
- Trend: $326.57 under a flat 50 day of $345.70, RSI 32.
- Contract: Jan 15 $325 put, mark $8.28, delta 0.44, IV 25.7%
- Liquidity: Spread 3.0%, open interest 14,900, volume 1,966, volume to OI 0.13
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $325 put, Jan 15, 29 days left, stock $326.57</div><div class="oc-facts"><div><span>Cost to buy</span><b>$828</b></div><div><span>Most you can lose</span><b>$828</b></div><div><span>Each $1 the stock moves</span><b>about $44</b></div><div><span>Breakeven at expiry</span><b>$316.72 (down 3.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$310.24</td><td class="up">$933</td><td class="up">$888</td></tr><tr><th scope="row">down 3%</th><td>$316.77</td><td class="up">$500</td><td class="up">$444</td></tr><tr><th scope="row">down 1%</th><td>$323.30</td><td class="up">$139</td><td class="up">$77</td></tr><tr><th scope="row">up 1%</th><td>$329.84</td><td class="dn">($150)</td><td class="dn">($212)</td></tr><tr><th scope="row">up 3%</th><td>$336.37</td><td class="dn">($371)</td><td class="dn">($428)</td></tr><tr><th scope="row">up 5%</th><td>$342.90</td><td class="dn">($532)</td><td class="dn">($580)</td></tr><tr><th scope="row">up 10%</th><td>$359.23</td><td class="dn">($744)</td><td class="dn">($767)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.14 costs about ($414). Target at $12.42 makes about $414.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AMZN PUT: Best Available, Tactical
- Why: same rate hike talk. Premarket already back near the 50 day.
- Trend: $250.29 under a flat 50 day of $256.40, RSI 45.
- Contract: Jan 15 $250 put, mark $9.72, delta 0.46, IV 36.0%
- Liquidity: Spread 3.6%, open interest 18,636, volume 1,060, volume to OI 0.06
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $250 put, Jan 15, 29 days left, stock $250.29</div><div class="oc-facts"><div><span>Cost to buy</span><b>$972</b></div><div><span>Most you can lose</span><b>$972</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$240.28 (down 4.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$237.78</td><td class="up">$688</td><td class="up">$631</td></tr><tr><th scope="row">down 3%</th><td>$242.78</td><td class="up">$376</td><td class="up">$312</td></tr><tr><th scope="row">down 1%</th><td>$247.79</td><td class="up">$104</td><td class="up">$36</td></tr><tr><th scope="row">up 1%</th><td>$252.79</td><td class="dn">($127)</td><td class="dn">($197)</td></tr><tr><th scope="row">up 3%</th><td>$257.80</td><td class="dn">($321)</td><td class="dn">($388)</td></tr><tr><th scope="row">up 5%</th><td>$262.80</td><td class="dn">($479)</td><td class="dn">($542)</td></tr><tr><th scope="row">up 10%</th><td>$275.32</td><td class="dn">($745)</td><td class="dn">($789)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.86 costs about ($486). Target at $14.58 makes about $486.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Rejected
- **NVDA** call: under a falling 50 day, RSI 33.
- **AMD** call: under a falling 50 day.
- **KMX** call: under a falling 50 day, gapping on its print.
- **MU**, **NKE**: report tonight, inside the holding window.
- **CMG** call: volume 98, under the tactical bar.
- **ADBE**, **NOW** puts: volume under 100.
- **AVGO** call: 50 day flat to falling, spread 6.7% yesterday.

Chips gap up on an unconfirmed headline with SPY under its 200 day. Bid and ask size were not checked, the 10 AM run verifies.

</div>
