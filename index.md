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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-28</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 28, 2026
Provisional plan on Dec 24 closing marks. The 10:00 AM run confirms on live quotes.

## Today's Catalysts
- Chip export bill: due to become law unsigned around Jan 1. It bans NVDA Blackwell sales to China. NVDA is down 1.8% premarket, MU down 2.9%.
- AI spending: the Financial Times says OpenAI missed its fourth quarter targets. ORCL is down 2.9%.
- US strike on Cuba: LMT up 0.9%, defense firm. XOM up 0.7% on Gulf tanker attacks.
- SPY closed at 740.23, above its 200 day, so calls are allowed. Two sources put that average at 732.85 and 737.04.
- SPY is 736.20 premarket, between the two. Treat calls as SPY caution zone, half size, if it opens under 737.
- Fed minutes Wednesday 2 PM. Markets closed Friday, thin volume all week.

## Best Available
- No contract cleared every Core gate. Feb 19 at the money break evens sit 4% to 8% out, over the 3% limit.
- All six below pass the Tactical gates on closing marks. AAPL closed two cents under its 50 day.
- The premarket gap changes several of them, so read each condition.

## AAPL CALL: Best Available, Tactical
- Why: green premarket while chips and AI names sell off. This is relative strength, no dated catalyst.
- Trend: 345.67 vs 50 day 345.69, flat to rising, RSI 51.6. Premarket 346.06 is back above it.
- Contract: Feb 19 $345 call, mark $15.23, delta 0.55, IV 25.4%, 53 days, break even $360.23, up 4.2%, just under the 52 week high of $360.83.
- Liquidity: Spread 1.6%, open interest 4,382, volume 369 on Dec 24, volume to OI 0.08
- Plan: Feb 19 expiry, sell within about 3 to 5 trading days, or at +50% ($22.85), stop at 50% down ($7.62). Reports around Jan 28, sell long before it.
- Condition: only valid if AAPL holds above $345.70 after the open.

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $345 call, Feb 19, 53 days left, stock $345.67</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,523</b></div><div><span>Most you can lose</span><b>$1,523</b></div><div><span>Each $1 the stock moves</span><b>about $55</b></div><div><span>Breakeven at expiry</span><b>$360.23 (up 4.2%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$328.39</td><td class="dn">($792)</td><td class="dn">($844)</td></tr><tr><th scope="row">down 3%</th><td>$335.30</td><td class="dn">($523)</td><td class="dn">($581)</td></tr><tr><th scope="row">down 1%</th><td>$342.21</td><td class="dn">($198)</td><td class="dn">($259)</td></tr><tr><th scope="row">up 1%</th><td>$349.13</td><td class="up">$182</td><td class="up">$120</td></tr><tr><th scope="row">up 3%</th><td>$356.04</td><td class="up">$615</td><td class="up">$555</td></tr><tr><th scope="row">up 5%</th><td>$362.95</td><td class="up">$1,098</td><td class="up">$1,041</td></tr><tr><th scope="row">up 10%</th><td>$380.24</td><td class="up">$2,480</td><td class="up">$2,435</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $7.62 costs about ($761). Target at $22.85 makes about $762.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AMZN CALL: Best Available, Tactical
- Why: strongest megacap trend outside chips. No dated catalyst this week.
- Trend: 274.21 vs 50 day 257.70 rising, RSI 58.7. Premarket 272.25.
- Contract: Jan 22 $280 call, mark $5.85, delta 0.42, IV 25.9%, 25 days, break even $285.85, up 4.2%, under the 52 week high of $287.20.
- Liquidity: Spread 3.4%, open interest 2,084, volume 936 on Dec 24, volume to OI 0.45
- Plan: Jan 22 expiry, sell within about 3 to 5 trading days, or at +50% ($8.78), stop at 50% down ($2.93). Reports around Feb 4, after expiry.
- Condition: at 272 the delta slips to about 0.37 and fails. Needs AMZN back near $274, or a closer strike that clears.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $280 call, Jan 22, 25 days left, stock $274.21</div><div class="oc-facts"><div><span>Cost to buy</span><b>$585</b></div><div><span>Most you can lose</span><b>$585</b></div><div><span>Each $1 the stock moves</span><b>about $42</b></div><div><span>Breakeven at expiry</span><b>$285.85 (up 4.2%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$260.50</td><td class="dn">($412)</td><td class="dn">($454)</td></tr><tr><th scope="row">down 3%</th><td>$265.98</td><td class="dn">($293)</td><td class="dn">($349)</td></tr><tr><th scope="row">down 1%</th><td>$271.47</td><td class="dn">($123)</td><td class="dn">($190)</td></tr><tr><th scope="row">up 1%</th><td>$276.95</td><td class="up">$104</td><td class="up">$29</td></tr><tr><th scope="row">up 3%</th><td>$282.44</td><td class="up">$391</td><td class="up">$314</td></tr><tr><th scope="row">up 5%</th><td>$287.92</td><td class="up">$735</td><td class="up">$662</td></tr><tr><th scope="row">up 10%</th><td>$301.63</td><td class="up">$1,804</td><td class="up">$1,754</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $2.93 costs about ($292). Target at $8.78 makes about $293.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## TSLA CALL: Best Available, Tactical
- Why: Q4 deliveries expected around Jan 2.
- Trend: 393.52 vs 50 day 382.97 rising, RSI 55.6. Supertrend is still down. Premarket 387.87.
- Contract: Jan 22 $400 call, mark $13.05, delta 0.47, IV 34.8%, 25 days, break even $413.05, up 5.0%, right at the limit.
- Liquidity: Spread 2.3%, open interest 2,105, volume 435 on Dec 24, volume to OI 0.21
- Plan: Jan 22 expiry, sell within about 3 to 5 trading days, or at +50% ($19.58), stop at 50% down ($6.53). Reports around Jan 27, after expiry.
- Condition: at 388 the break even is about 5.6% away and it fails. Needs TSLA back near $393. Sell by Dec 31, before deliveries.

<aside class="oc" aria-label="TSLA contract detail"><div class="oc-title">TSLA $400 call, Jan 22, 25 days left, stock $393.52</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,305</b></div><div><span>Most you can lose</span><b>$1,305</b></div><div><span>Each $1 the stock moves</span><b>about $47</b></div><div><span>Breakeven at expiry</span><b>$413.05 (up 5.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$373.84</td><td class="dn">($746)</td><td class="dn">($851)</td></tr><tr><th scope="row">down 3%</th><td>$381.71</td><td class="dn">($507)</td><td class="dn">($629)</td></tr><tr><th scope="row">down 1%</th><td>$389.58</td><td class="dn">($207)</td><td class="dn">($342)</td></tr><tr><th scope="row">up 1%</th><td>$397.46</td><td class="up">$157</td><td class="up">$15</td></tr><tr><th scope="row">up 3%</th><td>$405.33</td><td class="up">$585</td><td class="up">$443</td></tr><tr><th scope="row">up 5%</th><td>$413.20</td><td class="up">$1,075</td><td class="up">$937</td></tr><tr><th scope="row">up 10%</th><td>$432.87</td><td class="up">$2,534</td><td class="up">$2,425</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.53 costs about ($652). Target at $19.58 makes about $653.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

Puts are tactical. Tested trend puts lose on average, so keep them small and short.

## NVDA PUT: Best Available, Tactical
- Why: the chip export bill bans Blackwell sales to China and is due to become law around Jan 1.
- Trend: 141.83 vs 50 day 167.21 falling, RSI 50.5. Premarket 139.27.
- Contract: Feb 19 $150 put, mark $14.55, delta 0.57, IV 46.0%, 53 days, break even $135.45, down 4.5%.
- Liquidity: Spread 1.4%, open interest 42,522, volume 580 on Dec 24, volume to OI 0.01
- Plan: Feb 19 expiry, sell within about 3 to 5 trading days, or at +50% ($21.83), stop at 50% down ($7.28). Reports around Feb 24, after expiry.
- Condition: do not chase the gap. Near 139 the $145 put is the closer strike, delta about 0.54, break even about 4.9% away. A bounce is the better entry.

<aside class="oc" aria-label="NVDA contract detail"><div class="oc-title">NVDA $150 put, Feb 19, 53 days left, stock $141.83</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,455</b></div><div><span>Most you can lose</span><b>$1,455</b></div><div><span>Each $1 the stock moves</span><b>about $57</b></div><div><span>Breakeven at expiry</span><b>$135.45 (down 4.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$134.74</td><td class="up">$438</td><td class="up">$409</td></tr><tr><th scope="row">down 3%</th><td>$137.58</td><td class="up">$250</td><td class="up">$219</td></tr><tr><th scope="row">down 1%</th><td>$140.41</td><td class="up">$75</td><td class="up">$41</td></tr><tr><th scope="row">up 1%</th><td>$143.25</td><td class="dn">($89)</td><td class="dn">($124)</td></tr><tr><th scope="row">up 3%</th><td>$146.08</td><td class="dn">($239)</td><td class="dn">($277)</td></tr><tr><th scope="row">up 5%</th><td>$148.92</td><td class="dn">($378)</td><td class="dn">($416)</td></tr><tr><th scope="row">up 10%</th><td>$156.01</td><td class="dn">($673)</td><td class="dn">($712)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $7.28 costs about ($727). Target at $21.83 makes about $728.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## MSFT PUT: Best Available, Tactical
- Why: AI spending doubts after the report that OpenAI missed its fourth quarter targets.
- Trend: 466.63 vs 50 day 495.65 falling, RSI 47.1. Premarket 464.03.
- Contract: Feb 19 $470 put, mark $26.03, delta 0.48, IV 35.1%, 53 days, break even $443.97, down 4.9%.
- Liquidity: Spread 3.3%, open interest 3,662, volume 148 on Dec 24, volume to OI 0.04
- Plan: Feb 19 expiry, sell within about 3 to 5 trading days, or at +50% ($39.05), stop at 50% down ($13.02). Reports around Jan 27, sell long before it.
- Condition: spread clears the tactical limit only.

<aside class="oc" aria-label="MSFT contract detail"><div class="oc-title">MSFT $470 put, Feb 19, 53 days left, stock $466.63</div><div class="oc-facts"><div><span>Cost to buy</span><b>$2,603</b></div><div><span>Most you can lose</span><b>$2,603</b></div><div><span>Each $1 the stock moves</span><b>about $48</b></div><div><span>Breakeven at expiry</span><b>$443.97 (down 4.9%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$443.30</td><td class="up">$1,264</td><td class="up">$1,187</td></tr><tr><th scope="row">down 3%</th><td>$452.63</td><td class="up">$708</td><td class="up">$625</td></tr><tr><th scope="row">down 1%</th><td>$461.96</td><td class="up">$208</td><td class="up">$120</td></tr><tr><th scope="row">up 1%</th><td>$471.30</td><td class="dn">($237)</td><td class="dn">($327)</td></tr><tr><th scope="row">up 3%</th><td>$480.63</td><td class="dn">($629)</td><td class="dn">($719)</td></tr><tr><th scope="row">up 5%</th><td>$489.96</td><td class="dn">($971)</td><td class="dn">($1,059)</td></tr><tr><th scope="row">up 10%</th><td>$513.29</td><td class="dn">($1,624)</td><td class="dn">($1,701)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $13.02 costs about ($1,301). Target at $39.05 makes about $1,302.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## GOOG PUT: Best Available, Tactical
- Why: falling with AI names. No company catalyst, so this is the weakest of the three.
- Trend: 289.20 vs 50 day 289.57 falling, RSI 58.3 on the GOOGL shares. Premarket 285.48.
- Contract: Feb 19 $300 put, mark $22.10, delta 0.55, IV 37.3%, 53 days, break even $277.90, down 3.9%.
- Liquidity: Spread 2.7%, open interest 2,315, volume 116 on Dec 24, volume to OI 0.05
- Plan: Feb 19 expiry, sell within about 3 to 5 trading days, or at +50% ($33.15), stop at 50% down ($11.05). Reports around Feb 3, sell long before it.
- Condition: bid size was only 12, so check the exit before buying. Void if GOOG is back above $289.60.

<aside class="oc" aria-label="GOOG contract detail"><div class="oc-title">GOOG $300 put, Feb 19, 53 days left, stock $289.20</div><div class="oc-facts"><div><span>Cost to buy</span><b>$2,210</b></div><div><span>Most you can lose</span><b>$2,210</b></div><div><span>Each $1 the stock moves</span><b>about $55</b></div><div><span>Breakeven at expiry</span><b>$277.90 (down 3.9%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$274.74</td><td class="up">$887</td><td class="up">$842</td></tr><tr><th scope="row">down 3%</th><td>$280.52</td><td class="up">$503</td><td class="up">$453</td></tr><tr><th scope="row">down 1%</th><td>$286.31</td><td class="up">$151</td><td class="up">$95</td></tr><tr><th scope="row">up 1%</th><td>$292.09</td><td class="dn">($171)</td><td class="dn">($229)</td></tr><tr><th scope="row">up 3%</th><td>$297.88</td><td class="dn">($461)</td><td class="dn">($522)</td></tr><tr><th scope="row">up 5%</th><td>$303.66</td><td class="dn">($720)</td><td class="dn">($782)</td></tr><tr><th scope="row">up 10%</th><td>$318.12</td><td class="dn">($1,243)</td><td class="dn">($1,301)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $11.05 costs about ($1,105). Target at $33.15 makes about $1,105.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Rejected
- LMT, GD calls: right catalyst, dead chains. Open interest 8 and 92.
- XOM, CVX calls: both sit below a falling 50 day.
- MP call: already up 5.5% premarket, 50 day not clearly rising. USAR is still under its 50 day.
- DIS, V calls: 52 week high within the last 3 sessions.
- PLTR call: RSI 73. META and NFLX calls: 50 day not rising.
- WMT call: clears the tactical numbers, but it is a defensive name outside this desk's focus.
- ORCL put: closed above its 50 day. CRM put: RSI 31, too washed out.
- AMD, COIN puts: IV about 61% and 76%.
- Jan 15 contracts from the options board: 18 days left, under the 21 day floor.

## Dropped for spread
- RTX Feb $210C 6.0%, GM Feb $90C 5.6%, AMZN Jan 22 $275C 4.3%, TSM Feb $350P 5.8%, MU Feb $760P 7.0%, AMAT Feb $300P 11.4%

The tape is set up for chips and AI to lag while energy, staples and health care hold. A delay or veto of the chip bill, or SPY back above 740, would break the put side.

</div>
