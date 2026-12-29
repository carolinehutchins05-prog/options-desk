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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-29</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 29, 2026
> Provisional plan on Dec 28 closing marks. The 10:00 AM run confirms on live quotes.

## Today's Catalysts
- Chip export bill: due to become law unsigned around Jan 1. **AMD** is down 0.9% and **MU** down 0.7% premarket, but **NVDA** is up 0.2%.
- **COIN** confirmed a loss of about $86 million in a Christmas Day hack.
- **IONQ** joins the S&P MidCap 400 on Jan 4 and is up 8.9% premarket.
- A $25.3 million bet was opened on **RCL** Mar 19 $290 puts. It could be a hedge on stock.
- Chicago PMI is listed for 9:45 AM and consumer confidence for 10:00 AM. Fed minutes are Wednesday at 2 PM. Markets close Friday.
- **SPY** closed at 738.58, just above its 200 day of 737.40, so calls are allowed. It is flat premarket. Under 737.40 the half size caution zone applies.

## Best Available
- Nothing clears every Core gate.
- One call and three puts pass the Tactical numbers on closing marks.
- The three puts are one bet on big tech falling. Pick one at most.

## Call Candidates
## PLTR CALL: Best Available, Tactical
- Why: it has held above $200 since a jump on Dec 18. This is strength only, with no dated catalyst.
- Trend: 206.82 vs 50 day 180.71, flat to slightly rising, RSI 67.2, close to the limit of 70. Premarket 206.64.
- Contract: Jan 22 $205 call, mark $10.25, delta 0.56, IV 43.0%, 24 days, break even $215.25, up 4.1%.
- Liquidity: Spread 3.9%, open interest 3,132, volume 215 on Dec 28, volume to OI 0.07
- Plan: Jan 22 expiry, sell within about 3 to 5 trading days, or at +50% ($15.38), stop at 50% down ($5.13). Reports around Feb 1, after expiry.
- Weak spot: the break even sits above the 52 week high of $212.94, so it fails that check. The spread is also right at the 4% limit.

<aside class="oc" aria-label="PLTR contract detail"><div class="oc-title">PLTR $205 call, Jan 22, 24 days left, stock $206.82</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,025</b></div><div><span>Most you can lose</span><b>$1,025</b></div><div><span>Each $1 the stock moves</span><b>about $56</b></div><div><span>Breakeven at expiry</span><b>$215.25 (up 4.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$196.48</td><td class="dn">($506)</td><td class="dn">($581)</td></tr><tr><th scope="row">down 3%</th><td>$200.62</td><td class="dn">($335)</td><td class="dn">($416)</td></tr><tr><th scope="row">down 1%</th><td>$204.75</td><td class="dn">($133)</td><td class="dn">($217)</td></tr><tr><th scope="row">up 1%</th><td>$208.89</td><td class="up">$100</td><td class="up">$16</td></tr><tr><th scope="row">up 3%</th><td>$213.02</td><td class="up">$362</td><td class="up">$281</td></tr><tr><th scope="row">up 5%</th><td>$217.16</td><td class="up">$652</td><td class="up">$576</td></tr><tr><th scope="row">up 10%</th><td>$227.50</td><td class="up">$1,474</td><td class="up">$1,417</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.13 costs about ($512). Target at $15.38 makes about $513.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Why there are not three calls
- **AMZN** Feb 19 $270 call: closest miss. Break even is 5.1% away, limit 5%. Spread 1.9%, open interest 18,678.
- **AMZN** Jan 22 $280 call: spread 5.6% and delta just under 0.40.
- **BRK.B** Feb 19 $590 call: spread was 3.4% in the 3:37 PM snapshot, then 6.7% at the close. Recheck at 10:00 AM.
- **SPY** and **QQQ** Feb 19 calls pass on price and liquidity, but both 50 day averages are falling and this plan does not use ETFs.

## Put Candidates
- Tested trend puts lose on average, so keep these small and short.

## NVDA PUT: Best Available, Tactical
- Why: the chip export bill bans Blackwell sales to China and is due to become law around Jan 1.
- Trend: 141.85 vs 50 day 165.70 falling, RSI 47.4. Premarket 142.17.
- Contract: Feb 19 $150 put, mark $14.43, delta 0.57, IV 47.9%, 52 days, break even $135.57, down 4.4%.
- Liquidity: Spread 1.7%, open interest 42,633, volume 433 on Dec 28, volume to OI 0.01
- Plan: Feb 19 expiry, sell within about 3 to 5 trading days, or at +50% ($21.65), stop at 50% down ($7.22). Reports around Feb 24, after expiry. Only valid if **NVDA** falls back under $142 after the open.

<aside class="oc" aria-label="NVDA contract detail"><div class="oc-title">NVDA $150 put, Feb 19, 52 days left, stock $141.85</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,443</b></div><div><span>Most you can lose</span><b>$1,443</b></div><div><span>Each $1 the stock moves</span><b>about $57</b></div><div><span>Breakeven at expiry</span><b>$135.57 (down 4.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$134.76</td><td class="up">$440</td><td class="up">$411</td></tr><tr><th scope="row">down 3%</th><td>$137.59</td><td class="up">$251</td><td class="up">$220</td></tr><tr><th scope="row">down 1%</th><td>$140.43</td><td class="up">$75</td><td class="up">$41</td></tr><tr><th scope="row">up 1%</th><td>$143.27</td><td class="dn">($89)</td><td class="dn">($125)</td></tr><tr><th scope="row">up 3%</th><td>$146.11</td><td class="dn">($240)</td><td class="dn">($278)</td></tr><tr><th scope="row">up 5%</th><td>$148.94</td><td class="dn">($379)</td><td class="dn">($418)</td></tr><tr><th scope="row">up 10%</th><td>$156.03</td><td class="dn">($674)</td><td class="dn">($713)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $7.22 costs about ($721). Target at $21.65 makes about $722.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## MSFT PUT: Best Available, Tactical
- Why: AI spending doubts after the report that OpenAI missed its fourth quarter targets. That news is a day old.
- Trend: 463.73 vs 50 day 494.14 falling, RSI 48.4. Premarket 465.24, against the trade.
- Contract: Feb 19 $470 put, mark $27.08, delta 0.49, IV 37.1%, 52 days, break even $442.92, down 4.5%.
- Liquidity: Spread 3.1%, open interest 3,736, volume 174 on Dec 28, volume to OI 0.05
- Plan: Feb 19 expiry, sell within about 3 to 5 trading days, or at +50% ($40.62), stop at 50% down ($13.54). Reports around Jan 27, sell long before it. Only valid if **MSFT** turns red after the open.

<aside class="oc" aria-label="MSFT contract detail"><div class="oc-title">MSFT $470 put, Feb 19, 52 days left, stock $463.73</div><div class="oc-facts"><div><span>Cost to buy</span><b>$2,708</b></div><div><span>Most you can lose</span><b>$2,708</b></div><div><span>Each $1 the stock moves</span><b>about $49</b></div><div><span>Breakeven at expiry</span><b>$442.92 (down 4.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$440.54</td><td class="up">$1,302</td><td class="up">$1,228</td></tr><tr><th scope="row">down 3%</th><td>$449.82</td><td class="up">$731</td><td class="up">$650</td></tr><tr><th scope="row">down 1%</th><td>$459.09</td><td class="up">$216</td><td class="up">$129</td></tr><tr><th scope="row">up 1%</th><td>$468.37</td><td class="dn">($245)</td><td class="dn">($335)</td></tr><tr><th scope="row">up 3%</th><td>$477.64</td><td class="dn">($651)</td><td class="dn">($742)</td></tr><tr><th scope="row">up 5%</th><td>$486.92</td><td class="dn">($1,006)</td><td class="dn">($1,095)</td></tr><tr><th scope="row">up 10%</th><td>$510.10</td><td class="dn">($1,686)</td><td class="dn">($1,765)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $13.54 costs about ($1,354). Target at $40.62 makes about $1,354.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AAPL PUT: Best Available, Tactical
- Why: it lost its 50 day on Monday. No dated catalyst, so this is the weakest reason of the three.
- Trend: 343.76 vs 50 day 345.72, which is flat, RSI 50.3. Premarket 344.27.
- Contract: Feb 19 $350 put, mark $15.45, delta 0.53, IV 25.9%, 52 days, break even $334.55, down 2.7%.
- Liquidity: Spread 1.9%, open interest 6,914, volume 285 on Dec 28, volume to OI 0.04
- Plan: Feb 19 expiry, sell within about 3 to 5 trading days, or at +50% ($23.18), stop at 50% down ($7.73). Reports around Jan 28, sell long before it. Void if **AAPL** is back above $345.72.

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $350 put, Feb 19, 52 days left, stock $343.76</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,545</b></div><div><span>Most you can lose</span><b>$1,545</b></div><div><span>Each $1 the stock moves</span><b>about $53</b></div><div><span>Breakeven at expiry</span><b>$334.55 (down 2.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$326.57</td><td class="up">$1,082</td><td class="up">$1,054</td></tr><tr><th scope="row">down 3%</th><td>$333.45</td><td class="up">$604</td><td class="up">$568</td></tr><tr><th scope="row">down 1%</th><td>$340.32</td><td class="up">$180</td><td class="up">$139</td></tr><tr><th scope="row">up 1%</th><td>$347.20</td><td class="dn">($187)</td><td class="dn">($231)</td></tr><tr><th scope="row">up 3%</th><td>$354.07</td><td class="dn">($496)</td><td class="dn">($542)</td></tr><tr><th scope="row">up 5%</th><td>$360.95</td><td class="dn">($751)</td><td class="dn">($795)</td></tr><tr><th scope="row">up 10%</th><td>$378.14</td><td class="dn">($1,183)</td><td class="dn">($1,217)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $7.73 costs about ($772). Target at $23.18 makes about $773.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Recheck at 10:00 AM
- **BAC** Feb 19 $47.50 put: $199 a contract. Break even 3.6% away, open interest 6,926, volume 623.
- Its spread was 1.5% in the 3:37 PM snapshot, then 5.0% at the close. It needs 4% or less live. Reports Jan 15, sell before it.

## Rejected, and why
- **CRWD** call: break even 8.7% away. **AVGO** call: break even 7.4% away.
- **RCL** Feb 19 $300 put: open interest 45. The large bet is in March, not this expiry.
- **COIN** put: IV about 74%. **AMD** put: IV about 65%. **MRVL** put: IV 62%.
- **LRCX**, **AMAT** calls: both sit well under a falling 50 day.
- **SHOP** call: 52 week high on Dec 24, within the last 3 sessions.
- **TSLA** calls: every liquid strike needs more than 5% to break even.
- **IONQ** call: already up 8.9% premarket, so not priced. No chasing.

## Dropped for spread
- LNG Feb $320C 27.3%, DLTR Feb $155C 18.8%, CRWD Feb $260C 7.8%, BA Feb $165P 6.5%, MRVL Feb $160P 5.6%, MU Feb $740P 5.4%

The tape is flat and holiday thin, with chips the soft spot and energy the firm one. **SPY** under 737.40 weakens the call side. **NVDA** holding above $142 breaks the best put idea.

</div>
