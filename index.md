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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-12-25</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, December 25, 2026
> Provisional plan on the Dec 24 closing chains. Markets are closed today for Christmas. The next live grade is Monday's 10:00 AM run.

## Today's Catalysts
- US stock and options markets closed for Christmas. No premarket, no data, no earnings. Next session Monday Dec 28.
- Dec 24 half day was broad and green: **SPY** +0.77%, **QQQ** +0.52%, **DIA** +0.88%. **SPY** near 740 vs a 200 day near 732, above, so calls clear normally.
- Chips split on Dec 24: **AMD** and **MU** down about 1.3%, **NVDA** up 0.7%. The China AI export curb overhang from Dec 22 is still live.
- **TSLA** Q4 deliveries expected around Jan 2. **JPM** reports Jan 14, **UNH** Jan 15, both outside a hold that starts Monday.
- Unusual Whales premarket section skipped for the holiday, no new OI session.
- Theta note: Jan 15 contracts lose three calendar days over the weekend and sit at 18 DTE at Monday's open, under the 21 day tactical floor. Monday's run should price the Feb 19 strike nearest the money for each name below.

## Call Candidates
- No contract cleared every Core gate on the Dec 24 board (calls_core was empty). Feb 19 at the money break evens sat 6% to 8% out on Dec 24.

## Put Candidates
- Tactical only. Backtest: trend puts lose on average, so keep them small.

## Best Available
## **AMZN** CALL: Best Available, Tactical
- Why: holiday retail tape, above a rising 50 day, earnings early Feb well outside the hold.
- Contract: Jan 15 $275 call, mark $7.05 ($705), delta 0.51, IV 26.5%, break even 2.9%. Spot $274.21, RSI 63.
- Liquidity: spread 1.4%, open interest 77,865, volume 2,159.
- Plan: 18 DTE Monday, so roll the idea to Feb 19 at the money. Sell within 3 to 5 trading days or at +50% ($10.57), stop at 50% down ($3.52).

<aside class="oc" aria-label="AMZN contract detail"><div class="oc-title">AMZN $275 call, Jan 15, 21 days left, stock $274.21</div><div class="oc-facts"><div><span>Cost to buy</span><b>$705</b></div><div><span>Most you can lose</span><b>$705</b></div><div><span>Each $1 the stock moves</span><b>about $51</b></div><div><span>Breakeven at expiry</span><b>$282.05 (up 2.9%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$260.50</td><td class="dn">($507)</td><td class="dn">($558)</td></tr><tr><th scope="row">down 3%</th><td>$265.98</td><td class="dn">($360)</td><td class="dn">($426)</td></tr><tr><th scope="row">down 1%</th><td>$271.47</td><td class="dn">($149)</td><td class="dn">($226)</td></tr><tr><th scope="row">up 1%</th><td>$276.95</td><td class="up">$129</td><td class="up">$50</td></tr><tr><th scope="row">up 3%</th><td>$282.44</td><td class="up">$475</td><td class="up">$400</td></tr><tr><th scope="row">up 5%</th><td>$287.92</td><td class="up">$879</td><td class="up">$815</td></tr><tr><th scope="row">up 10%</th><td>$301.63</td><td class="up">$2,073</td><td class="up">$2,040</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.52 costs about ($353). Target at $10.57 makes about $352.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## **AVGO** CALL: Best Available, Tactical
- Why: above its 50 day, RSI 66, chips recovering from the Dec 22 selloff. No dated catalyst.
- Contract: Jan 15 $400 call, mark $14.43 ($1,443), delta 0.51, IV 37.9%, break even 4.0%. Spot $398.38.
- Liquidity: spread 3.8% (tactical edge), open interest 19,248, volume 1,015.
- Plan: roll to Feb 19 Monday if spread is 3% or less. Sell within 3 to 5 days or at +50% ($21.64), stop at 50% down ($7.21).

<aside class="oc" aria-label="AVGO contract detail"><div class="oc-title">AVGO $400 call, Jan 15, 21 days left, stock $398.38</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,443</b></div><div><span>Most you can lose</span><b>$1,443</b></div><div><span>Each $1 the stock moves</span><b>about $51</b></div><div><span>Breakeven at expiry</span><b>$414.43 (up 4.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$378.46</td><td class="dn">($835)</td><td class="dn">($962)</td></tr><tr><th scope="row">down 3%</th><td>$386.43</td><td class="dn">($568)</td><td class="dn">($713)</td></tr><tr><th scope="row">down 1%</th><td>$394.40</td><td class="dn">($232)</td><td class="dn">($389)</td></tr><tr><th scope="row">up 1%</th><td>$402.36</td><td class="up">$174</td><td class="up">$13</td></tr><tr><th scope="row">up 3%</th><td>$410.33</td><td class="up">$649</td><td class="up">$491</td></tr><tr><th scope="row">up 5%</th><td>$418.30</td><td class="up">$1,187</td><td class="up">$1,041</td></tr><tr><th scope="row">up 10%</th><td>$438.22</td><td class="up">$2,764</td><td class="up">$2,661</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $7.21 costs about ($722). Target at $21.64 makes about $721.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## **META** CALL: Best Available, Tactical
- Why: led megacap internet on Dec 24 (+1.0%), above its 50 day, RSI 67, close to overbought.
- Contract: Jan 15 $750 call, mark $16.60 ($1,660), delta 0.43, IV 30.1%, break even 4.0%. Spot $736.89.
- Liquidity: spread 2.4%, open interest 67,258, volume 1,586.
- Plan: Feb 19 nearer the money Monday. Sell within 3 to 5 days or at +50% ($24.90), stop at 50% down ($8.30).

<aside class="oc" aria-label="META contract detail"><div class="oc-title">META $750 call, Jan 15, 21 days left, stock $736.89</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,660</b></div><div><span>Most you can lose</span><b>$1,660</b></div><div><span>Each $1 the stock moves</span><b>about $43</b></div><div><span>Breakeven at expiry</span><b>$766.60 (up 4.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$700.05</td><td class="dn">($1,164)</td><td class="dn">($1,304)</td></tr><tr><th scope="row">down 3%</th><td>$714.78</td><td class="dn">($827)</td><td class="dn">($1,011)</td></tr><tr><th scope="row">down 1%</th><td>$729.52</td><td class="dn">($351)</td><td class="dn">($570)</td></tr><tr><th scope="row">up 1%</th><td>$744.26</td><td class="up">$282</td><td class="up">$42</td></tr><tr><th scope="row">up 3%</th><td>$759.00</td><td class="up">$1,075</td><td class="up">$833</td></tr><tr><th scope="row">up 5%</th><td>$773.73</td><td class="up">$2,022</td><td class="up">$1,795</td></tr><tr><th scope="row">up 10%</th><td>$810.58</td><td class="up">$4,938</td><td class="up">$4,791</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $8.30 costs about ($830). Target at $24.90 makes about $830.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## **MU** PUT: Best Available, Tactical
- Why: export curb overhang, under its 50 day, fell 1.3% on Dec 24.
- Contract: Jan 15 $780 put, mark $51.25 ($5,125), delta 0.54, IV 55.5%, break even 4.1% lower. Spot $760.19.
- Liquidity: spread 2.5%, open interest 4,720, volume 288.
- Plan: Sell within 3 to 5 days or at +50% ($76.88), stop at 50% down ($25.62).

<aside class="oc" aria-label="MU contract detail"><div class="oc-title">MU $780 put, Jan 15, 21 days left, stock $760.19</div><div class="oc-facts"><div><span>Cost to buy</span><b>$5,125</b></div><div><span>Most you can lose</span><b>$5,125</b></div><div><span>Each $1 the stock moves</span><b>about $54</b></div><div><span>Breakeven at expiry</span><b>$728.75 (down 4.1%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$722.18</td><td class="up">$2,257</td><td class="up">$1,934</td></tr><tr><th scope="row">down 3%</th><td>$737.38</td><td class="up">$1,250</td><td class="up">$889</td></tr><tr><th scope="row">down 1%</th><td>$752.59</td><td class="up">$332</td><td class="dn">($58)</td></tr><tr><th scope="row">up 1%</th><td>$767.79</td><td class="dn">($496)</td><td class="dn">($905)</td></tr><tr><th scope="row">up 3%</th><td>$783.00</td><td class="dn">($1,233)</td><td class="dn">($1,650)</td></tr><tr><th scope="row">up 5%</th><td>$798.20</td><td class="dn">($1,882)</td><td class="dn">($2,297)</td></tr><tr><th scope="row">up 10%</th><td>$836.21</td><td class="dn">($3,148)</td><td class="dn">($3,519)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $25.62 costs about ($2,563). Target at $76.88 makes about $2,563.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## **NVDA** PUT: Best Available, Tactical
- Why: same export curb overhang, still well under a falling 50 day despite Dec 24's bounce.
- Contract: Jan 15 $145 put, mark $7.92 ($792), delta 0.55, IV 45.9%, break even 3.4% lower. Spot $141.83.
- Liquidity: spread 1.9%, open interest 40,886, volume 1,038.
- Plan: sell within 3 to 5 days or at +50% ($11.89), stop at 50% down ($3.96).

<aside class="oc" aria-label="NVDA contract detail"><div class="oc-title">NVDA $145 put, Jan 15, 21 days left, stock $141.83</div><div class="oc-facts"><div><span>Cost to buy</span><b>$792</b></div><div><span>Most you can lose</span><b>$792</b></div><div><span>Each $1 the stock moves</span><b>about $55</b></div><div><span>Breakeven at expiry</span><b>$137.08 (down 3.3%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$134.74</td><td class="up">$439</td><td class="up">$393</td></tr><tr><th scope="row">down 3%</th><td>$137.58</td><td class="up">$243</td><td class="up">$190</td></tr><tr><th scope="row">down 1%</th><td>$140.41</td><td class="up">$66</td><td class="up">$8</td></tr><tr><th scope="row">up 1%</th><td>$143.25</td><td class="dn">($90)</td><td class="dn">($152)</td></tr><tr><th scope="row">up 3%</th><td>$146.08</td><td class="dn">($226)</td><td class="dn">($289)</td></tr><tr><th scope="row">up 5%</th><td>$148.92</td><td class="dn">($341)</td><td class="dn">($404)</td></tr><tr><th scope="row">up 10%</th><td>$156.01</td><td class="dn">($553)</td><td class="dn">($605)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.96 costs about ($396). Target at $11.89 makes about $397.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## **UNH** PUT: Best Available, Tactical
- Why: under its 50 day, RSI 46. No dated catalyst inside the hold, weakest of the three.
- Contract: Jan 15 $350 put, mark $11.85 ($1,185), delta 0.47, IV 36.5%, break even 3.5% lower. Spot $350.35.
- Liquidity: spread 1.7%, open interest 6,116, volume 268.
- Plan: reports Jan 15, sell well before it. Stop at 50% down ($5.92), target $17.77.

<aside class="oc" aria-label="UNH contract detail"><div class="oc-title">UNH $350 put, Jan 15, 21 days left, stock $350.35</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,185</b></div><div><span>Most you can lose</span><b>$1,185</b></div><div><span>Each $1 the stock moves</span><b>about $47</b></div><div><span>Breakeven at expiry</span><b>$338.15 (down 3.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$332.83</td><td class="up">$993</td><td class="up">$900</td></tr><tr><th scope="row">down 3%</th><td>$339.84</td><td class="up">$537</td><td class="up">$428</td></tr><tr><th scope="row">down 1%</th><td>$346.85</td><td class="up">$144</td><td class="up">$26</td></tr><tr><th scope="row">up 1%</th><td>$353.85</td><td class="dn">($184)</td><td class="dn">($304)</td></tr><tr><th scope="row">up 3%</th><td>$360.86</td><td class="dn">($450)</td><td class="dn">($564)</td></tr><tr><th scope="row">up 5%</th><td>$367.87</td><td class="dn">($659)</td><td class="dn">($762)</td></tr><tr><th scope="row">up 10%</th><td>$385.39</td><td class="dn">($981)</td><td class="dn">($1,044)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $5.92 costs about ($593). Target at $17.77 makes about $592.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Rejected, and why
- **GEV** Jan 15 $820C: volume 91, under the 100 tactical floor.
- **JPM** put: no catalyst, reports Jan 14. **MSFT** Feb 19 $470P: break even 4.9%, spread 3.3%, weak edge.
- Universe screen ran at 9:12 AM on stale holiday chains: 124 triggers, 0 tradeable on liquidity.
Nothing trades today. The Dec 24 tape was a light volume, broad rally with chips still split, so the plan leans on megacap calls and chip puts. A gap down Monday through the Dec 22 lows in **SMH** would kill the calls; a chip rally back over the 50 day kills the **MU** and **NVDA** puts.

</div>
