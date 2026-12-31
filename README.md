<div align="center">

# Hutchins Market Research

**A daily research desk for single leg options, built to be tested and to say "no" most days.**

[![Live site](https://img.shields.io/badge/live%20site-open-1d4ed8?style=for-the-badge&labelColor=101828)](https://carolinehutchins05-prog.github.io/options-desk/)
[![Week ahead](https://img.shields.io/badge/this%20week-calendar-1d4ed8?style=for-the-badge&labelColor=101828)](https://carolinehutchins05-prog.github.io/options-desk/week-ahead/)
[![Best options](https://img.shields.io/badge/best%20options-today-1d4ed8?style=for-the-badge&labelColor=101828)](https://carolinehutchins05-prog.github.io/options-desk/best-options/)
[![Backtest](https://img.shields.io/badge/backtest-S%26P%20500-1d4ed8?style=for-the-badge&labelColor=101828)](https://carolinehutchins05-prog.github.io/options-desk/research/backtest.html)

<img src="docs/home.png" alt="The Hutchins Market Research front page" width="760">

</div>

## What it is

Every weekday automated runs screen the market for liquid, trend aligned options, then publish what passed, what failed and why. Most days nothing clears, and that is the intended result. Nothing here is a trade recommendation, it is a public research log.

| Run | Time, ET | Output |
|---|---|---|
| News, sectors and options flow | 7:10 | Market digest, a call on each sector, and new options positions confirmed by open interest |
| Premarket plan | 8:25 | Candidates with trend check, dated catalyst and a provisional contract |
| Live verdict | 9:50 | The same candidates regraded on live chains, with entry, stop and target |
| Intraday refresh | 10:30, 12:00, 1:30, 2:00, 3:15 | Picks regraded at current prices, with fresh news and options flow |
| After the close | 4:20 | What large traders bought and sold |

When a contract clears every gate, its heading gets a **View more** card that shows the dollar gain or loss for one contract at a range of stock moves.

## The rules today

Fourteen gates, all of which must pass. The reason behind each one is on the [methodology page](https://carolinehutchins05-prog.github.io/options-desk/methodology).

- **Core calls** only while the S&P 500 is above its 200 day average. Puts are tactical only, short and small.
- **Trend:** price above a rising 50 day average, RSI between 45 and 70, no 52 week high in the last three sessions.
- **Contract:** 45 to 60 days to expiry, delta 0.50 to 0.55, spread 3% of the mark or less, open interest 1,000 or more, volume 500 or more, bid and ask size 20 or more.
- **Event risk:** no earnings report inside the holding window. A report later but before expiry is flagged, and the plan is to sell first.
- **Plan for every idea:** buy a longer dated contract, then sell within about three to five trading days, at plus 50%, or at a stop 50% down.
- **Best Options board:** every day the most liquid calls and puts are ranked by estimated return on a normal move, after the spread.

## Tested against the S&P 500

The rules were backtested on 503 S&P 500 stocks over ten years, with the index as the benchmark. The honest summary:

- The trend gate alone matched the index, so it is a filter and not an edge.
- Trend based puts lost money in both halves of the sample, so puts are tactical only and kept small.
- After costs the calls come out near breakeven, and the spread is what decides it.
- The current rules shrink the worst trades and lose less, but the gain is small and not proven.

Option prices in the test are modeled, because free historical option chains do not exist. The write up lists every limit. Code and results are in [`backtest/`](backtest).

## Best options

Every day the most liquid calls and puts are ranked by estimated return on a normal week of movement, after paying the spread, each with a sell plan.

<img src="docs/best-options.png" alt="The Best Options board" width="760">

## Week ahead

A dashboard of the week's economic releases, earnings reports and how markets could react, refreshed every Sunday evening and Wednesday morning.

<img src="docs/week-ahead.png" alt="The Week Ahead dashboard" width="760">

## What is in the repo

| Path | What it is |
|---|---|
| `desk.py`, `home.template.html` | Builds the front page and daily log, with redaction |
| `methodology.md`, `research/` | The site pages |
| `archive/` | Every daily run, generated |
| `week-ahead.html`, `data/week.json` | The Week Ahead page and the data it is built from |
| `best-options.html`, `build_board.py` | The Best Options board and its builder |
| `backtest/` | Backtest code and results |
| `assets/` | Stylesheets |
| `publish.sh`, `publish_week.sh` | Publishers, with automatic redaction and a credential check |
| `build_week.py`, `options_card.py`, `clean_for_web.py` | Page builders |

Built with Jekyll on GitHub Pages and plain Python. No framework, no tracking.

## Privacy

The publishers strip anything about positions, holdings, sizing or accounts before writing a page, and refuse to push if they find an account number or credential. No position, account or portfolio data is published here.

## Not investment advice

A personal research log. Nothing here is a recommendation to buy or sell anything.
