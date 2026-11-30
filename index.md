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

<div class="latest-head"><span class="eyebrow">Latest daily run</span><span class="meta">Live Verdict, 2026-11-30</span></div>

<div class="report" markdown="1">

# Calls and Puts Verdict, November 30, 2026
Live chain grading 10:37 to 11:20 AM ET. Read only research.

- Unusual Whales not reached this run.
- **SPY** $733.05 vs its 200 day $733.34. Still under, so no Core call clears. Tactical tier only.

## Best Available
Tactical tier. Trend puts lose on average in the backtest, so keep these small and short.

## IWM PUT: Best Available, Tactical
- Why: small caps flat while SPY and QQQ rally, into ISM (Dec 1) and jobs (Dec 4).
- Trend: $273.70, 1.2% under its 50 day $276.93, RSI 50.
- Contract: Jan 15 $275 put, mark $8.70, delta 0.49, IV 22.5%
- Liquidity: Spread 0.9%, open interest 32,298, volume today 181, volume to OI 0.01
- Plan: Jan 15 expiry, sell within about 3 to 5 trading days, or at +50% ($13.05), stop at 50% down ($4.35). Entry only if IWM loses $272.50.

<aside class="oc" aria-label="IWM contract detail"><div class="oc-title">IWM $275 put, Jan 15, 46 days left, stock $273.70</div><div class="oc-facts"><div><span>Cost to buy</span><b>$870</b></div><div><span>Most you can lose</span><b>$870</b></div><div><span>Each $1 the stock moves</span><b>about $49</b></div><div><span>Breakeven at expiry</span><b>$266.30 (down 2.7%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$260.01</td><td class="up">$824</td><td class="up">$802</td></tr><tr><th scope="row">down 3%</th><td>$265.49</td><td class="up">$451</td><td class="up">$423</td></tr><tr><th scope="row">down 1%</th><td>$270.96</td><td class="up">$131</td><td class="up">$99</td></tr><tr><th scope="row">up 1%</th><td>$276.44</td><td class="dn">($133)</td><td class="dn">($167)</td></tr><tr><th scope="row">up 3%</th><td>$281.91</td><td class="dn">($344)</td><td class="dn">($377)</td></tr><tr><th scope="row">up 5%</th><td>$287.38</td><td class="dn">($507)</td><td class="dn">($536)</td></tr><tr><th scope="row">up 10%</th><td>$301.07</td><td class="dn">($744)</td><td class="dn">($762)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $4.35 costs about ($435). Target at $13.05 makes about $435.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

## QQQ PUT: Best Available, Tactical
- Why: 6.7% under its 50 day, today's 1.2% gain is a bounce inside the downtrend.
- Trend: $658.77 vs 50 day $705.73, RSI 44.
- Contract: Dec 31 $655 put, mark $18.85, delta 0.44, IV 28.3%
- Liquidity: Spread 0.6%, open interest 1,697, volume today 127, volume to OI 0.07
- Plan: Dec 31 expiry, sell within about 3 to 5 trading days, or at +50% ($28.27), stop at 50% down ($9.42). Entry only after QQQ falls back under $651.

<aside class="oc" aria-label="QQQ contract detail"><div class="oc-title">QQQ $655 put, Dec 31, 31 days left, stock $658.77</div><div class="oc-facts"><div><span>Cost to buy</span><b>$1,885</b></div><div><span>Most you can lose</span><b>$1,885</b></div><div><span>Each $1 the stock moves</span><b>about $44</b></div><div><span>Breakeven at expiry</span><b>$636.15 (down 3.4%)</b></div></div><table class="oc-table"><thead><tr><th>Stock moves</th><th>Stock price</th><th>In 1 day</th><th>In 5 days</th></tr></thead><tbody><tr><th scope="row">down 5%</th><td>$625.83</td><td class="up">$1,821</td><td class="up">$1,717</td></tr><tr><th scope="row">down 3%</th><td>$639.01</td><td class="up">$983</td><td class="up">$861</td></tr><tr><th scope="row">down 1%</th><td>$652.18</td><td class="up">$274</td><td class="up">$142</td></tr><tr><th scope="row">up 1%</th><td>$665.36</td><td class="dn">($306)</td><td class="dn">($438)</td></tr><tr><th scope="row">up 3%</th><td>$678.53</td><td class="dn">($763)</td><td class="dn">($887)</td></tr><tr><th scope="row">up 5%</th><td>$691.71</td><td class="dn">($1,112)</td><td class="dn">($1,220)</td></tr><tr><th scope="row">up 10%</th><td>$724.65</td><td class="dn">($1,617)</td><td class="dn">($1,679)</td></tr></tbody></table><p class="oc-plan"><b>Plan per contract</b> Stop at $9.42 costs about ($943). Target at $28.27 makes about $942.</p><p class="oc-foot">Profit or loss for one contract (100 shares), from an options pricing model that holds implied volatility flat and includes time decay. An estimate, not a prediction. Parentheses mean a loss.</p></aside>

- Third put: **BAC** Jan 15 $49 put, blocked by volume (35 today).
- Calls: nothing passes the tactical tier. Closest was **KO** Jan 15 $95 call, blocked by spread 4.4% and delta 0.64.

## Gapped Past Entry
- **ZS** up 6.5% to $255.03. Jan 15 $260 call break even 10% away, IV 61%. Dead.

## Dropped for spread
- JNJ $280C 10.7%, XLV $183C 12%, XLF $57C 6.1%, XLP $91C 5.9%, KO $97.50C 6.0%, WFC $82.50P 5.3%, PFE $29P 6.9%, SLB $50P 6.7%, XOM $160P 5.5%

## Rejected
- **DKS**: down 6.3% today, chain spread 12%.
- **ADSK**, **DE**: chains dead (spread 13% to 28%).
- **PLTR**, **INTC**: Dec 11 puts, spread 13% and 14%, open interest under 1,000.

SPY sits right on its 200 day. A close above $733.34 reopens Core calls.

</div>
