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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-18</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 18, 2026
> Provisional plan. Run fired at midday, so live names use midday quotes and Best Available uses Thursday closing marks. The 10:00 AM run gives the final verdict.

## Market Gate
- **SPY** $727.40 vs 200 day $733.66, below it. No Core call today, Tactical tier only.
- Quad witching today. SPY pinned near 725 to 730 into the close.

## Rejected
- **CCL** CALL: beat today, up 7.1%. Jan $31 call spread 5.2%, dead.
- **NKE** PUT: in line print, China weak, new 52 week low. Jan $32.5 put spread 10.0%, dead.
- **MU** PUT: sold the beat, down 8.1%. Feb $790 put breakeven 9.1% away, open interest 918.
- **DRI** CALL: new 52 week high today, gate 5.
- **ACN** CALL: beat plus upgrade, but under a falling 50 day.
- **KMX** CALL: big beat, but the 50 day is falling.
- **MSFT** CALL: big call flow, but under a falling 50 day.
- **GD** PUT: downgrade, but above a rising 50 day.
- **COIN** PUT: IV 79.9%, over 60.

## Dropped for spread
- CCL Jan $31C 5.2%, CCL Feb $31C 10.9%, NKE Jan $32.5P 10.0%, NKE Feb $32.5P 9.4%

## Best Available
Board picks on Thursday closing marks. Nothing cleared Core.

## META CALL: Best Available, Tactical
- Why: most liquid near the money call on the board, above its 50 day
- Contract: Jan 15 $700 call, mark $34.25, delta 0.55, IV 39.6%
- Liquidity: Spread 2.0%, open interest 45,427, volume 3,235, volume to OI 0.07
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="META contract detail"><div class="oc-title">META $700 call, Jan 15, 28 days left, stock $703.80</div><div class="oc-facts"><div><span>Cost to buy</span><b>$3,425</b></div><div><span>Most you can lose</span><b>$3,425</b></div><div><span>Each $1 the stock moves</span><b>about $55</b></div><div><span>Breakeven at expiry</span><b>$734.25 (up 4.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$668.61</td><td class="dn">($1,679)</td><td class="dn">($1,901)</td></tr><tr><th scope="row">down 3%</th><td>$682.69</td><td class="dn">($1,110)</td><td class="dn">($1,349)</td></tr><tr><th scope="row">down 1%</th><td>$696.76</td><td class="dn">($436)</td><td class="dn">($685)</td></tr><tr><th scope="row">up 1%</th><td>$710.84</td><td class="up">$341</td><td class="up">$91</td></tr><tr><th scope="row">up 3%</th><td>$724.91</td><td class="up">$1,217</td><td class="up">$974</td></tr><tr><th scope="row">up 5%</th><td>$738.99</td><td class="up">$2,185</td><td class="up">$1,955</td></tr><tr><th scope="row">up 10%</th><td>$774.18</td><td class="up">$4,942</td><td class="up">$4,764</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $17.13 costs about ($1,712). Target at $51.38 makes about $1,713.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AMZN CALL: Best Available, Tactical
- Why: tight, liquid near the money call, above a flat 50 day
- Contract: Jan 15 $260 call, mark $10.12, delta 0.52, IV 34.8%
- Liquidity: Spread 2.5%, open interest 23,360, volume 4,178, volume to OI 0.18
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $260 call, Jan 15, 28 days left, stock $259.43</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,012</b></div><div><span>Most you can lose</span><b>$1,012</b></div><div><span>Each $1 the stock moves</span><b>about $52</b></div><div><span>Breakeven at expiry</span><b>$270.12 (up 4.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$246.46</td><td class="dn">($560)</td><td class="dn">($627)</td></tr><tr><th scope="row">down 3%</th><td>$251.65</td><td class="dn">($376)</td><td class="dn">($451)</td></tr><tr><th scope="row">down 1%</th><td>$256.84</td><td class="dn">($149)</td><td class="dn">($229)</td></tr><tr><th scope="row">up 1%</th><td>$262.02</td><td class="up">$121</td><td class="up">$40</td></tr><tr><th scope="row">up 3%</th><td>$267.21</td><td class="up">$435</td><td class="up">$355</td></tr><tr><th scope="row">up 5%</th><td>$272.40</td><td class="up">$788</td><td class="up">$713</td></tr><tr><th scope="row">up 10%</th><td>$285.37</td><td class="up">$1,813</td><td class="up">$1,757</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.06 costs about ($506). Target at $15.18 makes about $506.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- No third call: T Feb $23C volume 69, CCL spread 5.2%.

## XOM PUT: Best Available, Tactical
- Why: below a falling 50 day with oil soft near $80
- Contract: Jan 15 $150 put, mark $4.03, delta 0.46, IV 25.7%
- Liquidity: Spread 1.2%, open interest 12,440, volume 712, volume to OI 0.06
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Trend puts lose on average, keep it small.

<aside class="oc" aria-label="XOM contract detail"><div class="oc-title">XOM $150 put, Jan 15, 28 days left, stock $150.13</div><div class="oc-facts"><div><span>Cost to buy</span><b>$403</b></div><div><span>Most you can lose</span><b>$403</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$145.97 (down 2.8%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$142.62</td><td class="up">$446</td><td class="up">$426</td></tr><tr><th scope="row">down 3%</th><td>$145.63</td><td class="up">$240</td><td class="up">$215</td></tr><tr><th scope="row">down 1%</th><td>$148.63</td><td class="up">$67</td><td class="up">$38</td></tr><tr><th scope="row">up 1%</th><td>$151.63</td><td class="dn">($73)</td><td class="dn">($102)</td></tr><tr><th scope="row">up 3%</th><td>$154.63</td><td class="dn">($180)</td><td class="dn">($207)</td></tr><tr><th scope="row">up 5%</th><td>$157.64</td><td class="dn">($258)</td><td class="dn">($281)</td></tr><tr><th scope="row">up 10%</th><td>$165.14</td><td class="dn">($362)</td><td class="dn">($373)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $2.02 costs about ($201). Target at $6.05 makes about $202.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AAPL PUT: Best Available, Tactical
- Why: below a falling 50 day, but up 2.7% today so breakeven is now 5.9% away
- Contract: Jan 15 $325 put, mark $7.12, delta 0.41, IV 24.8%
- Liquidity: Spread 2.1%, open interest 13,826, volume 1,253, volume to OI 0.09
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $325 put, Jan 15, 28 days left, stock $328.73</div><div class="oc-facts"><div><span>Cost to buy</span><b>$712</b></div><div><span>Most you can lose</span><b>$712</b></div><div><span>Each $1 the stock moves</span><b>about $41</b></div><div><span>Breakeven at expiry</span><b>$317.88 (down 3.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$312.29</td><td class="up">$885</td><td class="up">$837</td></tr><tr><th scope="row">down 3%</th><td>$318.87</td><td class="up">$469</td><td class="up">$410</td></tr><tr><th scope="row">down 1%</th><td>$325.44</td><td class="up">$128</td><td class="up">$65</td></tr><tr><th scope="row">up 1%</th><td>$332.02</td><td class="dn">($139)</td><td class="dn">($200)</td></tr><tr><th scope="row">up 3%</th><td>$338.59</td><td class="dn">($337)</td><td class="dn">($391)</td></tr><tr><th scope="row">up 5%</th><td>$345.17</td><td class="dn">($477)</td><td class="dn">($521)</td></tr><tr><th scope="row">up 10%</th><td>$361.60</td><td class="dn">($651)</td><td class="dn">($670)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.56 costs about ($356). Target at $10.68 makes about $356.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## MSFT PUT: Best Available, Tactical
- Why: below a falling 50 day, RSI 37, but heavy bullish call flow is the risk
- Contract: Jan 15 $435 put, mark $14.43, delta 0.43, IV 34.8%
- Liquidity: Spread 3.8%, open interest 4,927, volume 374, volume to OI 0.08
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="MSFT contract detail"><div class="oc-title">MSFT $435 put, Jan 15, 28 days left, stock $439.20</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,443</b></div><div><span>Most you can lose</span><b>$1,443</b></div><div><span>Each $1 the stock moves</span><b>about $43</b></div><div><span>Breakeven at expiry</span><b>$420.57 (down 4.2%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$417.24</td><td class="up">$1,144</td><td class="up">$1,042</td></tr><tr><th scope="row">down 3%</th><td>$426.02</td><td class="up">$619</td><td class="up">$506</td></tr><tr><th scope="row">down 1%</th><td>$434.81</td><td class="up">$169</td><td class="up">$51</td></tr><tr><th scope="row">up 1%</th><td>$443.59</td><td class="dn">($208)</td><td class="dn">($326)</td></tr><tr><th scope="row">up 3%</th><td>$452.38</td><td class="dn">($516)</td><td class="dn">($627)</td></tr><tr><th scope="row">up 5%</th><td>$461.16</td><td class="dn">($761)</td><td class="dn">($862)</td></tr><tr><th scope="row">up 10%</th><td>$483.12</td><td class="dn">($1,153)</td><td class="dn">($1,220)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $7.22 costs about ($721). Target at $21.65 makes about $722.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Read
SPY is back under its 200 day, so calls stay tactical. A close above $734 reopens Core calls.

</div>
