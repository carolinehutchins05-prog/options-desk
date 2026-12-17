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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-17</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 17, 2026
Live chain grading at 9:52 ET. Read only research, no trades placed.

Oil Drop Swing: OFF. WTI 5 day change down 1.6%, turns ON at $69.48.

- SPY is under its 200 day, so no core call clears today.

## Best Available

## QQQ PUT: Best Available, Tactical
- Why: rally rests on an unconfirmed China chip export headline, with Micron reporting tonight and Fed tightening talk.
- Trend: $656.79, 3.6% under a falling 50 day of $681.33, despite a 2.8% gap up.
- Contract: Jan 15 $655 put, mark $17.77, delta 0.46, IV 26.4%
- Liquidity: Spread 0.7%, open interest 14,370, volume today 134, volume to OI 0.01
- Plan: Jan 15 expiry, enter only if QQQ fades under $652, sell within about 3 to 5 trading days, or at +50% ($26.65), stop at 50% down ($8.88).

<aside class="oc" aria-label="QQQ contract detail"><div class="oc-title">QQQ $655 put, Jan 15, 29 days left, stock $656.79</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,777</b></div><div><span>Most you can lose</span><b>$1,777</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$637.23 (down 3.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$623.95</td><td class="up">$1,903</td><td class="up">$1,811</td></tr><tr><th scope="row">down 3%</th><td>$637.09</td><td class="up">$1,024</td><td class="up">$910</td></tr><tr><th scope="row">down 1%</th><td>$650.22</td><td class="up">$285</td><td class="up">$159</td></tr><tr><th scope="row">up 1%</th><td>$663.36</td><td class="dn">($311)</td><td class="dn">($440)</td></tr><tr><th scope="row">up 3%</th><td>$676.49</td><td class="dn">($773)</td><td class="dn">($892)</td></tr><tr><th scope="row">up 5%</th><td>$689.63</td><td class="dn">($1,114)</td><td class="dn">($1,217)</td></tr><tr><th scope="row">up 10%</th><td>$722.47</td><td class="dn">($1,578)</td><td class="dn">($1,630)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $8.88 costs about ($889). Target at $26.65 makes about $888.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

Trend puts lost on average in the backtest, so keep it small and short. Today's tape is up, so this is a fade only.

Calls: none pass the tactical tier. The closest call failed on a 6.1% breakeven distance and 49% IV.

## Dropped for spread
- CVX Jan 15 $195P 15%, ADBE Jan 15 $200P 16%, CMG Jan 15 $35C 22%, WMT Jan 15 $120P 5.5%, KO Jan 15 $92.5P 7.5%, XLP Jan 15 $87P 6.4%

## Rejected
- **AMZN** put: rallied back to its 50 day. Gapped past entry.
- **TGT** call: RSI 44.6, only 0.3% over its 50 day, no catalyst.
- **IWM** put: open interest 757, volume 35.
- **NKE**: reports tonight.
- **KMX** call: under a falling 50 day, chasing a print gap.
- **USAR**, **TMC**: director buys of $2.8M and $1.9M, but low priced small caps, not graded.

Chips lead a second day, but nearly every chip name is still under its 50 day. A close back above those lines ends the put lean.

</div>
