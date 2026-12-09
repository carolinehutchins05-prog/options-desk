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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-09</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 9, 2026
> Provisional plan on last night's closing chains. The 10:00 AM run confirms on live quotes.

## Setup
- Fed decision at 2 PM. AVGO and ADBE report tonight. CPI Thursday.
- SPY closed $724.36, below its 200 day at $735.02. No Core call clears today.
- No contract clears every Core gate. Tactical tier only below.

## AMZN CALL: Best Available, Tactical
- Why: cleanest liquid uptrend left, no dated catalyst.
- Trend: $259.43 above a rising 50 day at $256.18, RSI 52.
- Contract: Jan 15 $260 call, mark $11.93, delta 0.52, IV 36.2%
- Liquidity: Spread 2.1%, open interest 23,603, volume today 4,896, volume to OI 0.21
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $260 call, Jan 15, 37 days left, stock $259.43</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,193</b></div><div><span>Most you can lose</span><b>$1,193</b></div><div><span>Each $1 the stock moves</span><b>about $52</b></div><div><span>Breakeven at expiry</span><b>$271.93 (up 4.8%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$246.46</td><td class="dn">($586)</td><td class="dn">($647)</td></tr><tr><th scope="row">down 3%</th><td>$251.65</td><td class="dn">($386)</td><td class="dn">($453)</td></tr><tr><th scope="row">down 1%</th><td>$256.84</td><td class="dn">($150)</td><td class="dn">($220)</td></tr><tr><th scope="row">up 1%</th><td>$262.02</td><td class="up">$124</td><td class="up">$53</td></tr><tr><th scope="row">up 3%</th><td>$267.21</td><td class="up">$435</td><td class="up">$364</td></tr><tr><th scope="row">up 5%</th><td>$272.40</td><td class="up">$779</td><td class="up">$711</td></tr><tr><th scope="row">up 10%</th><td>$285.37</td><td class="up">$1,768</td><td class="up">$1,713</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.97 costs about ($596). Target at $17.90 makes about $597.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## MSFT PUT: Best Available, Tactical
- Why: indicated down 3% premarket in a risk off tape. Trend puts lose on average, keep it small.
- Trend: $476.88 below a falling 50 day at $514.94, RSI 42.
- Contract: Jan 15 $470 put, mark $16.93, delta 0.55, IV 23.7%
- Liquidity: Spread 2.7%, open interest 6,555, volume today 655, volume to OI 0.10
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="MSFT contract detail"><div class="oc-title">MSFT $470 put, Jan 15, 37 days left, stock $476.88</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,693</b></div><div><span>Most you can lose</span><b>$1,693</b></div><div><span>Each $1 the stock moves</span><b>about $55</b></div><div><span>Breakeven at expiry</span><b>$453.07 (down 5.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$453.04</td><td class="up">$1,174</td><td class="up">$1,077</td></tr><tr><th scope="row">down 3%</th><td>$462.57</td><td class="up">$641</td><td class="up">$537</td></tr><tr><th scope="row">down 1%</th><td>$472.11</td><td class="up">$179</td><td class="up">$72</td></tr><tr><th scope="row">up 1%</th><td>$481.65</td><td class="dn">($214)</td><td class="dn">($320)</td></tr><tr><th scope="row">up 3%</th><td>$491.19</td><td class="dn">($542)</td><td class="dn">($644)</td></tr><tr><th scope="row">up 5%</th><td>$500.72</td><td class="dn">($810)</td><td class="dn">($904)</td></tr><tr><th scope="row">up 10%</th><td>$524.57</td><td class="dn">($1,267)</td><td class="dn">($1,335)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $8.47 costs about ($846). Target at $25.40 makes about $847.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## GOOGL PUT: Best Available, Tactical
- Why: megacap tech leading lower into the Fed. Trend puts lose on average, keep it small.
- Trend: $284.55 below a falling 50 day at $309.07, RSI 45.
- Contract: Jan 15 $285 put, mark $13.23, delta 0.47, IV 37.0%
- Liquidity: Spread 3.4%, open interest 8,962, volume today 441, volume to OI 0.05
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="GOOGL contract detail"><div class="oc-title">GOOGL $285 put, Jan 15, 37 days left, stock $284.55</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,323</b></div><div><span>Most you can lose</span><b>$1,323</b></div><div><span>Each $1 the stock moves</span><b>about $47</b></div><div><span>Breakeven at expiry</span><b>$271.77 (down 4.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$270.32</td><td class="up">$771</td><td class="up">$711</td></tr><tr><th scope="row">down 3%</th><td>$276.01</td><td class="up">$427</td><td class="up">$361</td></tr><tr><th scope="row">down 1%</th><td>$281.70</td><td class="up">$121</td><td class="up">$52</td></tr><tr><th scope="row">up 1%</th><td>$287.40</td><td class="dn">($145)</td><td class="dn">($216)</td></tr><tr><th scope="row">up 3%</th><td>$293.09</td><td class="dn">($375)</td><td class="dn">($444)</td></tr><tr><th scope="row">up 5%</th><td>$298.78</td><td class="dn">($569)</td><td class="dn">($635)</td></tr><tr><th scope="row">up 10%</th><td>$313.01</td><td class="dn">($919)</td><td class="dn">($972)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.62 costs about ($661). Target at $19.85 makes about $662.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Dropped for spread
- AAPL $355C 4.2%, LULU $90P 9.4%, GME $24P 5.8%, CASY $720C 11%, ROP $490C 44%, TSLA Dec 31 $360P 5.2%

## Rejected
- **SNPS**: beat, but below its 50 day.
- **AVAV**: falling 50 day, and the gap is a chase.
- **ACN**: earnings Dec 17, inside the holding window.
- **AVGO**, **ADBE**: earnings tonight.
- **TSLA** Jan $360P: breakeven 6.7% below spot, over the 5% limit.
- **META**: 50 day falling, no call.
- **NVDA**: RSI 31, already oversold.
- **AZO**: over $1,000 a share.

## Read
- Risk off into the Fed with tech leading lower. A dovish dot plot or strong AVGO print would flip it, so respect the stops.

</div>
