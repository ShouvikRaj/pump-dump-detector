# Paper trading

Updated 2026-12-16T11:51:46Z. Rule `paper-v2` (docs/paper-trading.md on the code branch), written down before any model was trained. Simulated shorts only: no broker, no money. Each trade: short at the open after the first red day (later if the short-sale restriction is in force) within 5 sessions of a crash-model flag, stop at the run's high (at most 30% above entry), target 30% below, cover after 10 sessions; risk 0.5% of equity per trade.

**The crash model hasn't passed its five robustness checks yet**, so every trade below is a *shadow* trade: worked out by the same rule, shown so the machinery can be checked, but not part of the verdict.

Verdict: not enough data yet: 0 closed paper trades (needs 30).

## Shadow trades

Per trade, net of costs; the flagged row counts only trades the account took. Base: 2% slippage, 50% a year borrow; stress: 3% and 200%; heavy: 5% and 200%.

| Group | Closed | Open | Costs | Mean net | Hit rate | Profit factor | Sharpe per trade | Deflated |
|---|---|---|---|---|---|---|---|---|
| flagged | 7 | 1 | base | -3.8% | 29% | 0.67 | -0.17 | 28% |
|  |  |  | stress | -7.0% | 29% | 0.49 | -0.32 | 19% |
|  |  |  | heavy | -9.0% | 29% | 0.40 | -0.41 | 14% |
| unflagged | 170 | 31 | base | -0.6% | 31% | 0.88 | -0.05 | 0% |
|  |  |  | stress | -4.6% | 18% | 0.40 | -0.39 | 0% |
|  |  |  | heavy | -6.6% | 16% | 0.29 | -0.56 | 0% |
| controls | 16 | 4 | base | -4.3% | 19% | 0.15 | -0.74 | 0% |
|  |  |  | stress | -7.6% | 6% | 0.03 | -1.41 | 0% |
|  |  |  | heavy | -9.6% | 6% | 0.01 | -1.78 | 0% |

Account (flagged, base costs, from $100,000): equity $98,705 (-1.3%), worst drawdown 1.8%, 1 open, 1 skipped by the account's limits.

| Entry | Ticker | Entry price | Stop | Exit | Reason | Net (base) | Taken |
|---|---|---|---|---|---|---|---|
| 2026-12-11 | SOXS | 53.47 | 55.23 |  | open | - | yes |
| 2026-12-07 | LAES | 3.615 | 3.76 | 3.76 | stop | -6.1% | already short this stock |
| 2026-12-07 | LAES | 3.615 | 4.29 | 4.29 | stop | -21.8% | yes |
| 2026-11-30 | SNDK | 90.8 | 99 | 99 | stop | -11.4% | yes |
| 2026-11-20 | AAOI | 37.17 | 43.62 | 43.62 | stop | -20.7% | yes |
| 2026-11-19 | AIMD | 1.22 | 1.465 | 0.854 | target | +26.5% | yes |
| 2026-11-18 | SNDK | 805.9 | 821.5 | 821.5 | stop | -4.1% | yes |
| 2026-11-09 | SOXL | 48 | 57.84 | 57.84 | stop | -22.6% | yes |
| 2026-11-06 | DAMD | 13.32 | 16.68 | 9.324 | target | +27.6% | yes |

## No trade

Scored candidates (and controls) for which the rule gave no trade, and why.

| Group | Reason | Count |
|---|---|---|
| flagged | SSR in force | 9 |
| flagged | price under $1 | 4 |
| flagged | opened above the run's high | 2 |
| flagged | 20-day dollar volume under $1M | 2 |
| flagged | stop more than 30% above entry | 2 |
| flagged | waiting for entry | 1 |
| unflagged | opened above the run's high | 18 |
| unflagged | stop more than 30% above entry | 10 |
| unflagged | 20-day dollar volume under $1M | 8 |
| unflagged | waiting for entry | 6 |
| unflagged | no red day | 4 |
| unflagged | waiting for bars | 4 |
| unflagged | SSR in force | 2 |
| unflagged | waiting for a red day | 2 |
| unflagged | price under $1 | 1 |
| controls | 20-day dollar volume under $1M | 35 |
| controls | price under $1 | 2 |
| controls | no red day | 1 |
