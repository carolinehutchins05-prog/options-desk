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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-29</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 29, 2026
Oil Drop Swing: OFF, WTI 5 day change down 2.5% ($79.93), turns ON at $75.91.
Live chain grading at 10:01 ET. Read only research, no trades placed.

## Market Gate
- **SPY** $738.18, flat, and 0.1% above its 200 day ($737.40). Calls are allowed. Under $737.40 the half size caution zone applies.

## Best Available
- Calls: none pass, even at the tactical tier.
- Closest was the **TSLA** Jan 22 $390 call. Open interest is 557 and the gate is 2,000. Spread 2.4%, volume 132 and break even 4.1% away all pass.
- **SPY** Jan 22 $740 call passes the numbers, but its 50 day is falling, so the trend gate blocks it.
- Puts: two pass. Trend puts lose on average in the backtest, so keep them small.
- **TLT** and **GLD** are the same bet on higher yields. Pick one. TLT is the cheaper and cleaner contract.

## TLT PUT: Best Available, Tactical
- Why: the 10 year yield is near 5.06%, and Fed minutes land Wednesday at 2 PM. TLT is the long Treasury bond fund.
- Trend: $79.38, down 0.4% today and 1.8% under its 50 day ($80.86). It is also under the 200 day ($83.14). RSI 38.6 at the last close.
- Contract: Feb 19 $80 put, mark $1.62, delta 0.52, IV 12.8%, 52 days, break even $78.38, 1.3% away.
- Liquidity: Spread 1.9%, open interest 36,721, volume today 155, volume to OI 0.00
- Entry: **TLT** under $79.50, paying $1.63 or less. Skip it if the contract runs past $1.75.
- Stop: $0.81 on the contract, or **TLT** back above $80.00.
- Plan: Feb 19 expiry, sell before the Fed minutes Wednesday 2 PM, or at a 50% gain ($2.43). That target needs TLT near $78, which is a lot to ask in one day.

<aside class="oc" aria-label="TLT contract detail"><div class="oc-title">TLT $80 put, Feb 19, 52 days left, stock $79.38</div><div class="oc-facts"><div><span>Cost to buy</span><b>$162</b></div><div><span>Most you can lose</span><b>$162</b></div><div><span>Each $1 the stock moves</span><b>about $52</b></div><div><span>Breakeven at expiry</span><b>$78.38 (down 1.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$75.41</td><td class="up">$277</td><td class="up">$277</td></tr><tr><th scope="row">down 3%</th><td>$77.00</td><td class="up">$149</td><td class="up">$147</td></tr><tr><th scope="row">down 1%</th><td>$78.59</td><td class="up">$43</td><td class="up">$39</td></tr><tr><th scope="row">up 1%</th><td>$80.17</td><td class="dn">($38)</td><td class="dn">($43)</td></tr><tr><th scope="row">up 3%</th><td>$81.76</td><td class="dn">($94)</td><td class="dn">($98)</td></tr><tr><th scope="row">up 5%</th><td>$83.35</td><td class="dn">($128)</td><td class="dn">($131)</td></tr><tr><th scope="row">up 10%</th><td>$87.32</td><td class="dn">($158)</td><td class="dn">($159)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $0.81 costs about ($81). Target at $2.43 makes about $81.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## GLD PUT: Best Available, Tactical
- Why: yields near 5% and a December Fed hike are weighing on gold. No dated catalyst beyond the Wednesday minutes.
- Trend: $327.32, down 0.5% today and 6.6% under a falling 50 day ($350.59). RSI 45.6 at the last close. This is the clearest downtrend on the list.
- Contract: Feb 19 $325 put, mark $10.10, delta 0.43, IV 24.7%, 52 days, break even $314.90, 3.8% away.
- Liquidity: Spread 2.0%, open interest 16,697, volume today 316, volume to OI 0.02. About 307 of those traded as part of spreads, so outright volume is thin.
- Entry: a bounce toward $329 that fails.
- Stop: $5.05 on the contract, or **GLD** back above $330.
- Plan: Feb 19 expiry, sell before the Fed minutes Wednesday 2 PM, or at a 50% gain ($15.15). That needs GLD near $317.

<aside class="oc" aria-label="GLD contract detail"><div class="oc-title">GLD $325 put, Feb 19, 52 days left, stock $327.32</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,010</b></div><div><span>Most you can lose</span><b>$1,010</b></div><div><span>Each $1 the stock moves</span><b>about $43</b></div><div><span>Breakeven at expiry</span><b>$314.90 (down 3.8%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$310.95</td><td class="up">$868</td><td class="up">$835</td></tr><tr><th scope="row">down 3%</th><td>$317.50</td><td class="up">$473</td><td class="up">$436</td></tr><tr><th scope="row">down 1%</th><td>$324.05</td><td class="up">$137</td><td class="up">$97</td></tr><tr><th scope="row">up 1%</th><td>$330.59</td><td class="dn">($143)</td><td class="dn">($183)</td></tr><tr><th scope="row">up 3%</th><td>$337.14</td><td class="dn">($369)</td><td class="dn">($408)</td></tr><tr><th scope="row">up 5%</th><td>$343.69</td><td class="dn">($547)</td><td class="dn">($582)</td></tr><tr><th scope="row">up 10%</th><td>$360.05</td><td class="dn">($823)</td><td class="dn">($846)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.05 costs about ($505). Target at $15.15 makes about $505.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Recheck Later
- **IWM** Feb 19 $270 put: every tactical number passes except volume, 80 against 100. Mark $7.07, spread 1.1%, open interest 12,306, delta 0.53, IV 16.0%.
- **IWM** is $267.32, 1.8% under a falling 50 day ($272.20). It has no dated catalyst.
- **NVDA** Feb 19 $150 put: volume 89 against 100. Mark $14.40, spread 1.4%, open interest 42,633, break even 4.1% away.

## Rejected
- **AAPL** Feb 19 $350 put: only 34 traded. Spread 1.3% and break even 2.7% away both pass.
- **NVDA** Jan 22 $140 put: 79 traded and break even 5.2% away, limit 5%.
- **AMZN** Feb 19 $275 call: break even 5.9% away, only 22 traded.
- **SPY** and **QQQ** puts: both trade above their 50 day.
- **PLTR** Feb 19 $210 call: break even 9.0% away.
- **NFLX** Feb 19 $65 call: break even 7.3% away.
- **IBIT** Feb 19 $28 put: break even 7.0% away.
- **MU** Feb 19 $730 put: break even 8.0% away, 34 traded. **AMD** put: IV 62%.
- **AVGO** Feb 19 $400 call: break even 6.1% away.

## Dropped for spread
- PLTR Jan $205C 5.3%, BRK.B Feb $590C 5.8%, MSFT Feb $470P 6.4%, BAC Feb $47.50P 4.7%, AMZN Jan 29 $275C 4.4%, JPM Feb $310P 7.3%, KO Feb $95P 5.0%, GLNG Feb $47C 40%

## Bottom Line
Yields up is the only theme with tradeable contracts. **TLT** back above $80, or soft Fed minutes, ends the put case.

</div>
