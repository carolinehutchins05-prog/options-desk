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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-24</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 24, 2026
Provisional plan on closing marks. The 10:00 AM run confirms on live quotes.

## Today's Catalysts
- Christmas Eve half day, stocks close 1 PM ET. Thin volume and a three day weekend of theta.
- SPY closed 734.44, above its 200 day at 732.20. Calls allowed, thin cushion.
- Dec 23 rebound on a 3.8% Brent drop, every sector green.
- No contract cleared every Core gate. Feb 19 at the money break evens sit 6% to 8% out.

## Best Available

## AMZN CALL: **Best Available, Tactical**
- Why: above a rising 50 day, earnings Feb 4 sit well outside the hold.
- Trend: 273.24 vs 50 day 257.30 rising, RSI 63.
- Contract: Jan 15 $275 call, mark $6.83, delta 0.49, IV 26.8%
- Liquidity: Spread 2.2%, open interest 77,865, volume today 11,110, volume to OI 0.14
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $275 call, Jan 15, 22 days left, stock $273.24</div><div class="oc-facts"><div><span>Cost to buy</span><b>$683</b></div><div><span>Most you can lose</span><b>$683</b></div><div><span>Each $1 the stock moves</span><b>about $49</b></div><div><span>Breakeven at expiry</span><b>$281.83 (up 3.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$259.58</td><td class="dn">($486)</td><td class="dn">($536)</td></tr><tr><th scope="row">down 3%</th><td>$265.04</td><td class="dn">($345)</td><td class="dn">($409)</td></tr><tr><th scope="row">down 1%</th><td>$270.51</td><td class="dn">($143)</td><td class="dn">($218)</td></tr><tr><th scope="row">up 1%</th><td>$275.97</td><td class="up">$123</td><td class="up">$45</td></tr><tr><th scope="row">up 3%</th><td>$281.44</td><td class="up">$455</td><td class="up">$379</td></tr><tr><th scope="row">up 5%</th><td>$286.90</td><td class="up">$845</td><td class="up">$778</td></tr><tr><th scope="row">up 10%</th><td>$300.56</td><td class="up">$2,008</td><td class="up">$1,971</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.42 costs about ($341). Target at $10.25 makes about $342.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## TSLA CALL: **Best Available, Tactical**
- Why: Q4 deliveries expected around Jan 2, inside the hold.
- Trend: 394.02 vs 50 day 382.44 rising, RSI 55.5.
- Contract: Jan 15 $390 call, mark $17.15, delta 0.57, IV 37.2%
- Liquidity: Spread 2.9%, open interest 8,301, volume today 1,963, volume to OI 0.24
- Plan: Jan 15 expiry, sell into or just after deliveries, or at +50%, stop at 50% down.

<aside class="oc" aria-label="TSLA contract detail"><div class="oc-title">TSLA $390 call, Jan 15, 22 days left, stock $394.02</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,715</b></div><div><span>Most you can lose</span><b>$1,715</b></div><div><span>Each $1 the stock moves</span><b>about $57</b></div><div><span>Breakeven at expiry</span><b>$407.15 (up 3.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$374.32</td><td class="dn">($946)</td><td class="dn">($1,077)</td></tr><tr><th scope="row">down 3%</th><td>$382.20</td><td class="dn">($634)</td><td class="dn">($778)</td></tr><tr><th scope="row">down 1%</th><td>$390.08</td><td class="dn">($252)</td><td class="dn">($402)</td></tr><tr><th scope="row">up 1%</th><td>$397.96</td><td class="up">$199</td><td class="up">$50</td></tr><tr><th scope="row">up 3%</th><td>$405.84</td><td class="up">$715</td><td class="up">$575</td></tr><tr><th scope="row">up 5%</th><td>$413.72</td><td class="up">$1,291</td><td class="up">$1,165</td></tr><tr><th scope="row">up 10%</th><td>$433.42</td><td class="up">$2,932</td><td class="up">$2,849</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $8.58 costs about ($857). Target at $25.73 makes about $858.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## TGT PUT: **Best Available, Tactical**
- Why: under its 50 day, RSI 43.7. No dated catalyst. Trend puts lose on average, keep it small.
- Trend: 160.39 vs 50 day 162.40.
- Contract: Jan 15 $160 put, mark $4.33, delta 0.46, IV 29.5%
- Liquidity: Spread 3.5%, open interest 3,794, volume today 236, volume to OI 0.06
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="TGT contract detail"><div class="oc-title">TGT $160 put, Jan 15, 22 days left, stock $160.39</div><div class="oc-facts"><div><span>Cost to buy</span><b>$433</b></div><div><span>Most you can lose</span><b>$433</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$155.67 (down 2.9%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$152.37</td><td class="up">$469</td><td class="up">$439</td></tr><tr><th scope="row">down 3%</th><td>$155.58</td><td class="up">$251</td><td class="up">$214</td></tr><tr><th scope="row">down 1%</th><td>$158.79</td><td class="up">$68</td><td class="up">$26</td></tr><tr><th scope="row">up 1%</th><td>$161.99</td><td class="dn">($79)</td><td class="dn">($122)</td></tr><tr><th scope="row">up 3%</th><td>$165.20</td><td class="dn">($193)</td><td class="dn">($232)</td></tr><tr><th scope="row">up 5%</th><td>$168.41</td><td class="dn">($276)</td><td class="dn">($309)</td></tr><tr><th scope="row">up 10%</th><td>$176.43</td><td class="dn">($388)</td><td class="dn">($404)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $2.17 costs about ($216). Target at $6.50 makes about $217.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Rejected
- DIS call: new 52 week high Dec 23.
- V, SHOP, CDW calls: break even lands above the 52 week high.
- P, NFLX, PLTR calls: 50 day not rising.
- JPM, AXP puts: Jan 15 volume under 100.
- COIN put: crypto bounce in progress.

## Dropped for spread
- TSLA Feb $400C 3.6%, JPM Feb $310P 5.5%, AXP Feb $300P 5.3%, COIN Feb $100P 5.7%

Expect a pinned half day near SPY 734 to 740. A SPY close under 732 moves calls to the caution zone.

</div>
