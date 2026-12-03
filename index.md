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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-03</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 3, 2026
> Provisional plan graded on live early session quotes (about 9:48 AM ET). The 10:00 AM run confirms.

## Today's Catalysts
- **SPY** closed $738.86 vs its 200 day $734.17, so calls are open. Live it is $734.70, sitting right on the line. A close under it shuts calls tomorrow.
- **SPY** is also under its falling 50 day ($755.25). Risk off open led by crypto: **COIN** down 9%.
- No Core contract is possible: Jan 15 is 43 days out (Core floor 45), Feb 19 is 78. Everything below is Tactical.
- Software prints: **CRM** down 11% on guidance, **AI** down 27%, **SNOW** gave back a 7% premarket pop, **CRWD** up 12% in sympathy.
- **NVDA**: Huang Senate testimony today. Jobs report Friday Dec 4, Fed Dec 9.
- Tonight: **ULTA**, **DOCU**, **VEEV**, **S**, **IOT**, **PATH**, **GWRE**.

## Best Available
## AAPL CALL: Best Available, Tactical
- Why: no dated catalyst. Cleanest liquid call on the tape, holding above its rising 50 day on a down open.
- Trend: $346.52 vs rising 50 day $344.30, RSI 52 at last close
- Contract: Jan 15 $345 call, mark $12.28, delta 0.55, IV 23.0%
- Liquidity: Spread 2.9%, open interest 13,425, volume today 146, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($18.42), stop at 50% down ($6.14). Break even 3.1% away, below the $360.83 52 week high. Earnings after the window.

<aside class="oc" aria-label="AAPL contract detail"><div class="oc-title">AAPL $345 call, Jan 15, 43 days left, stock $346.52</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,228</b></div><div><span>Most you can lose</span><b>$1,228</b></div><div><span>Each $1 the stock moves</span><b>about $55</b></div><div><span>Breakeven at expiry</span><b>$357.28 (up 3.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$329.19</td><td class="dn">($761)</td><td class="dn">($808)</td></tr><tr><th scope="row">down 3%</th><td>$336.12</td><td class="dn">($517)</td><td class="dn">($571)</td></tr><tr><th scope="row">down 1%</th><td>$343.05</td><td class="dn">($200)</td><td class="dn">($258)</td></tr><tr><th scope="row">up 1%</th><td>$349.99</td><td class="up">$189</td><td class="up">$130</td></tr><tr><th scope="row">up 3%</th><td>$356.92</td><td class="up">$647</td><td class="up">$591</td></tr><tr><th scope="row">up 5%</th><td>$363.85</td><td class="up">$1,165</td><td class="up">$1,115</td></tr><tr><th scope="row">up 10%</th><td>$381.17</td><td class="up">$2,657</td><td class="up">$2,623</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.14 costs about ($614). Target at $18.42 makes about $614.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## AMZN CALL: Best Available, Tactical
- Why: no dated catalyst. Board's top liquid call, testing its rising 50 day.
- Trend: $257.50 vs rising 50 day $255.51, RSI 54 at last close. Thin cushion.
- Contract: Jan 15 $255 call, mark $13.75, delta 0.57, IV 34.3%
- Liquidity: Spread 2.2%, open interest 14,532, volume today 49 (early session, under the 100 floor), bid size 7
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($20.63), stop at 50% down ($6.88). Break even 4.4% away. Dead if AMZN closes under $255.

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $255 call, Jan 15, 43 days left, stock $257.50</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,375</b></div><div><span>Most you can lose</span><b>$1,375</b></div><div><span>Each $1 the stock moves</span><b>about $57</b></div><div><span>Breakeven at expiry</span><b>$268.75 (up 4.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$244.62</td><td class="dn">($639)</td><td class="dn">($695)</td></tr><tr><th scope="row">down 3%</th><td>$249.78</td><td class="dn">($417)</td><td class="dn">($477)</td></tr><tr><th scope="row">down 1%</th><td>$254.93</td><td class="dn">($158)</td><td class="dn">($220)</td></tr><tr><th scope="row">up 1%</th><td>$260.07</td><td class="up">$137</td><td class="up">$74</td></tr><tr><th scope="row">up 3%</th><td>$265.23</td><td class="up">$466</td><td class="up">$405</td></tr><tr><th scope="row">up 5%</th><td>$270.38</td><td class="up">$826</td><td class="up">$769</td></tr><tr><th scope="row">up 10%</th><td>$283.25</td><td class="up">$1,844</td><td class="up">$1,798</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.88 costs about ($687). Target at $20.63 makes about $688.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- No third call: **IBM** Jan 15 $265 call spread 11.3%, open interest 970. Other trend names (**AVGO**, **ANET**) sit over a flat to falling 50 day.

## NVDA PUT: Best Available, Tactical
- Why: Huang's Senate testimony is today, Dec 3. A dated binary.
- Trend: $147.97, down 2.5%, under a falling 50 day ($197.93)
- Contract: Dec 24 $150 put, mark $9.38, delta 0.51, IV 58.5%
- Liquidity: Spread 2.7%, open interest 5,669, volume today 255, volume to OI 0.05
- Plan: Dec 24 expiry, sell by Friday after the testimony and jobs report, or at +50% ($14.07), stop at 50% down ($4.69). Break even 5.0% away, at the cap. IV just under the 60% cap.

<aside class="oc" aria-label="NVDA contract detail"><div class="oc-title">NVDA $150 put, Dec 24, 21 days left, stock $147.97</div><div class="oc-facts"><div><span>Cost to buy</span><b>$938</b></div><div><span>Most you can lose</span><b>$938</b></div><div><span>Each $1 the stock moves</span><b>about $51</b></div><div><span>Breakeven at expiry</span><b>$140.62 (down 5.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$140.57</td><td class="up">$407</td><td class="up">$335</td></tr><tr><th scope="row">down 3%</th><td>$143.53</td><td class="up">$224</td><td class="up">$146</td></tr><tr><th scope="row">down 1%</th><td>$146.49</td><td class="up">$57</td><td class="dn">($25)</td></tr><tr><th scope="row">up 1%</th><td>$149.45</td><td class="dn">($92)</td><td class="dn">($177)</td></tr><tr><th scope="row">up 3%</th><td>$152.41</td><td class="dn">($225)</td><td class="dn">($310)</td></tr><tr><th scope="row">up 5%</th><td>$155.37</td><td class="dn">($341)</td><td class="dn">($425)</td></tr><tr><th scope="row">up 10%</th><td>$162.77</td><td class="dn">($569)</td><td class="dn">($643)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.69 costs about ($469). Target at $14.07 makes about $469.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## GOOGL PUT: Best Available, Tactical
- Why: no dated catalyst. Under its falling 50 day in a risk off tape.
- Trend: $290.45 vs falling 50 day $313.42
- Contract: Jan 15 $290 put, mark $12.80, delta 0.46, IV 34.3%
- Liquidity: Spread 3.1%, open interest 6,893, volume today 64 (early, under the 100 floor)
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($19.20), stop at 50% down ($6.40). Break even 4.6% away.

<aside class="oc" aria-label="GOOGL contract detail"><div class="oc-title">GOOGL $290 put, Jan 15, 43 days left, stock $290.45</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,280</b></div><div><span>Most you can lose</span><b>$1,280</b></div><div><span>Each $1 the stock moves</span><b>about $46</b></div><div><span>Breakeven at expiry</span><b>$277.20 (down 4.6%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$275.93</td><td class="up">$772</td><td class="up">$722</td></tr><tr><th scope="row">down 3%</th><td>$281.74</td><td class="up">$428</td><td class="up">$372</td></tr><tr><th scope="row">down 1%</th><td>$287.55</td><td class="up">$123</td><td class="up">$64</td></tr><tr><th scope="row">up 1%</th><td>$293.35</td><td class="dn">($142)</td><td class="dn">($202)</td></tr><tr><th scope="row">up 3%</th><td>$299.16</td><td class="dn">($368)</td><td class="dn">($427)</td></tr><tr><th scope="row">up 5%</th><td>$304.97</td><td class="dn">($559)</td><td class="dn">($615)</td></tr><tr><th scope="row">up 10%</th><td>$319.50</td><td class="dn">($900)</td><td class="dn">($944)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $6.40 costs about ($640). Target at $19.20 makes about $640.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## META PUT: Best Available, Tactical
- Why: no dated catalyst. Down 2.3%, under a falling 50 day ($667.03).
- Contract: Jan 15 $640 put, mark $37.50, delta 0.51, IV 39.2%
- Liquidity: Spread 1.6%, open interest 5,468, volume today 6 (fails the 100 floor so far)
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($56.25), stop at 50% down ($18.75). Break even 4.6% away. Cost $3,750, the largest ticket.

<aside class="oc" aria-label="META contract detail"><div class="oc-title">META $640 put, Jan 15, 43 days left, stock $631.75</div><div class="oc-facts"><div><span>Cost to buy</span><b>$3,750</b></div><div><span>Most you can lose</span><b>$3,750</b></div><div><span>Each $1 the stock moves</span><b>about $51</b></div><div><span>Breakeven at expiry</span><b>$602.50 (down 4.6%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$600.16</td><td class="up">$1,767</td><td class="up">$1,639</td></tr><tr><th scope="row">down 3%</th><td>$612.80</td><td class="up">$990</td><td class="up">$850</td></tr><tr><th scope="row">down 1%</th><td>$625.43</td><td class="up">$287</td><td class="up">$138</td></tr><tr><th scope="row">up 1%</th><td>$638.07</td><td class="dn">($342)</td><td class="dn">($496)</td></tr><tr><th scope="row">up 3%</th><td>$650.70</td><td class="dn">($897)</td><td class="dn">($1,052)</td></tr><tr><th scope="row">up 5%</th><td>$663.34</td><td class="dn">($1,383)</td><td class="dn">($1,536)</td></tr><tr><th scope="row">up 10%</th><td>$694.93</td><td class="dn">($2,319)</td><td class="dn">($2,453)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $18.75 costs about ($1,875). Target at $56.25 makes about $1,875.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- Puts are Tactical only. The backtest showed trend puts lose on average, so keep them small.

## Rejected, and why
- **SNOW**: beat, but reversed to down 2.8% and sits under a falling 50 day ($311.58). No call.
- **CRWD**: up 12% on no confirmed catalyst over a flat to falling 50 day. Chasing a gap.
- **FIVE**: beat, up 7.6%, still under a falling 50 day ($227.33). No call.
- **IBM**: up 5%, trend passes, but Jan 15 $265 call spread 11.3%, open interest 970.
- **CRM** put: already down 11% on the print, and Jan 15 $170 put spread 9.2%.
- **COIN** put: Jan 15 $100 put IV 78.3%, instant reject.
- **AI** put: down 27% on the print, chasing a flush.
- **NFLX** put: Jan 15 $60 put spread 4.7%, over the 4% Tactical cap.
- **AEO**: just slipped under a still rising 50 day. Neither side fits.
- **KR**, **DG**, **WMT**: defensives, not pitched.

## Takeaway
SPY is pinned on its 200 day with software and crypto selling. A SPY close under $734 shuts the call side.

</div>
