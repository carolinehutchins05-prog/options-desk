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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-21</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 21, 2026
Oil Drop Swing: OFF, WTI 5 day change up 5.3% ($81.60), turns ON at $68.47.
Live chain grading at 9:45 ET. Read only research, no trades placed.

## Market Gate
* SPY $730.59 live, still below its 200 day. No core call clears today.

## Gapped Past Entry
* **AMZN** Jan 15 $270 call: break even now 3.5% away after a 1.4% gap up. Tactical only.

## Rejected
* **MSFT PUT**: Jan 15 $460, spread 6.4%, volume 53.
* **NFLX PUT**: Jan 15 $62, spread 6.5%, volume 7.
* **NKE PUT**: Jan 15 $31, spread 20%, open interest 0.
* **INTC PUT**: Jan 15 $57, IV 64% and open interest 0.
* **LRCX PUT**: Jan 15 $190, spread 10%, volume 10.
* **DAL CALL**: Berkshire bought three days running, but price sits under a falling 50 day.
* **KMX, CCL CALL**: trend passes, chains fail spread.

## Best Available
Tactical tier, live marks. SPY is below its 200 day, so keep size small.

## AMZN CALL: Best Available, Tactical
* Why: megacap AI and ad bid, above a rising 50 day, RSI 57.
* Contract: Jan 15 $270 call, mark $7.68, delta 0.49, IV 29.8%
* Liquidity: Spread 3.3%, open interest 29,603, volume today 655, volume to OI 0.02
* Plan: Jan 15 expiry, enter on a pullback toward $266, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $270 call, Jan 15, 25 days left, stock $268.18</div><div class="oc-facts"><div><span>Cost to buy</span><b>$768</b></div><div><span>Most you can lose</span><b>$768</b></div><div><span>Each $1 the stock moves</span><b>about $49</b></div><div><span>Breakeven at expiry</span><b>$277.68 (up 3.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$254.77</td><td class="dn">($505)</td><td class="dn">($558)</td></tr><tr><th scope="row">down 3%</th><td>$260.13</td><td class="dn">($351)</td><td class="dn">($416)</td></tr><tr><th scope="row">down 1%</th><td>$265.50</td><td class="dn">($143)</td><td class="dn">($216)</td></tr><tr><th scope="row">up 1%</th><td>$270.86</td><td class="up">$121</td><td class="up">$45</td></tr><tr><th scope="row">up 3%</th><td>$276.23</td><td class="up">$442</td><td class="up">$367</td></tr><tr><th scope="row">up 5%</th><td>$281.59</td><td class="up">$813</td><td class="up">$745</td></tr><tr><th scope="row">up 10%</th><td>$295.00</td><td class="up">$1,918</td><td class="up">$1,874</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.84 costs about ($384). Target at $11.52 makes about $384.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## TSLA CALL: Best Available, Tactical
* Why: up 1.5% with megacap tech, above its 50 day, RSI 55.
* Contract: Jan 15 $400 call, mark $17.10, delta 0.53, IV 40.3%
* Liquidity: Spread 1.8%, open interest 35,256, volume today 751, volume to OI 0.02
* Plan: Jan 15 expiry, enter only on a hold above $398, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="TSLA contract detail"><div class="oc-title">TSLA $400 call, Jan 15, 25 days left, stock $399.11</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,710</b></div><div><span>Most you can lose</span><b>$1,710</b></div><div><span>Each $1 the stock moves</span><b>about $53</b></div><div><span>Breakeven at expiry</span><b>$417.10 (up 4.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$379.15</td><td class="dn">($888)</td><td class="dn">($1,017)</td></tr><tr><th scope="row">down 3%</th><td>$387.14</td><td class="dn">($593)</td><td class="dn">($736)</td></tr><tr><th scope="row">down 1%</th><td>$395.12</td><td class="dn">($237)</td><td class="dn">($389)</td></tr><tr><th scope="row">up 1%</th><td>$403.10</td><td class="up">$180</td><td class="up">$26</td></tr><tr><th scope="row">up 3%</th><td>$411.08</td><td class="up">$656</td><td class="up">$505</td></tr><tr><th scope="row">up 5%</th><td>$419.07</td><td class="up">$1,188</td><td class="up">$1,044</td></tr><tr><th scope="row">up 10%</th><td>$439.02</td><td class="up">$2,725</td><td class="up">$2,615</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $8.55 costs about ($855). Target at $25.65 makes about $855.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## PLTR CALL: Best Available, Tactical
* Why: new 20 day high breakout, up 3.0%, RSI 68. Extended 16% above its 50 day.
* Contract: Jan 15 $210 call, mark $10.18, delta 0.53, IV 44.9%
* Liquidity: Spread 3.4%, open interest 19,305, volume today 487, volume to OI 0.03
* Plan: Jan 15 expiry, enter only on a pullback holding $206, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="PLTR contract detail"><div class="oc-title">PLTR $210 call, Jan 15, 25 days left, stock $210.36</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,018</b></div><div><span>Most you can lose</span><b>$1,018</b></div><div><span>Each $1 the stock moves</span><b>about $53</b></div><div><span>Breakeven at expiry</span><b>$220.18 (up 4.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$199.84</td><td class="dn">($493)</td><td class="dn">($569)</td></tr><tr><th scope="row">down 3%</th><td>$204.05</td><td class="dn">($327)</td><td class="dn">($409)</td></tr><tr><th scope="row">down 1%</th><td>$208.26</td><td class="dn">($130)</td><td class="dn">($217)</td></tr><tr><th scope="row">up 1%</th><td>$212.46</td><td class="up">$96</td><td class="up">$9</td></tr><tr><th scope="row">up 3%</th><td>$216.67</td><td class="up">$351</td><td class="up">$265</td></tr><tr><th scope="row">up 5%</th><td>$220.88</td><td class="up">$633</td><td class="up">$551</td></tr><tr><th scope="row">up 10%</th><td>$231.40</td><td class="up">$1,439</td><td class="up">$1,374</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.09 costs about ($509). Target at $15.27 makes about $509.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Puts
* No put passes the tactical tier. The closest contract failed on spread at 4.3% against a 4% cap.

## Dropped for spread
* MSFT $460P 6.4%, NFLX $62P 6.5%, NKE $31P 20%, LRCX $190P 10%, XLC $116C 70%, XLY $118C 22%, XLP $87P 13%, KO $92.50P 5.1%, WMT $120P 15%


</div>
