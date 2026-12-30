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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-30</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 30, 2026
Oil Drop Swing: ARMED, WTI 5 day change down 9.1% ($76.70). Turns ON at a close of $73.16 or lower tomorrow, or about $75.95 today. No entries yet.
Live chain grading at 10:02 ET. Read only research, no trades placed.

## Market Gate
- **SPY** $735.75, 0.3% under its 200 day ($737.77). That is the caution zone, so calls are half size only.
- Fed minutes land at 2:00 PM. No entries before then.

## Best Available
- Three puts and one call pass the tactical tier. Trend puts lose on average in the backtest, so keep them small.
- The puts are close to one bet on higher yields and weaker stocks. Pick one. **TLT** is the cheapest.
- The closest second call was **TSLA** Jan 22 $390, blocked by open interest of 592 against 2,000.

## TLT PUT: Best Available, Tactical
- Why: a direct bet on higher yields if the Fed minutes read hawkish at 2:00 PM. TLT is the long Treasury bond fund.
- Trend: $79.33, down 0.2% today and 1.9% under its 50 day ($80.84). RSI 38.3 at the last close.
- Contract: Feb 19 $80 put, mark $1.61, delta 0.53, IV 12.5%, 51 days, break even $78.39, 1.2% away.
- Liquidity: Spread 1.9%, open interest 37,146, volume today 158, volume to OI 0.00
- Entry: only after the minutes, if **TLT** is still under $79.50. Pay $1.65 or less.
- Stop: $0.80 on the contract, or **TLT** back above $80.00.
- Plan: Feb 19 expiry, sell within about 3 to 5 trading days, or at a 50% gain ($2.41). An ETF, so no earnings.

<aside class="oc" aria-label="TLT contract detail"><div class="oc-title">TLT $80 put, Feb 19, 51 days left, stock $79.33</div><div class="oc-facts"><div><span>Cost to buy</span><b>$161</b></div><div><span>Most you can lose</span><b>$161</b></div><div><span>Each $1 the stock moves</span><b>about $53</b></div><div><span>Breakeven at expiry</span><b>$78.39 (down 1.2%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$75.36</td><td class="up">$281</td><td class="up">$281</td></tr><tr><th scope="row">down 3%</th><td>$76.95</td><td class="up">$151</td><td class="up">$149</td></tr><tr><th scope="row">down 1%</th><td>$78.54</td><td class="up">$43</td><td class="up">$40</td></tr><tr><th scope="row">up 1%</th><td>$80.12</td><td class="dn">($39)</td><td class="dn">($43)</td></tr><tr><th scope="row">up 3%</th><td>$81.71</td><td class="dn">($94)</td><td class="dn">($98)</td></tr><tr><th scope="row">up 5%</th><td>$83.30</td><td class="dn">($128)</td><td class="dn">($131)</td></tr><tr><th scope="row">up 10%</th><td>$87.26</td><td class="dn">($157)</td><td class="dn">($158)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $0.80 costs about ($81). Target at $2.41 makes about $80.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## NVDA PUT: Best Available, Tactical
- Why: the chip export bill is due to become law around Jan 1. That news is already known, so some of it is priced in.
- Trend: $138.68, down 1.0% today and 15.6% under a falling 50 day ($164.22). RSI 46.2 at the last close.
- Contract: Jan 22 $140 put, mark $7.05, delta 0.50, IV 46.7%, 23 days, break even $132.95, 4.1% away.
- Liquidity: Spread 2.8%, open interest 2,228, volume today 104, volume to OI 0.05
- Entry: **NVDA** under $139 and still red after the Fed minutes.
- Stop: $3.53 on the contract, or **NVDA** back above $142.
- Plan: Jan 22 expiry, sell within about 3 to 5 trading days, or at a 50% gain ($10.58). No earnings before expiry. Time decay is 1.9% a day.

<aside class="oc" aria-label="NVDA contract detail"><div class="oc-title">NVDA $140 put, Jan 22, 23 days left, stock $138.68</div><div class="oc-facts"><div><span>Cost to buy</span><b>$705</b></div><div><span>Most you can lose</span><b>$705</b></div><div><span>Each $1 the stock moves</span><b>about $50</b></div><div><span>Breakeven at expiry</span><b>$132.95 (down 4.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$131.75</td><td class="up">$394</td><td class="up">$347</td></tr><tr><th scope="row">down 3%</th><td>$134.52</td><td class="up">$217</td><td class="up">$164</td></tr><tr><th scope="row">down 1%</th><td>$137.29</td><td class="up">$58</td><td class="up">$2</td></tr><tr><th scope="row">up 1%</th><td>$140.07</td><td class="dn">($81)</td><td class="dn">($139)</td></tr><tr><th scope="row">up 3%</th><td>$142.84</td><td class="dn">($201)</td><td class="dn">($259)</td></tr><tr><th scope="row">up 5%</th><td>$145.61</td><td class="dn">($303)</td><td class="dn">($359)</td></tr><tr><th scope="row">up 10%</th><td>$152.55</td><td class="dn">($489)</td><td class="dn">($534)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.53 costs about ($352). Target at $10.58 makes about $353.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## SPY PUT: Best Available, Tactical
- Why: the broad market version of the same Fed minutes trade. It has the tightest spread on the list.
- Trend: $735.75, down 0.1% today. It is only 0.2% under its 50 day ($737.41), so this is a weak trend pass. RSI 54.5.
- Contract: Feb 19 $740 put, mark $14.53, delta 0.50, IV 13.2%, 51 days, break even $725.47, 1.4% away.
- Liquidity: Spread 0.5%, open interest 10,824, volume today 205, volume to OI 0.02
- Entry: only after the minutes, if **SPY** is red and under $735.
- Stop: $7.26 on the contract, or **SPY** closing above $738.
- Plan: Feb 19 expiry, sell within about 3 to 5 trading days, or at a 50% gain ($21.79). An ETF, so no earnings.

<aside class="oc" aria-label="SPY contract detail"><div class="oc-title">SPY $740 put, Feb 19, 51 days left, stock $735.75</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,453</b></div><div><span>Most you can lose</span><b>$1,453</b></div><div><span>Each $1 the stock moves</span><b>about $50</b></div><div><span>Breakeven at expiry</span><b>$725.47 (down 1.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$698.96</td><td class="up">$2,508</td><td class="up">$2,504</td></tr><tr><th scope="row">down 3%</th><td>$713.68</td><td class="up">$1,343</td><td class="up">$1,320</td></tr><tr><th scope="row">down 1%</th><td>$728.39</td><td class="up">$382</td><td class="up">$345</td></tr><tr><th scope="row">up 1%</th><td>$743.11</td><td class="dn">($343)</td><td class="dn">($386)</td></tr><tr><th scope="row">up 3%</th><td>$757.82</td><td class="dn">($838)</td><td class="dn">($879)</td></tr><tr><th scope="row">up 5%</th><td>$772.54</td><td class="dn">($1,143)</td><td class="dn">($1,174)</td></tr><tr><th scope="row">up 10%</th><td>$809.33</td><td class="dn">($1,416)</td><td class="dn">($1,424)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $7.26 costs about ($727). Target at $21.79 makes about $726.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AMZN CALL: Best Available, Tactical, SPY caution zone
- Why: it has held near $274 for five sessions while tech fell. No dated catalyst, so this is strength only.
- Trend: $273.84, flat today, above a rising 50 day ($258.56) and its 200 day ($251.54). RSI 63.4.
- Contract: Jan 29 $270 call, mark $11.93, delta 0.60, IV 29.9%, 30 days, break even $281.93, 3.0% away.
- Liquidity: Spread 2.1%, open interest 2,092, volume today 103, volume to OI 0.05
- Entry: only after the minutes, if **AMZN** is above $274. Only 8 contracts were offered at the ask, so use a limit order.
- Stop: $5.96 on the contract, or **AMZN** under $271.90, Monday's low.
- Plan: Jan 29 expiry, sell within about 3 to 5 trading days, or at a 50% gain ($17.89). Reports around Feb 4, after expiry.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $270 call, Jan 29, 30 days left, stock $273.84</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,193</b></div><div><span>Most you can lose</span><b>$1,193</b></div><div><span>Each $1 the stock moves</span><b>about $60</b></div><div><span>Breakeven at expiry</span><b>$281.93 (up 3.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$260.15</td><td class="dn">($673)</td><td class="dn">($736)</td></tr><tr><th scope="row">down 3%</th><td>$265.62</td><td class="dn">($450)</td><td class="dn">($519)</td></tr><tr><th scope="row">down 1%</th><td>$271.10</td><td class="dn">($174)</td><td class="dn">($246)</td></tr><tr><th scope="row">up 1%</th><td>$276.58</td><td class="up">$153</td><td class="up">$83</td></tr><tr><th scope="row">up 3%</th><td>$282.06</td><td class="up">$527</td><td class="up">$462</td></tr><tr><th scope="row">up 5%</th><td>$287.53</td><td class="up">$943</td><td class="up">$885</td></tr><tr><th scope="row">up 10%</th><td>$301.22</td><td class="up">$2,120</td><td class="up">$2,082</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.96 costs about ($597). Target at $17.89 makes about $596.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Oil Drop Swing: ARMED
- No entries until it turns ON. Set alerts at these share prices. The $75.95 level for today is estimated from the 9.1% drop.
- **CZR**: trigger $29.85, stop $29.36
- **UPS**: trigger $116.00, stop $110.20
- **LYV**: trigger $195.15, stop $187.00
- **FDX**: trigger $316.07, stop $300.27
- **DAL**: trigger $85.65, stop $81.37. Reports Jan 12.
- If it turns ON, use shares. None of these five has an option contract that passes the gates.

## Gapped Past Entry
- None of the premarket candidates. **OKTA**, **PANW**, **ZS** and **CRWD** ran 5% to 7% without an entry, so do not chase.

## Rejected
- **IWM** Feb 19 $265 put: only 42 traded, the tactical gate is 100. Everything else passes. Mark $5.77, spread 1.0%, open interest 15,465, break even 2.2% away. Recheck after the minutes.
- **GOOGL** Feb 19 $290 put: 57 traded. It did break Tuesday's low of $284.55 and is $283.77. Spread 3.1%, open interest 8,701, break even 4.5% away.
- **NVDA** Feb 19 $140 put: break even 6.3% away, limit 5%. The January contract above is the better fit.
- **TSLA** Jan 22 $390 call: open interest 592, the gate is 2,000. Spread 2.1%, volume 110, break even 4.3% away.
- **PLTR** Feb 19 $210 call: break even 7.3% away, and the stock set a 52 week high today.
- **AMZN** Jan 22 $280 call from the premarket plan: only 6 traded. The Jan 29 $270 call replaces it.
- **AAPL** Feb 19 $345 put: 28 traded, no catalyst.
- **GLD** Feb 19 $325 put: 15 traded, and gold is up 0.4% today.
- **BAC** Feb 19 $47.50 put: 1 traded, spread 3.4%.
- **CRWD** Feb 19 $280 call: break even 9.3% away and up 5.3% today, so no chasing.
- **META** Feb 19 $720 call: break even 7.1% away and the stock is down 1.3%.

## Dropped for spread
- DIS Feb $135C 6.8%, V Feb $450C 5.5%, META Jan 22 $720C 5.1%, OKTA Feb $260C 8.9%, PANW Feb $530C 5.3%, ZS Feb $310C 10.1%, XLK Feb $170C 6.2%, XLE Feb $63P 6.9%, XOM Feb $160P 8.1%, CVX Feb $210P 6.6%

</div>
