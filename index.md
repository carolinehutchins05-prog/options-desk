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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-03</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 3, 2026
Live chain grading at 12:40 PM ET. Read only research, no trades placed.

## Market
- SPY $739.44 is above its 200 day ($731.89), so calls stay open. It is under its falling 50 day ($755.25).
- No Core contract today. Jan 15 is 43 days out, Jan 22 strikes have no open interest.
- Jobs report Friday Dec 4, Fed Dec 9. Holding through Friday is a bet on an unreleased print.

## Best Available
## AMZN CALL: Best Available, Tactical
- Why: no dated catalyst. Holding over a rising 50 day while tech bounces.
- Trend: $260.25 vs rising 50 day $255.51, RSI 54
- Contract: Jan 15 $260 call, mark $12.10, delta 0.53, IV 33.7%
- Liquidity: Spread 1.7%, open interest 18,717, volume today 1,452, volume to OI 0.08
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Dead on a close under $255.50.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $260 call, Jan 15, 43 days left, stock $259.39</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,210</b></div><div><span>Most you can lose</span><b>$1,210</b></div><div><span>Each $1 the stock moves</span><b>about $53</b></div><div><span>Breakeven at expiry</span><b>$272.10 (up 4.9%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$246.42</td><td class="dn">($587)</td><td class="dn">($641)</td></tr><tr><th scope="row">down 3%</th><td>$251.61</td><td class="dn">($386)</td><td class="dn">($445)</td></tr><tr><th scope="row">down 1%</th><td>$256.80</td><td class="dn">($148)</td><td class="dn">($210)</td></tr><tr><th scope="row">up 1%</th><td>$261.98</td><td class="up">$127</td><td class="up">$64</td></tr><tr><th scope="row">up 3%</th><td>$267.17</td><td class="up">$438</td><td class="up">$376</td></tr><tr><th scope="row">up 5%</th><td>$272.36</td><td class="up">$782</td><td class="up">$723</td></tr><tr><th scope="row">up 10%</th><td>$285.33</td><td class="up">$1,770</td><td class="up">$1,721</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.05 costs about ($605). Target at $18.15 makes about $605.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## QQQ PUT: Best Available, Tactical
- Why: tech index under its falling 50 day into Friday jobs and the Dec 9 Fed.
- Trend: $672.48 vs falling 50 day $701.41, RSI 49
- Contract: Jan 15 $670 put, mark $18.96, delta 0.44, IV 24.2%
- Liquidity: Spread 0.6%, open interest 22,749, volume today 2,037, volume to OI 0.09
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Dead on a close above $680.

<aside class="oc" aria-label="QQQ contract detail"><div class="oc-title">QQQ $670 put, Jan 15, 43 days left, stock $672.48</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,896</b></div><div><span>Most you can lose</span><b>$1,896</b></div><div><span>Each $1 the stock moves</span><b>about $44</b></div><div><span>Breakeven at expiry</span><b>$651.04 (down 3.2%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$638.86</td><td class="up">$1,887</td><td class="up">$1,821</td></tr><tr><th scope="row">down 3%</th><td>$652.31</td><td class="up">$1,023</td><td class="up">$943</td></tr><tr><th scope="row">down 1%</th><td>$665.76</td><td class="up">$293</td><td class="up">$204</td></tr><tr><th scope="row">up 1%</th><td>$679.20</td><td class="dn">($303)</td><td class="dn">($393)</td></tr><tr><th scope="row">up 3%</th><td>$692.65</td><td class="dn">($772)</td><td class="dn">($857)</td></tr><tr><th scope="row">up 5%</th><td>$706.10</td><td class="dn">($1,127)</td><td class="dn">($1,202)</td></tr><tr><th scope="row">up 10%</th><td>$739.73</td><td class="dn">($1,636)</td><td class="dn">($1,679)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $9.48 costs about ($948). Target at $28.44 makes about $948.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## NFLX PUT: Best Available, Tactical
- Why: no dated catalyst. Down 2%, 9.6% under its falling 50 day.
- Trend: $59.00 vs falling 50 day $65.26, RSI 43
- Contract: Jan 15 $59 put, mark $2.80, delta 0.46, IV 37.0%
- Liquidity: Spread 2.9%, open interest 5,350, volume today 202, volume to OI 0.04
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Dead on a close above $61.50.

<aside class="oc" aria-label="NFLX contract detail"><div class="oc-title">NFLX $59 put, Jan 15, 43 days left, stock $59.00</div><div class="oc-facts"><div><span>Cost to buy</span><b>$280</b></div><div><span>Most you can lose</span><b>$280</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$56.20 (down 4.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$56.05</td><td class="up">$157</td><td class="up">$146</td></tr><tr><th scope="row">down 3%</th><td>$57.23</td><td class="up">$87</td><td class="up">$75</td></tr><tr><th scope="row">down 1%</th><td>$58.41</td><td class="up">$25</td><td class="up">$12</td></tr><tr><th scope="row">up 1%</th><td>$59.59</td><td class="dn">($29)</td><td class="dn">($42)</td></tr><tr><th scope="row">up 3%</th><td>$60.77</td><td class="dn">($76)</td><td class="dn">($89)</td></tr><tr><th scope="row">up 5%</th><td>$61.95</td><td class="dn">($116)</td><td class="dn">($129)</td></tr><tr><th scope="row">up 10%</th><td>$64.90</td><td class="dn">($190)</td><td class="dn">($200)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $1.40 costs about ($140). Target at $4.20 makes about $140.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- Puts are Tactical only. The backtest showed trend puts lose on average, so keep them small.
- Only one call passes Tactical today. WMT failed volume, GE failed spread, IBM is a gap chase.

## Gapped Past Entry
- IBM: up 8.1% on the day. Not chased.

## Rejected
- WMT Jan 15 $125 call: volume today 66.
- META Jan 15 $635 put: open interest 149.
- ORCL Jan 15 $105 put: IV 75%. Reports Dec 14.
- IWM call: just under a falling 50 day.
- GPRE, MTDR: insider buys, but both under a falling 50 day.

## Dropped for spread
- GE $340C 5.0%, CAT $600P 10%, F $11P 5.1%, XLI $172C 24%


</div>
