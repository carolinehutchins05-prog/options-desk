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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-23</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 23, 2026
Oil Drop Swing: OFF, WTI 5 day change up 3.9%, turns ON at $73.36.
Live chain grading at 9:53 AM ET. Read only research, no trades placed.

## Market Gate
- **SPY** $731.01, 0.7% under its 200 day ($736.43). Caution zone: calls only above both moving averages, half size.
- PCE has not printed yet. No entry until it is out.

## Best Available

## AMZN CALL: Best Available, Tactical
- Why: no dated catalyst. Flat while chips chop, above a rising 50 day.
- Trend: $272.62, above the 50 day ($257.00) and 200 day, RSI 63.
- Contract: Jan 15 $275 call, mark $6.83, delta 0.48, IV 27.8%
- Liquidity: Spread 2.2%, open interest 77,865, volume today 154, volume to OI 0.002
- Plan: Jan 15 expiry, enter after PCE if AMZN holds $271. Sell within about 3 to 5 trading days, or at +50% ($10.24), stop at 50% down ($3.41).

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $275 call, Jan 15, 23 days left, stock $272.62</div><div class="oc-facts"><div><span>Cost to buy</span><b>$683</b></div><div><span>Most you can lose</span><b>$683</b></div><div><span>Each $1 the stock moves</span><b>about $48</b></div><div><span>Breakeven at expiry</span><b>$281.83 (up 3.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$258.99</td><td class="dn">($479)</td><td class="dn">($528)</td></tr><tr><th scope="row">down 3%</th><td>$264.44</td><td class="dn">($338)</td><td class="dn">($401)</td></tr><tr><th scope="row">down 1%</th><td>$269.89</td><td class="dn">($140)</td><td class="dn">($214)</td></tr><tr><th scope="row">up 1%</th><td>$275.35</td><td class="up">$120</td><td class="up">$42</td></tr><tr><th scope="row">up 3%</th><td>$280.80</td><td class="up">$442</td><td class="up">$367</td></tr><tr><th scope="row">up 5%</th><td>$286.25</td><td class="up">$822</td><td class="up">$754</td></tr><tr><th scope="row">up 10%</th><td>$299.88</td><td class="up">$1,961</td><td class="up">$1,921</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.41 costs about ($342). Target at $10.24 makes about $341.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- No second or third call passes. AVGO spread 6.7%, PLTR and MCHP have falling 50 day lines.

## SPY PUT: Best Available, Tactical
- Why: chip export bill pressure and an unreleased PCE print. Trend puts lose on average in the backtest, keep it small.
- Trend: $731.01, under the 50 day ($740.07) and 200 day.
- Contract: Jan 15 $730 put, mark $8.62, delta 0.46, IV 13.4%
- Liquidity: Spread 0.9%, open interest 19,455, volume today 756, volume to OI 0.04
- Plan: Jan 15 expiry, enter only on a failed bounce into $733 to $736 after PCE. Sell within about 3 trading days, or at +50% ($12.93), stop at 50% down ($4.31).

<aside class="oc" aria-label="SPY contract detail"><div class="oc-title">SPY $730 put, Jan 15, 23 days left, stock $731.01</div><div class="oc-facts"><div><span>Cost to buy</span><b>$862</b></div><div><span>Most you can lose</span><b>$862</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$721.38 (down 1.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$694.46</td><td class="up">$2,601</td><td class="up">$2,601</td></tr><tr><th scope="row">down 3%</th><td>$709.08</td><td class="up">$1,346</td><td class="up">$1,308</td></tr><tr><th scope="row">down 1%</th><td>$723.70</td><td class="up">$353</td><td class="up">$281</td></tr><tr><th scope="row">up 1%</th><td>$738.32</td><td class="dn">($304)</td><td class="dn">($378)</td></tr><tr><th scope="row">up 3%</th><td>$752.94</td><td class="dn">($653)</td><td class="dn">($703)</td></tr><tr><th scope="row">up 5%</th><td>$767.56</td><td class="dn">($799)</td><td class="dn">($822)</td></tr><tr><th scope="row">up 10%</th><td>$804.11</td><td class="dn">($861)</td><td class="dn">($862)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.31 costs about ($431). Target at $12.93 makes about $431.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- No second or third put passes. NVDA Jan $135 put break even 5.2% away (limit 5%). AAPL Jan $340 put volume 74 (needs 100).

## Gapped Past Entry
- **AVGO** up 1.8% at $396.12. Break even now 4.2% away, spread 6.7%. **Dead today.**

## Dropped for spread
- AVGO Jan $395C 6.7%, FSLR Jan $155P 8.7%, SMH Feb $445P 7.6%, TSM Feb $350P 8.9%, AMAT Feb $300P 8.6%, XOM Feb $160P 11.8%, CVX Feb $210P 10.2%

## Rejected, and why
- **AMZN** Feb $275 call: break even 6.5% away, above the 52 week high.
- **NVDA** Feb $135 put: break even 7.8% away, delta 0.43.
- **PLTR**: 50 day falling. Script contract had a 12% spread.
- **MCHP**, **NAT**, **BORR**: 50 day falling or flat.

## Sector Options
- Financials, small caps and health care are up, but every one is under its 50 day. A bounce, not leadership.
- Semis are flat, not down: AVGO and NVDA bid, AMAT and TSM bleeding. Every put contract failed the 3% spread bar.

Green but narrow tape, no core trade. A soft PCE print kills the SPY put.

</div>
