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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Premarket Plan, 2026-11-30</span></div>

<div class="report" markdown="1">

# Premarket Calls and Puts, November 30, 2026
Provisional plan on Friday's closing chains. The 10:00 AM run confirms on live quotes.

## Market Gate
- SPY premarket $731.38 vs its 200 day $733.34. Below, so no Core call today. Tactical tier only.

## Catalysts Checked
- **ZS** CALL, **No trade**
- Why: Nov 23 beat, EPS $1.23 vs $0.95.
- Trend: $239.49 vs rising 50 day $215.55, RSI 63.
- Contract: Jan 15 $240 call, mark $20.50, delta 0.55, IV 58.7%
- Liquidity: Spread 10.2%, open interest 1,212, volume today 30, volume to OI 0.02
- **ADSK** CALL, **No trade**
- Why: Nov 24 beat, EPS $3.20 vs $2.91. Trend: $251.88 vs rising 50 day $240.53, RSI 51.
- **DKS** CALL, **No trade**
- Why: Nov 24 beat, EPS $1.94 vs $1.38. Trend: $164.41 vs rising 50 day $140.34, RSI 65.
- **DE** PUT, **No trade**
- Why: Nov 25 miss, EPS $3.89 vs $4.06. Trend: $654.24 vs falling 50 day $660.36, RSI 51.

## Dropped for spread
- ZS $240C 10.2%, ADSK $250C 28%, DKS $165C 12%, DE $650P 13%. ADSK, DKS and DE also fail open interest.

## Best Available
Board picks on Friday closing marks, Tactical tier. No catalyst behind these, so keep them small.

## KO CALL: Best Available, Tactical
- Contract: Jan 15 $97.50 call, mark $2.78, delta 0.54, IV 18.1%
- Liquidity: Spread 1.4%, open interest 3,619, volume today 156, volume to OI 0.04
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="KO contract detail"><div class="oc-title">KO $97.5 call, Jan 15, 46 days left, stock $97.40</div><div class="oc-facts"><div><span>Cost to buy</span><b>$278</b></div><div><span>Most you can lose</span><b>$278</b></div><div><span>Each $1 the stock moves</span><b>about $54</b></div><div><span>Breakeven at expiry</span><b>$100.28 (up 3.0%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$92.53</td><td class="dn">($192)</td><td class="dn">($201)</td></tr><tr><th scope="row">down 3%</th><td>$94.48</td><td class="dn">($134)</td><td class="dn">($145)</td></tr><tr><th scope="row">down 1%</th><td>$96.43</td><td class="dn">($53)</td><td class="dn">($66)</td></tr><tr><th scope="row">up 1%</th><td>$98.37</td><td class="up">$52</td><td class="up">$38</td></tr><tr><th scope="row">up 3%</th><td>$100.32</td><td class="up">$179</td><td class="up">$166</td></tr><tr><th scope="row">up 5%</th><td>$102.27</td><td class="up">$326</td><td class="up">$314</td></tr><tr><th scope="row">up 10%</th><td>$107.14</td><td class="up">$753</td><td class="up">$746</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $1.39 costs about ($139). Target at $4.17 makes about $139.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## JNJ CALL: Best Available, Tactical
- Contract: Jan 15 $280 call, mark $8.60, delta 0.47, IV 24.8%
- Liquidity: Spread 3.5%, open interest 8,915, volume today 100, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="JNJ contract detail"><div class="oc-title">JNJ $280 call, Jan 15, 46 days left, stock $275.51</div><div class="oc-facts"><div><span>Cost to buy</span><b>$860</b></div><div><span>Most you can lose</span><b>$860</b></div><div><span>Each $1 the stock moves</span><b>about $47</b></div><div><span>Breakeven at expiry</span><b>$288.60 (up 4.8%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$261.73</td><td class="dn">($509)</td><td class="dn">($546)</td></tr><tr><th scope="row">down 3%</th><td>$267.24</td><td class="dn">($345)</td><td class="dn">($388)</td></tr><tr><th scope="row">down 1%</th><td>$272.75</td><td class="dn">($135)</td><td class="dn">($184)</td></tr><tr><th scope="row">up 1%</th><td>$278.27</td><td class="up">$123</td><td class="up">$72</td></tr><tr><th scope="row">up 3%</th><td>$283.78</td><td class="up">$429</td><td class="up">$377</td></tr><tr><th scope="row">up 5%</th><td>$289.29</td><td class="up">$781</td><td class="up">$731</td></tr><tr><th scope="row">up 10%</th><td>$303.06</td><td class="up">$1,831</td><td class="up">$1,791</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.30 costs about ($430). Target at $12.90 makes about $430.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- Only two calls passed the tactical tier. The closest third, ZS, failed on spread.

## WFC PUT: Best Available, Tactical
- Contract: Jan 15 $82.50 put, mark $3.42, delta 0.47, IV 29.5%
- Liquidity: Spread 1.5%, open interest 6,265, volume today 59, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down. Reports Jan 14, sell before it.

<aside class="oc" aria-label="WFC contract detail"><div class="oc-title">WFC $82.5 put, Jan 15, 46 days left, stock $82.28</div><div class="oc-facts"><div><span>Cost to buy</span><b>$342</b></div><div><span>Most you can lose</span><b>$342</b></div><div><span>Each $1 the stock moves</span><b>about $47</b></div><div><span>Breakeven at expiry</span><b>$79.08 (down 3.9%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$78.17</td><td class="up">$229</td><td class="up">$218</td></tr><tr><th scope="row">down 3%</th><td>$79.81</td><td class="up">$127</td><td class="up">$114</td></tr><tr><th scope="row">down 1%</th><td>$81.46</td><td class="up">$37</td><td class="up">$23</td></tr><tr><th scope="row">up 1%</th><td>$83.10</td><td class="dn">($41)</td><td class="dn">($55)</td></tr><tr><th scope="row">up 3%</th><td>$84.75</td><td class="dn">($106)</td><td class="dn">($120)</td></tr><tr><th scope="row">up 5%</th><td>$86.39</td><td class="dn">($160)</td><td class="dn">($173)</td></tr><tr><th scope="row">up 10%</th><td>$90.51</td><td class="dn">($253)</td><td class="dn">($263)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $1.71 costs about ($171). Target at $5.14 makes about $172.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## XOM PUT: Best Available, Tactical
- Contract: Jan 15 $160 put, mark $5.95, delta 0.45, IV 27.7%
- Liquidity: Spread 3.4%, open interest 7,148, volume today 172, volume to OI 0.02
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="XOM contract detail"><div class="oc-title">XOM $160 put, Jan 15, 46 days left, stock $160.18</div><div class="oc-facts"><div><span>Cost to buy</span><b>$595</b></div><div><span>Most you can lose</span><b>$595</b></div><div><span>Each $1 the stock moves</span><b>about $45</b></div><div><span>Breakeven at expiry</span><b>$154.05 (down 3.8%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$152.17</td><td class="up">$440</td><td class="up">$419</td></tr><tr><th scope="row">down 3%</th><td>$155.37</td><td class="up">$242</td><td class="up">$219</td></tr><tr><th scope="row">down 1%</th><td>$158.58</td><td class="up">$70</td><td class="up">$45</td></tr><tr><th scope="row">up 1%</th><td>$161.78</td><td class="dn">($76)</td><td class="dn">($102)</td></tr><tr><th scope="row">up 3%</th><td>$164.99</td><td class="dn">($197)</td><td class="dn">($222)</td></tr><tr><th scope="row">up 5%</th><td>$168.19</td><td class="dn">($296)</td><td class="dn">($319)</td></tr><tr><th scope="row">up 10%</th><td>$176.20</td><td class="dn">($460)</td><td class="dn">($476)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $2.97 costs about ($298). Target at $8.92 makes about $297.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## PFE PUT: Best Available, Tactical
- Contract: Jan 15 $29 put, mark $1.17, delta 0.53, IV 23.9%
- Liquidity: Spread 3.4%, open interest 3,883, volume today 121, volume to OI 0.03
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50%, stop at 50% down.

<aside class="oc" aria-label="PFE contract detail"><div class="oc-title">PFE $29 put, Jan 15, 46 days left, stock $28.52</div><div class="oc-facts"><div><span>Cost to buy</span><b>$117</b></div><div><span>Most you can lose</span><b>$117</b></div><div><span>Each $1 the stock moves</span><b>about $53</b></div><div><span>Breakeven at expiry</span><b>$27.83 (down 2.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$27.09</td><td class="up">$92</td><td class="up">$89</td></tr><tr><th scope="row">down 3%</th><td>$27.66</td><td class="up">$51</td><td class="up">$48</td></tr><tr><th scope="row">down 1%</th><td>$28.23</td><td class="up">$15</td><td class="up">$12</td></tr><tr><th scope="row">up 1%</th><td>$28.81</td><td class="dn">($16)</td><td class="dn">($19)</td></tr><tr><th scope="row">up 3%</th><td>$29.38</td><td class="dn">($41)</td><td class="dn">($45)</td></tr><tr><th scope="row">up 5%</th><td>$29.95</td><td class="dn">($61)</td><td class="dn">($65)</td></tr><tr><th scope="row">up 10%</th><td>$31.37</td><td class="dn">($94)</td><td class="dn">($97)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $0.58 costs about ($59). Target at $1.75 makes about $58.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- Trend puts lose on average in the backtest. Tactical only.

## Rejected
- **DELL**: far below a falling 50 day.
- **WDAY**: below a falling 50 day.
- **ANF**: 52 week high Nov 27.
- **DLTR**: 52 week high Nov 24.

## Outlook
SPY is rebounding but still under its 200 day. A close above $733 reopens Core calls.

</div>
