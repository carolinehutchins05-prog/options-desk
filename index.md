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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-30</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 30, 2026
> Provisional plan on Dec 29 closing marks. The 10:00 AM run confirms on live quotes.

## Today's Catalysts
- Fed minutes at 2:00 PM. The 10 year yield is 5.08% and markets price 85% odds of a January hike. Chicago PMI is at 9:45 AM.
- Google told the SEC it was hacked over Christmas and that code behind two Gemini models was copied. **GOOGL** fell 1.6% Tuesday and is flat premarket.
- Cybersecurity is jumping on that news. **OKTA**, **CRWD**, **PANW**, **ZS** and **NET** are up about 3% to 4% premarket.
- Tuesday's $6.5 million of **IWM** Jan 29 $255 puts is confirmed as new positions, 97% bought at the ask. It could be a hedge.
- **SPY** closed at 736.27, 0.2% under its 200 day of 737.77. That is the SPY caution zone: calls at half size, and only on stocks above both their 50 day and 200 day.
- **SPY** is 737.16 premarket, still just under the line. Markets close Friday.

## Best Available
- Nothing clears every Core gate. Two calls and three puts pass the Tactical numbers on closing marks.
- **IWM** and **TLT** are the same bet on higher yields. Pick one.
- Do not enter either before the Fed minutes at 2:00 PM. Trade the reaction, not the guess.

## Call Candidates
## AMZN CALL: Best Available, Tactical, SPY caution zone
- Why: it has held near $274 for four sessions while tech fell. No dated catalyst, so this is strength only.
- Trend: 273.99 vs 50 day 258.56 rising and 200 day 251.54, RSI 63.4. Premarket 274.80.
- Contract: Jan 22 $280 call, mark $5.20, delta 0.42, IV 25.8%, 23 days, break even $285.20, up 4.1%.
- Liquidity: Spread 3.8%, open interest 2,634, volume 181 on Dec 29, volume to OI 0.07
- Plan: Jan 22 expiry, sell within about 3 to 5 trading days, or at +50% ($7.80), stop at 50% down ($2.60). Reports around Feb 4, after expiry.
- Weak spot: the spread is close to the 4% limit and time decay is 3.1% a day. Void under $271.90, Monday's low.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $280 call, Jan 22, 23 days left, stock $273.99</div><div class="oc-facts"><div><span>Cost to buy</span><b>$520</b></div><div><span>Most you can lose</span><b>$520</b></div><div><span>Each $1 the stock moves</span><b>about $42</b></div><div><span>Breakeven at expiry</span><b>$285.20 (up 4.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$260.29</td><td class="dn">($384)</td><td class="dn">($423)</td></tr><tr><th scope="row">down 3%</th><td>$265.77</td><td class="dn">($278)</td><td class="dn">($331)</td></tr><tr><th scope="row">down 1%</th><td>$271.25</td><td class="dn">($119)</td><td class="dn">($186)</td></tr><tr><th scope="row">up 1%</th><td>$276.73</td><td class="up">$100</td><td class="up">$25</td></tr><tr><th scope="row">up 3%</th><td>$282.21</td><td class="up">$383</td><td class="up">$306</td></tr><tr><th scope="row">up 5%</th><td>$287.69</td><td class="up">$728</td><td class="up">$655</td></tr><tr><th scope="row">up 10%</th><td>$301.39</td><td class="up">$1,811</td><td class="up">$1,764</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $2.60 costs about ($260). Target at $7.80 makes about $260.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## DIS CALL: Best Available, Tactical, SPY caution zone
- Why: it is holding just under its high after a strong December. No dated catalyst found.
- Trend: 135.50 vs 50 day 122.80 rising and 200 day 107.31, RSI 67.2, near the limit of 70. Premarket 135.11.
- Contract: Feb 19 $135 call, mark $6.65, delta 0.56, IV 29.6%, 51 days, break even $141.65, up 4.5%.
- Liquidity: Spread 3.0%, open interest 3,302, volume 121 on Dec 29, volume to OI 0.04
- Plan: Feb 19 expiry, sell within about 3 to 5 trading days, or at +50% ($9.98), stop at 50% down ($3.33). Reports around Feb 1, sell before it.
- Weak spot: it fails two timing checks. The 52 week high of $136.64 was set Dec 24, only three sessions ago, and the break even sits above it. Watch only today.

<aside class="oc" aria-label="DIS contract detail"><div class="oc-title">DIS $135 call, Feb 19, 51 days left, stock $135.50</div><div class="oc-facts"><div><span>Cost to buy</span><b>$665</b></div><div><span>Most you can lose</span><b>$665</b></div><div><span>Each $1 the stock moves</span><b>about $56</b></div><div><span>Breakeven at expiry</span><b>$141.65 (up 4.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$128.72</td><td class="dn">($321)</td><td class="dn">($345)</td></tr><tr><th scope="row">down 3%</th><td>$131.44</td><td class="dn">($210)</td><td class="dn">($236)</td></tr><tr><th scope="row">down 1%</th><td>$134.15</td><td class="dn">($79)</td><td class="dn">($106)</td></tr><tr><th scope="row">up 1%</th><td>$136.85</td><td class="up">$71</td><td class="up">$44</td></tr><tr><th scope="row">up 3%</th><td>$139.56</td><td class="up">$240</td><td class="up">$213</td></tr><tr><th scope="row">up 5%</th><td>$142.28</td><td class="up">$427</td><td class="up">$401</td></tr><tr><th scope="row">up 10%</th><td>$149.05</td><td class="up">$958</td><td class="up">$937</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.33 costs about ($332). Target at $9.98 makes about $333.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Why there is no third call
- **QQQ** tops the options board, but it is under its 200 day (674.72 vs 689.36), so the caution zone blocks it.
- **PLTR** Jan 22 $210 call: spread 3.0%, but open interest is 1,261 against 2,000. The $205 call has a 4.6% spread.
- **CVX** Feb 19 $220 call: break even 5.3% away, limit 5%. Oil is also falling this morning.

## Put Candidates
- Tested trend puts lose on average, so keep these small and short.

## IWM PUT: Best Available, Tactical
- Why: small caps are sensitive to rates, and the Fed minutes land at 2:00 PM. The new $255 put position leans the same way.
- Trend: 266.58 vs 50 day 272.12 falling, RSI 47.2. Premarket 266.90.
- Contract: Feb 19 $265 put, mark $5.29, delta 0.41, IV 17.4%, 51 days, break even $259.71, down 2.6%.
- Liquidity: Spread 1.3%, open interest 15,465, volume 1,452 on Dec 29, volume to OI 0.09
- Plan: enter only after the minutes, if **IWM** is red. Feb 19 expiry, sell within about 3 to 5 trading days, or at +50% ($7.93), stop at 50% down ($2.64). An ETF, so no earnings.
- Void above $268.88, the Dec 24 high.

<aside class="oc" aria-label="IWM contract detail"><div class="oc-title">IWM $265 put, Feb 19, 51 days left, stock $266.58</div><div class="oc-facts"><div><span>Cost to buy</span><b>$529</b></div><div><span>Most you can lose</span><b>$529</b></div><div><span>Each $1 the stock moves</span><b>about $41</b></div><div><span>Breakeven at expiry</span><b>$259.71 (down 2.6%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$253.25</td><td class="up">$760</td><td class="up">$747</td></tr><tr><th scope="row">down 3%</th><td>$258.58</td><td class="up">$403</td><td class="up">$385</td></tr><tr><th scope="row">down 1%</th><td>$263.91</td><td class="up">$114</td><td class="up">$93</td></tr><tr><th scope="row">up 1%</th><td>$269.25</td><td class="dn">($108)</td><td class="dn">($129)</td></tr><tr><th scope="row">up 3%</th><td>$274.58</td><td class="dn">($268)</td><td class="dn">($287)</td></tr><tr><th scope="row">up 5%</th><td>$279.91</td><td class="dn">($375)</td><td class="dn">($391)</td></tr><tr><th scope="row">up 10%</th><td>$293.24</td><td class="dn">($497)</td><td class="dn">($503)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $2.64 costs about ($265). Target at $7.93 makes about $264.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## TLT PUT: Best Available, Tactical
- Why: a direct bet on higher yields if the minutes read hawkish. TLT is the long Treasury bond fund.
- Trend: 79.45 vs 50 day 80.84, RSI 38.3. Premarket 79.01, down 0.6%.
- Contract: Feb 19 $80 put, mark $1.56, delta 0.52, IV 12.6%, 51 days, break even $78.44, down 1.3%.
- Liquidity: Spread 3.2%, open interest 37,146, volume 994 on Dec 29, volume to OI 0.03
- Plan: enter only after the minutes, if **TLT** is still falling. Feb 19 expiry, sell within about 3 to 5 trading days, or at +50% ($2.34), stop at 50% down ($0.78).
- Weak spot: it is already lower premarket, so the contract should open above $1.56. Void above $80.00.

<aside class="oc" aria-label="TLT contract detail"><div class="oc-title">TLT $80 put, Feb 19, 51 days left, stock $79.45</div><div class="oc-facts"><div><span>Cost to buy</span><b>$156</b></div><div><span>Most you can lose</span><b>$156</b></div><div><span>Each $1 the stock moves</span><b>about $52</b></div><div><span>Breakeven at expiry</span><b>$78.44 (down 1.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$75.48</td><td class="up">$277</td><td class="up">$277</td></tr><tr><th scope="row">down 3%</th><td>$77.07</td><td class="up">$148</td><td class="up">$146</td></tr><tr><th scope="row">down 1%</th><td>$78.66</td><td class="up">$42</td><td class="up">$39</td></tr><tr><th scope="row">up 1%</th><td>$80.24</td><td class="dn">($38)</td><td class="dn">($42)</td></tr><tr><th scope="row">up 3%</th><td>$81.83</td><td class="dn">($92)</td><td class="dn">($96)</td></tr><tr><th scope="row">up 5%</th><td>$83.42</td><td class="dn">($124)</td><td class="dn">($128)</td></tr><tr><th scope="row">up 10%</th><td>$87.40</td><td class="dn">($153)</td><td class="dn">($153)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $0.78 costs about ($78). Target at $2.34 makes about $78.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## GOOGL PUT: Best Available, Tactical
- Why: the Gemini code theft, the only stock specific catalyst on this list.
- Trend: 285.55 vs 50 day 290.34 falling, RSI 50.0. Premarket 285.80.
- Contract: Feb 19 $290 put, mark $18.08, delta 0.50, IV 39.1%, 51 days, break even $271.92, down 4.8%.
- Liquidity: Spread 2.5%, open interest 8,701, volume 130 on Dec 29, volume to OI 0.01
- Plan: Feb 19 expiry, sell within about 3 to 5 trading days, or at +50% ($27.12), stop at 50% down ($9.04). Reports around Feb 3, sell before it.
- Weak spot: the news is a day old and the stock is not falling further. Only valid under Tuesday's low of $284.55. Void above $290.40.

<aside class="oc" aria-label="GOOGL contract detail"><div class="oc-title">GOOGL $290 put, Feb 19, 51 days left, stock $285.55</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,808</b></div><div><span>Most you can lose</span><b>$1,808</b></div><div><span>Each $1 the stock moves</span><b>about $50</b></div><div><span>Breakeven at expiry</span><b>$271.92 (down 4.8%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$271.27</td><td class="up">$797</td><td class="up">$747</td></tr><tr><th scope="row">down 3%</th><td>$276.98</td><td class="up">$449</td><td class="up">$393</td></tr><tr><th scope="row">down 1%</th><td>$282.69</td><td class="up">$132</td><td class="up">$73</td></tr><tr><th scope="row">up 1%</th><td>$288.41</td><td class="dn">($153)</td><td class="dn">($214)</td></tr><tr><th scope="row">up 3%</th><td>$294.12</td><td class="dn">($407)</td><td class="dn">($468)</td></tr><tr><th scope="row">up 5%</th><td>$299.83</td><td class="dn">($631)</td><td class="dn">($692)</td></tr><tr><th scope="row">up 10%</th><td>$314.11</td><td class="dn">($1,070)</td><td class="dn">($1,125)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $9.04 costs about ($904). Target at $27.12 makes about $904.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Recheck at 10:00 AM
- **BAC** Feb 19 $47.50 put: $199 a contract, spread 1.5%, open interest 7,111, volume 445, break even 3.6% away. No fresh catalyst. Reports Jan 15, sell before it.
- **NVDA** Feb 19 $150 put: spread 1.6%, open interest 42,687, break even 3.9% away. The chip bill is due to become law around Jan 1, but the stock is up 0.5% premarket.
- **AMZN** Feb 19 $270 call: break even 5.1% away, limit 5%. Spread 1.7%, open interest 18,613.
- **SPY** back above 737.77 lifts the half size rule only on a close, not on a morning tick.

## Rejected, and why
- **CRWD** Feb 19 $270 call: break even 9.9% away, spread 5.5%. It is also up 3.4% premarket, so no chasing.
- **OKTA** Feb 19 $250 call: IV 60.3%, open interest 650, break even 11.1% away.
- **PANW** and **FTNT** calls: RSI 73 and 75, limit 70. **PANW** also set a 52 week high Tuesday.
- **NET** call: 52 week high set Tuesday.
- **META** Jan 22 $720 call: spread 4.7%, open interest 725.
- **GLD** Feb 19 $325 put: passes the numbers, but it is the same yield bet as **TLT** at seven times the cost.
- **UBER** Feb 19 $60 put: passes at a 3.8% spread, but no catalyst, and RSI 34.7 means it has already fallen hard.
- **XOM** call: under its 50 day.

## Dropped for spread
- SBUX Feb $110C 20.8%, GM Feb $90C 13.1%, MRNA Feb $250C 7.7%, BA Feb $160P 4.4%

The 2:00 PM Fed minutes decide the day. Hawkish minutes help the **IWM** and **TLT** puts, soft minutes end both.

</div>
