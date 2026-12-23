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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-23</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 23, 2026
> Provisional plan on last night's closing chains. The 10:00 AM run confirms on live quotes.

## Market Gate
- SPY closed $728.70, 1.0% under its 200 day ($736.43). That is the caution zone: calls only on names above both their 50 day and 200 day, at half size.
- PCE inflation is due before the Christmas Eve half day. Do not enter ahead of the print.

## Today's Catalysts
- House passed the AI chip export control package 331 to 0 on Dec 21. Blackwell lands in the restricted tier and China threatened retaliation. Semis lead lower premarket.
- TSM is down 2.4% premarket on chipmaking tool export curbs.
- WTI jumped 3.1% Tuesday, and energy is giving it back overnight.

## Cleared Contracts
- No contract clears the Core tier today. The full list is under Best Available, all Tactical.

## Best Available

## AMZN CALL: Best Available, Tactical
- Why: no dated catalyst. Software and internet are the rotation bid while semis leak.
- Trend: $272.83, above a rising 50 day ($257.00) and 200 day ($250.29), RSI 63.
- Contract: Jan 15 $275 call, mark $7.18, delta 0.50, IV 27.2%, break even $282.18 (3.4% away).
- Liquidity: Spread 2.1%, open interest 77,865, volume today 9,257, volume to OI 0.12. Ask size was 1 at the close, recheck live.
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($10.77), stop at 50% down ($3.59). Half size, SPY caution zone.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $275 call, Jan 15, 23 days left, stock $272.83</div><div class="oc-facts"><div><span>Cost to buy</span><b>$718</b></div><div><span>Most you can lose</span><b>$718</b></div><div><span>Each $1 the stock moves</span><b>about $50</b></div><div><span>Breakeven at expiry</span><b>$282.18 (up 3.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$259.19</td><td class="dn">($492)</td><td class="dn">($545)</td></tr><tr><th scope="row">down 3%</th><td>$264.65</td><td class="dn">($346)</td><td class="dn">($412)</td></tr><tr><th scope="row">down 1%</th><td>$270.10</td><td class="dn">($143)</td><td class="dn">($219)</td></tr><tr><th scope="row">up 1%</th><td>$275.56</td><td class="up">$121</td><td class="up">$41</td></tr><tr><th scope="row">up 3%</th><td>$281.01</td><td class="up">$445</td><td class="up">$367</td></tr><tr><th scope="row">up 5%</th><td>$286.47</td><td class="up">$824</td><td class="up">$753</td></tr><tr><th scope="row">up 10%</th><td>$300.11</td><td class="up">$1,958</td><td class="up">$1,915</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.59 costs about ($359). Target at $10.77 makes about $359.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AVGO CALL: Best Available, Tactical
- Why: the export bill is a headwind here, so this is trend only. Premarket down 1.3%.
- Trend: $388.94, above a rising 50 day ($336.22) and 200 day ($368.81), RSI 64.
- Contract: Jan 15 $390 call, mark $16.95, delta 0.48, IV 50.0%, break even $406.95 (4.6% away, 6.0% from the premarket price).
- Liquidity: Spread 1.2%, open interest 11,354, volume today 756, volume to OI 0.07. Bid and ask size 1 at the close.
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($25.43), stop at 50% down ($8.48). Drop it if the premarket gap holds, since break even then fails.

<aside class="oc" aria-label="AVGO contract detail"><div class="oc-title">AVGO $390 call, Jan 15, 23 days left, stock $388.94</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,695</b></div><div><span>Most you can lose</span><b>$1,695</b></div><div><span>Each $1 the stock moves</span><b>about $48</b></div><div><span>Breakeven at expiry</span><b>$406.95 (up 4.6%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$369.49</td><td class="dn">($869)</td><td class="dn">($1,010)</td></tr><tr><th scope="row">down 3%</th><td>$377.27</td><td class="dn">($581)</td><td class="dn">($736)</td></tr><tr><th scope="row">down 1%</th><td>$385.05</td><td class="dn">($234)</td><td class="dn">($399)</td></tr><tr><th scope="row">up 1%</th><td>$392.83</td><td class="up">$170</td><td class="up">$3</td></tr><tr><th scope="row">up 3%</th><td>$400.61</td><td class="up">$631</td><td class="up">$467</td></tr><tr><th scope="row">up 5%</th><td>$408.39</td><td class="up">$1,146</td><td class="up">$989</td></tr><tr><th scope="row">up 10%</th><td>$427.83</td><td class="up">$2,632</td><td class="up">$2,510</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $8.48 costs about ($847). Target at $25.43 makes about $848.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- No third call passes. META is the closest, blocked by a flat 50 day. VST, CRWD and NFLX have falling 50 days, ORCL and NFLX are under their 200 day.

## Puts, Tactical
- The backtest shows trend puts lose on average. Keep them small and short.

## NVDA PUT: Best Available, Tactical
- Why: the export bill puts Blackwell in the restricted tier (passed Dec 21, waiting on Trump's signature). China threatened retaliation.
- Trend: $134.93, below a falling 50 day ($170.55), RSI 43.
- Contract: Jan 15 $135 put, mark $6.78, delta 0.47, IV 50.4%, break even $128.22 (5.0% away).
- Liquidity: Spread 0.7%, open interest 55,152, volume today 6,807, volume to OI 0.12.
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($10.17), stop at 50% down ($3.39). A signing veto or delay is the risk.

<aside class="oc" aria-label="NVDA contract detail"><div class="oc-title">NVDA $135 put, Jan 15, 23 days left, stock $134.93</div><div class="oc-facts"><div><span>Cost to buy</span><b>$678</b></div><div><span>Most you can lose</span><b>$678</b></div><div><span>Each $1 the stock moves</span><b>about $47</b></div><div><span>Breakeven at expiry</span><b>$128.22 (down 5.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$128.18</td><td class="up">$356</td><td class="up">$302</td></tr><tr><th scope="row">down 3%</th><td>$130.88</td><td class="up">$195</td><td class="up">$137</td></tr><tr><th scope="row">down 1%</th><td>$133.58</td><td class="up">$51</td><td class="dn">($10)</td></tr><tr><th scope="row">up 1%</th><td>$136.28</td><td class="dn">($76)</td><td class="dn">($137)</td></tr><tr><th scope="row">up 3%</th><td>$138.98</td><td class="dn">($185)</td><td class="dn">($246)</td></tr><tr><th scope="row">up 5%</th><td>$141.68</td><td class="dn">($279)</td><td class="dn">($338)</td></tr><tr><th scope="row">up 10%</th><td>$148.42</td><td class="dn">($454)</td><td class="dn">($501)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.39 costs about ($339). Target at $10.17 makes about $339.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AAPL PUT: Best Available, Tactical
- Why: no dated catalyst. Ranked on liquidity and the trend board.
- Trend: $341.54, below its 50 day ($345.61), RSI 50.
- Contract: Jan 15 $340 put, mark $6.15, delta 0.42, IV 21.7%, break even $333.85 (2.3% away).
- Liquidity: Spread 1.6%, open interest 26,025, volume today 1,834, volume to OI 0.07.
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($9.23), stop at 50% down ($3.08).

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $340 put, Jan 15, 23 days left, stock $341.54</div><div class="oc-facts"><div><span>Cost to buy</span><b>$615</b></div><div><span>Most you can lose</span><b>$615</b></div><div><span>Each $1 the stock moves</span><b>about $42</b></div><div><span>Breakeven at expiry</span><b>$333.85 (down 2.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$324.46</td><td class="up">$1,050</td><td class="up">$1,018</td></tr><tr><th scope="row">down 3%</th><td>$331.29</td><td class="up">$551</td><td class="up">$501</td></tr><tr><th scope="row">down 1%</th><td>$338.12</td><td class="up">$148</td><td class="up">$89</td></tr><tr><th scope="row">up 1%</th><td>$344.96</td><td class="dn">($151)</td><td class="dn">($210)</td></tr><tr><th scope="row">up 3%</th><td>$351.79</td><td class="dn">($354)</td><td class="dn">($403)</td></tr><tr><th scope="row">up 5%</th><td>$358.62</td><td class="dn">($480)</td><td class="dn">($515)</td></tr><tr><th scope="row">up 10%</th><td>$375.69</td><td class="dn">($597)</td><td class="dn">($605)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.08 costs about ($307). Target at $9.23 makes about $308.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## FSLR PUT: Best Available, Tactical
- Why: no dated catalyst. Weak tape, under its 50 day.
- Trend: $152.35, below a falling 50 day ($163.25), RSI 50.
- Contract: Jan 15 $155 put, mark $8.18, delta 0.51, IV 46.4%, break even $146.82 (3.6% away).
- Liquidity: Spread 1.8%, open interest 2,011, volume today 134, volume to OI 0.07.
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($12.27), stop at 50% down ($4.09).

<aside class="oc" aria-label="FSLR contract detail"><div class="oc-title">FSLR $155 put, Jan 15, 23 days left, stock $152.35</div><div class="oc-facts"><div><span>Cost to buy</span><b>$818</b></div><div><span>Most you can lose</span><b>$818</b></div><div><span>Each $1 the stock moves</span><b>about $51</b></div><div><span>Breakeven at expiry</span><b>$146.82 (down 3.6%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$144.73</td><td class="up">$457</td><td class="up">$410</td></tr><tr><th scope="row">down 3%</th><td>$147.78</td><td class="up">$253</td><td class="up">$199</td></tr><tr><th scope="row">down 1%</th><td>$150.83</td><td class="up">$69</td><td class="up">$10</td></tr><tr><th scope="row">up 1%</th><td>$153.87</td><td class="dn">($92)</td><td class="dn">($154)</td></tr><tr><th scope="row">up 3%</th><td>$156.92</td><td class="dn">($233)</td><td class="dn">($295)</td></tr><tr><th scope="row">up 5%</th><td>$159.97</td><td class="dn">($352)</td><td class="dn">($413)</td></tr><tr><th scope="row">up 10%</th><td>$167.59</td><td class="dn">($570)</td><td class="dn">($620)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.09 costs about ($409). Target at $12.27 makes about $409.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Dropped for spread
- TSM Feb 19 $350P 8.8%, AMD Feb 19 $470P 4.1%, AVGO Feb 19 $390C 3.4%

## Rejected, and why
- AMZN Feb 19 $270 call (Core): break even $288.43 sits above the 52 week high ($287.20), and delta 0.58.
- AVGO Feb 19 $390 call (Core): IV 48.5%, volume 480, break even 7.5% away.
- NVDA Feb 19 $135 put: break even 7.5% away.
- VST, CRWD: 50 day falling. ORCL, NFLX: under the 200 day.
- XOM put: closed back above the strike, no clean catalyst.

Semis are being sold on a dated policy event while software holds up. A Trump veto or a soft PCE print would flip semis higher and void the puts.

</div>
