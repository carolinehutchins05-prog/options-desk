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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-12-28</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, December 28, 2026
Oil Drop Swing: OFF, WTI 5 day change down 0.8% ($80.63), turns ON at $73.75.
Live chain grading at 10:01 ET. Read only research, no trades placed.

## Market Gate
- **SPY** $735.54, down 0.6% and 0.2% under its 200 day ($737.04). Caution zone: calls only on stocks above their own 50 and 200 day, half size.

## Best Available
- Calls: none pass, even at the tactical tier.
- Closest was the **WMT** Feb 19 $125 call. Only 29 contracts traded, the gate is 100.
- **QQQ** Feb 19 $690 call was blocked by a falling 50 day.
- Puts: trend puts lose on average in the backtest. Keep them small and pick one, not all three.

## NVDA PUT: Best Available, Tactical
- Why: the chip export bill bans Blackwell sales to China and is due to become law around Jan 1.
- Trend: $139.43, 16.6% under a falling 50 day ($167.21). RSI 50.5 at the last close.
- Contract: Jan 22 $140 put, mark $7.10, delta 0.48, IV 48.0%, 25 days, break even $132.90, 4.7% away.
- Liquidity: Spread 2.8%, open interest 2,004, volume today 285, volume to OI 0.14. Open interest clears by only 4.
- Entry: a bounce into $140 to $142 that stalls. Do not buy a fresh drop.
- Stop: $3.55 on the contract, or **NVDA** back above $142.
- Plan: Jan 22 expiry, sell by Thursday Dec 31, before the bill takes effect, or at 50% gain ($10.65).

<aside class="oc" aria-label="NVDA contract detail"><div class="oc-title">NVDA $140 put, Jan 22, 25 days left, stock $139.43</div><div class="oc-facts"><div><span>Cost to buy</span><b>$710</b></div><div><span>Most you can lose</span><b>$710</b></div><div><span>Each $1 the stock moves</span><b>about $48</b></div><div><span>Breakeven at expiry</span><b>$132.90 (down 4.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$132.46</td><td class="up">$378</td><td class="up">$330</td></tr><tr><th scope="row">down 3%</th><td>$135.25</td><td class="up">$208</td><td class="up">$155</td></tr><tr><th scope="row">down 1%</th><td>$138.04</td><td class="up">$56</td><td class="">$0</td></tr><tr><th scope="row">up 1%</th><td>$140.82</td><td class="dn">($78)</td><td class="dn">($135)</td></tr><tr><th scope="row">up 3%</th><td>$143.61</td><td class="dn">($194)</td><td class="dn">($251)</td></tr><tr><th scope="row">up 5%</th><td>$146.40</td><td class="dn">($294)</td><td class="dn">($348)</td></tr><tr><th scope="row">up 10%</th><td>$153.37</td><td class="dn">($478)</td><td class="dn">($522)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $3.55 costs about ($355). Target at $10.65 makes about $355.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## SPY PUT: Best Available, Tactical
- Why: chips and AI names are pulling the index under its 200 day. No dated catalyst to buy into.
- Trend: $735.54, under a falling 50 day ($738.61) and the 200 day ($737.04). RSI 57.4 at the last close.
- Contract: Feb 19 $740 put, mark $15.51, delta 0.50, IV 13.8%, 53 days, break even $724.49, 1.5% away.
- Liquidity: Spread 1.0%, open interest 9,636, volume today 201, volume to OI 0.02
- Entry: a bounce toward $737 that fails.
- Stop: $7.76 on the contract, or **SPY** back above $740.25.
- Plan: Feb 19 expiry, sell before the Fed minutes Wednesday 2 PM, or at 50% gain ($23.27).

<aside class="oc" aria-label="SPY contract detail"><div class="oc-title">SPY $740 put, Feb 19, 53 days left, stock $735.54</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,551</b></div><div><span>Most you can lose</span><b>$1,551</b></div><div><span>Each $1 the stock moves</span><b>about $50</b></div><div><span>Breakeven at expiry</span><b>$724.49 (down 1.5%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$698.76</td><td class="up">$2,468</td><td class="up">$2,461</td></tr><tr><th scope="row">down 3%</th><td>$713.47</td><td class="up">$1,326</td><td class="up">$1,301</td></tr><tr><th scope="row">down 1%</th><td>$728.18</td><td class="up">$380</td><td class="up">$341</td></tr><tr><th scope="row">up 1%</th><td>$742.90</td><td class="dn">($345)</td><td class="dn">($390)</td></tr><tr><th scope="row">up 3%</th><td>$757.61</td><td class="dn">($853)</td><td class="dn">($895)</td></tr><tr><th scope="row">up 5%</th><td>$772.32</td><td class="dn">($1,179)</td><td class="dn">($1,212)</td></tr><tr><th scope="row">up 10%</th><td>$809.09</td><td class="dn">($1,497)</td><td class="dn">($1,507)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $7.76 costs about ($775). Target at $23.27 makes about $776.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## TLT PUT: Best Available, Tactical
- Why: the 10 year yield is near 5.03% and markets price about an 85% chance of a January hike. TLT is the long Treasury bond fund.
- Trend: $79.65, 1.5% under its 50 day ($80.86). That average is still rising, so this is the weakest trend of the three. RSI 42.1.
- Contract: Feb 19 $80 put, mark $1.45, delta 0.49, IV 12.4%, 53 days, break even $78.55, 1.4% away.
- Liquidity: Spread 2.1%, open interest 34,250, volume today 1,229, volume to OI 0.04
- Entry: a break below $79.60.
- Stop: $0.73 on the contract, or **TLT** back above $80.86.
- Plan: Feb 19 expiry, sell before the Fed minutes Wednesday 2 PM, or at 50% gain ($2.18). TLT moves slowly, so 50% gain in two days is unlikely.

<aside class="oc" aria-label="TLT contract detail"><div class="oc-title">TLT $80 put, Feb 19, 53 days left, stock $79.65</div><div class="oc-facts"><div><span>Cost to buy</span><b>$145</b></div><div><span>Most you can lose</span><b>$145</b></div><div><span>Each $1 the stock moves</span><b>about $49</b></div><div><span>Breakeven at expiry</span><b>$78.55 (down 1.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$75.67</td><td class="up">$270</td><td class="up">$270</td></tr><tr><th scope="row">down 3%</th><td>$77.26</td><td class="up">$144</td><td class="up">$141</td></tr><tr><th scope="row">down 1%</th><td>$78.85</td><td class="up">$41</td><td class="up">$37</td></tr><tr><th scope="row">up 1%</th><td>$80.45</td><td class="dn">($36)</td><td class="dn">($40)</td></tr><tr><th scope="row">up 3%</th><td>$82.04</td><td class="dn">($87)</td><td class="dn">($91)</td></tr><tr><th scope="row">up 5%</th><td>$83.63</td><td class="dn">($117)</td><td class="dn">($120)</td></tr><tr><th scope="row">up 10%</th><td>$87.62</td><td class="dn">($142)</td><td class="dn">($143)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $0.73 costs about ($72). Target at $2.18 makes about $73.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## Gapped Past Entry
- **TSLA** calls: down 3.1% to $381.24, now under the 50 day ($382.97). **Dead today.**
- **AAPL** call: $343.15, lost its 50 day ($345.69). The premarket condition failed.
- **AMZN** Jan 22 $280 call: delta slipped to 0.39 and the spread is 5.9%.
- **NVDA** Feb 19 $150 put: delta is now 0.62 and only 21 traded. The Jan 22 $140 put replaces it.

## Rejected, and why
- **MSFT** Feb 19 $465 put: break even 5.1% away, limit 5%. The $470 put has a 5.0% spread and no volume.
- **GOOG** Feb 19 $300 put: delta 0.61, spread 4.5%, no volume today.
- **IWM** Feb 19 $270 put: 97 traded, 3 short of the gate. Everything else passes, so recheck later. $736, spread 1.5%.
- **TSLA** Jan 29 $390 put: passes the numbers, but the stock is already down 3.1% and sits just above its 200 day ($378.92). $2,470.
- **BAC** Feb 19 $47.50 put: volume 24. Reports Jan 15.
- **NFLX** Feb 19 $65 call: break even 7.4% away and the 50 day is falling.
- **MCHP**, **GLNG** calls: insiders bought both, but the 50 day is falling. **DAL** call: open interest 66.
- **AMD** put: IV 64%. **BRK.B** call: trend passes, spread 5.5%.

## Dropped for spread
- AVGO Feb $400C 4.7%, JPM Feb $310P 7.4%, UNH Feb $350P 5.6%, SMH Feb $440P 5.2%, XLK Feb $165P 10.2%, CMG Feb $37.50C 9.3%, OXY Feb $52.50C about 15%

## Bottom Line
Tech is leading down and nothing on the call side has both trend and a tradeable contract. **SPY** back above $740.25, or a delay to the chip bill, ends the put case.

</div>
