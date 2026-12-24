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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-24</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 24, 2026
Oil Drop Swing: OFF, WTI 5 day change down 1.2%, turns ON at $73.12.

Live chain grading at 9:52 AM ET. Read only research, no trades placed. Christmas Eve half day, close 1:00 PM ET.

- SPY 738.66 vs 200 day 734.06, above. Calls allowed, but SPY sits just under its 50 day.
- No Core contract cleared today. Feb 19 near the money break evens all sit 6% or more away.

## Best Available

## AMZN CALL: Best Available, Tactical
- Why: above a rising 50 day, holiday retail tape, earnings Feb 4 sit outside the hold.
- Trend: $274.08 vs 50 day $257.30 rising, RSI 62.7.
- Contract: Jan 15 $275 call, mark $6.80, delta 0.50, IV 25.9%
- Liquidity: Spread 2.9%, open interest 75,203, volume today 392, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($10.20), stop at 50% down ($3.40).

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $275 call, Jan 15, 22 days left, stock $274.08</div><div class="oc-facts"><div><span>Cost to buy</span><b>$680</b></div><div><span>Most you can lose</span><b>$680</b></div><div><span>Each $1 the stock moves</span><b>about $50</b></div><div><span>Breakeven at expiry</span><b>$281.80 (up 2.8%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$260.38</td><td class="dn">($497)</td><td class="dn">($543)</td></tr><tr><th scope="row">down 3%</th><td>$265.86</td><td class="dn">($354)</td><td class="dn">($415)</td></tr><tr><th scope="row">down 1%</th><td>$271.34</td><td class="dn">($147)</td><td class="dn">($218)</td></tr><tr><th scope="row">up 1%</th><td>$276.82</td><td class="up">$130</td><td class="up">$56</td></tr><tr><th scope="row">up 3%</th><td>$282.30</td><td class="up">$475</td><td class="up">$406</td></tr><tr><th scope="row">up 5%</th><td>$287.78</td><td class="up">$881</td><td class="up">$822</td></tr><tr><th scope="row">up 10%</th><td>$301.49</td><td class="up">$2,081</td><td class="up">$2,050</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.40 costs about ($340). Target at $10.20 makes about $340.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## TSLA CALL: Best Available, Tactical
- Why: Q4 deliveries expected around Jan 2, inside the hold window.
- Trend: $395.44 vs 50 day $382.44 rising, RSI 55.5.
- Contract: Jan 15 $395 call, mark $14.75, delta 0.53, IV 36.0%
- Liquidity: Spread 2.7%, open interest 3,712, volume today 314, volume to OI 0.08
- Plan: Jan 15 expiry, sell into or just after the deliveries print, or at +50% ($22.13), stop at 50% down ($7.38).

<aside class="oc" aria-label="TSLA contract detail"><div class="oc-title">TSLA $395 call, Jan 15, 22 days left, stock $395.44</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,475</b></div><div><span>Most you can lose</span><b>$1,475</b></div><div><span>Each $1 the stock moves</span><b>about $53</b></div><div><span>Breakeven at expiry</span><b>$409.75 (up 3.6%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$375.67</td><td class="dn">($862)</td><td class="dn">($979)</td></tr><tr><th scope="row">down 3%</th><td>$383.58</td><td class="dn">($585)</td><td class="dn">($719)</td></tr><tr><th scope="row">down 1%</th><td>$391.49</td><td class="dn">($236)</td><td class="dn">($380)</td></tr><tr><th scope="row">up 1%</th><td>$399.39</td><td class="up">$185</td><td class="up">$39</td></tr><tr><th scope="row">up 3%</th><td>$407.30</td><td class="up">$677</td><td class="up">$537</td></tr><tr><th scope="row">up 5%</th><td>$415.21</td><td class="up">$1,232</td><td class="up">$1,104</td></tr><tr><th scope="row">up 10%</th><td>$434.98</td><td class="up">$2,846</td><td class="up">$2,760</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $7.38 costs about ($737). Target at $22.13 makes about $738.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## NVDA PUT: Best Available, Tactical
- Why: Dec 22 China AI export curb selloff. Trend puts lose on average in the backtest, keep it small.
- Trend: $142.73 vs 50 day $168.80 falling, RSI 46.5, bouncing today.
- Contract: Jan 15 $145 put, mark $7.53, delta 0.52, IV 46.6%
- Liquidity: Spread 0.7%, open interest 40,846, volume today 152, volume to OI 0.004
- Plan: Jan 15 expiry, entry only below $141, sell within 3 to 5 days or at +50% ($11.29), stop at 50% down ($3.76).

<aside class="oc" aria-label="NVDA contract detail"><div class="oc-title">NVDA $145 put, Jan 15, 22 days left, stock $142.73</div><div class="oc-facts"><div><span>Cost to buy</span><b>$753</b></div><div><span>Most you can lose</span><b>$753</b></div><div><span>Each $1 the stock moves</span><b>about $52</b></div><div><span>Breakeven at expiry</span><b>$137.47 (down 3.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$135.59</td><td class="up">$425</td><td class="up">$378</td></tr><tr><th scope="row">down 3%</th><td>$138.45</td><td class="up">$234</td><td class="up">$181</td></tr><tr><th scope="row">down 1%</th><td>$141.30</td><td class="up">$64</td><td class="up">$6</td></tr><tr><th scope="row">up 1%</th><td>$144.16</td><td class="dn">($87)</td><td class="dn">($147)</td></tr><tr><th scope="row">up 3%</th><td>$147.01</td><td class="dn">($217)</td><td class="dn">($278)</td></tr><tr><th scope="row">up 5%</th><td>$149.87</td><td class="dn">($327)</td><td class="dn">($386)</td></tr><tr><th scope="row">up 10%</th><td>$157.00</td><td class="dn">($528)</td><td class="dn">($576)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.76 costs about ($377). Target at $11.29 makes about $376.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Dropped for spread
- TGT $160P 14%, XLE $62P 13.6%, SMH $450P 4.1%

## Rejected
- AMZN Feb 19 $275C: break even $290.58 is above the 52 week high.
- TSLA Feb 19 $395C: IV 42%, break even 6.9% away.
- MU Jan 15 $800P: volume 41, back at its 50 day.
- MCHP call: CEO bought about $2.0M, but the 50 day is falling.
- GLNG call: CEO and director cluster buy, but the 50 day is falling.
- No other put cleared, so puts show one name.


</div>
