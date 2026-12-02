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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-02</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 2, 2026
Live chain grading at 11:08 AM ET. Read only research, no trades placed.

- SPY is above its 200 day ($739.17 vs about $731.58), so calls are open. It is still under its 50 day.
- **No Core trade cleared.** No expiry sits in the 45 to 60 day band today: Jan 15 is 44 days out, Feb 19 is 79.

## Best Available
Tactical tier, short holds only.

## AMZN CALL: Best Available, Tactical
- Why: trend pass with the most liquid chain of the call side. No dated catalyst.
- Trend: $263.07 vs rising 50 day $255.36, RSI 54.
- Contract: Jan 15 $260 call, mark $14.48, delta 0.58, IV 33.6%
- Liquidity: Spread 2.4%, open interest 19,758, volume today 3,591, volume to OI 0.18
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($21.71), stop at 50% down ($7.24). Cost $1,448.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $260 call, Jan 15, 44 days left, stock $263.07</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,448</b></div><div><span>Most you can lose</span><b>$1,448</b></div><div><span>Each $1 the stock moves</span><b>about $58</b></div><div><span>Breakeven at expiry</span><b>$274.48 (up 4.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$249.92</td><td class="dn">($663)</td><td class="dn">($720)</td></tr><tr><th scope="row">down 3%</th><td>$255.18</td><td class="dn">($432)</td><td class="dn">($493)</td></tr><tr><th scope="row">down 1%</th><td>$260.44</td><td class="dn">($163)</td><td class="dn">($226)</td></tr><tr><th scope="row">up 1%</th><td>$265.70</td><td class="up">$141</td><td class="up">$79</td></tr><tr><th scope="row">up 3%</th><td>$270.96</td><td class="up">$480</td><td class="up">$420</td></tr><tr><th scope="row">up 5%</th><td>$276.22</td><td class="up">$851</td><td class="up">$793</td></tr><tr><th scope="row">up 10%</th><td>$289.38</td><td class="up">$1,894</td><td class="up">$1,848</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $7.24 costs about ($724). Target at $21.71 makes about $723.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## WMT CALL: Best Available, Tactical
- Why: rides today's rotation into defensives. Ex dividend Dec 11.
- Trend: $127.98 vs rising 50 day $119.42, RSI 54.
- Contract: Jan 15 $130 call, mark $3.20, delta 0.46, IV 21.6%
- Liquidity: Spread 3.1%, open interest 21,256, volume today 339, volume to OI 0.02
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($4.80), stop at 50% down ($1.60). Cost $320.

<aside class="oc" aria-label="WMT contract detail"><div class="oc-title">WMT $130 call, Jan 15, 44 days left, stock $127.98</div><div class="oc-facts"><div><span>Cost to buy</span><b>$320</b></div><div><span>Most you can lose</span><b>$320</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$133.20 (up 4.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$121.58</td><td class="dn">($215)</td><td class="dn">($229)</td></tr><tr><th scope="row">down 3%</th><td>$124.14</td><td class="dn">($150)</td><td class="dn">($167)</td></tr><tr><th scope="row">down 1%</th><td>$126.70</td><td class="dn">($60)</td><td class="dn">($79)</td></tr><tr><th scope="row">up 1%</th><td>$129.26</td><td class="up">$57</td><td class="up">$36</td></tr><tr><th scope="row">up 3%</th><td>$131.82</td><td class="up">$201</td><td class="up">$179</td></tr><tr><th scope="row">up 5%</th><td>$134.38</td><td class="up">$370</td><td class="up">$350</td></tr><tr><th scope="row">up 10%</th><td>$140.78</td><td class="up">$883</td><td class="up">$868</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $1.60 costs about ($160). Target at $4.80 makes about $160.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## QQQ PUT: Best Available, Tactical
- Why: Nvidia CEO Senate testimony Thu Dec 3, FOMC next week. Semis led today's drop.
- Trend: $665.55 vs falling 50 day $703.04.
- Contract: Jan 15 $665 put, mark $20.21, delta 0.46, IV 24.1%
- Liquidity: Spread 0.7%, open interest 21,920, volume today 5,971, volume to OI 0.27
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($30.31), stop at 50% down ($10.10). Cost $2,021.
- Trend puts lose on average in the backtest. Keep it small.

<aside class="oc" aria-label="QQQ contract detail"><div class="oc-title">QQQ $665 put, Jan 15, 44 days left, stock $665.55</div><div class="oc-facts"><div><span>Cost to buy</span><b>$2,021</b></div><div><span>Most you can lose</span><b>$2,021</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$644.79 (down 3.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$632.27</td><td class="up">$1,903</td><td class="up">$1,838</td></tr><tr><th scope="row">down 3%</th><td>$645.58</td><td class="up">$1,037</td><td class="up">$958</td></tr><tr><th scope="row">down 1%</th><td>$658.89</td><td class="up">$299</td><td class="up">$211</td></tr><tr><th scope="row">up 1%</th><td>$672.21</td><td class="dn">($310)</td><td class="dn">($399)</td></tr><tr><th scope="row">up 3%</th><td>$685.52</td><td class="dn">($794)</td><td class="dn">($880)</td></tr><tr><th scope="row">up 5%</th><td>$698.83</td><td class="dn">($1,166)</td><td class="dn">($1,244)</td></tr><tr><th scope="row">up 10%</th><td>$732.11</td><td class="dn">($1,716)</td><td class="dn">($1,763)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $10.10 costs about ($1,011). Target at $30.31 makes about $1,010.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## NFLX PUT: Best Available, Tactical
- Why: fresh 52 week low on Nov 20, falling 50 day. No dated catalyst.
- Trend: $60.24 vs falling 50 day $65.50, RSI 45.
- Contract: Jan 15 $60 put, mark $2.77, delta 0.45, IV 36.4%
- Liquidity: Spread 3.3%, open interest 20,467, volume today 190, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($4.15), stop at 50% down ($1.38). Cost $277.

<aside class="oc" aria-label="NFLX contract detail"><div class="oc-title">NFLX $60 put, Jan 15, 44 days left, stock $60.24</div><div class="oc-facts"><div><span>Cost to buy</span><b>$277</b></div><div><span>Most you can lose</span><b>$277</b></div><div><span>Each $1 the stock moves</span><b>about $45</b></div><div><span>Breakeven at expiry</span><b>$57.23 (down 5.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$57.23</td><td class="up">$156</td><td class="up">$145</td></tr><tr><th scope="row">down 3%</th><td>$58.43</td><td class="up">$86</td><td class="up">$74</td></tr><tr><th scope="row">down 1%</th><td>$59.64</td><td class="up">$25</td><td class="up">$12</td></tr><tr><th scope="row">up 1%</th><td>$60.84</td><td class="dn">($29)</td><td class="dn">($42)</td></tr><tr><th scope="row">up 3%</th><td>$62.05</td><td class="dn">($76)</td><td class="dn">($88)</td></tr><tr><th scope="row">up 5%</th><td>$63.25</td><td class="dn">($115)</td><td class="dn">($127)</td></tr><tr><th scope="row">up 10%</th><td>$66.26</td><td class="dn">($188)</td><td class="dn">($197)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $1.38 costs about ($139). Target at $4.15 makes about $138.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Rejected
- **SMH** put: open interest 1,332 and break even 6.2% away.
- **UMAC**, **BKD**, **CRML** (insider buys): all below a falling 50 day.
- **INTC**, **PLTR** puts: IV over 60%.

## Dropped for spread
- XLV $185C 8.8%, XLF $57C 8.2%, XLP $91C 4.9%


</div>
