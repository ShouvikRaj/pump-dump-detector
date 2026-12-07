# Paper trading

Updated 2026-12-07T04:58:41Z. Rule `paper-v1` (docs/paper-trading.md on the code branch), written down before any model was trained. Simulated shorts only: no broker, no money. Each trade: short at the open after the first red day within 5 sessions of a crash-model flag, stop at the run's high (at most 30% above entry), target 30% below, cover after 10 sessions; risk 0.5% of equity per trade.

**The crash model hasn't passed its five robustness checks yet**, so every trade below is a *shadow* trade: worked out by the same rule, shown so the machinery can be checked, but not part of the verdict.

Verdict: not enough data yet: 0 closed paper trades (needs 30).

## Shadow trades

Per trade, net of costs; the flagged row counts only trades the account took. Base: 2% slippage, 50% a year borrow; stress: 3% and 200%; heavy: 5% and 200%.

| Group | Closed | Open | Costs | Mean net | Hit rate | Profit factor | Sharpe per trade | Deflated |
|---|---|---|---|---|---|---|---|---|
| flagged | 1 | 0 | base | -4.1% | 0% | 0.00 | - | - |
|  |  |  | stress | -5.5% | 0% | 0.00 | - | - |
|  |  |  | heavy | -7.5% | 0% | 0.00 | - | - |
| unflagged | 112 | 14 | base | -0.4% | 31% | 0.90 | -0.04 | 1% |
|  |  |  | stress | -4.8% | 18% | 0.37 | -0.42 | 0% |
|  |  |  | heavy | -6.8% | 16% | 0.27 | -0.60 | 0% |
| controls | 12 | 0 | base | -3.3% | 25% | 0.23 | -0.60 | 1% |
|  |  |  | stress | -7.3% | 8% | 0.04 | -1.37 | 0% |
|  |  |  | heavy | -9.3% | 8% | 0.01 | -1.75 | 0% |

Account (flagged, base costs, from $100,000): equity $99,796 (-0.2%), worst drawdown 0.2%, 0 open, 0 skipped by the account's limits.

| Entry | Ticker | Entry price | Stop | Exit | Reason | Net (base) | Taken |
|---|---|---|---|---|---|---|---|
| 2026-11-18 | SNDK | 805.9 | 821.5 | 821.5 | stop | -4.1% | yes |

## No trade

Scored candidates (and controls) for which the rule gave no trade, and why.

| Group | Reason | Count |
|---|---|---|
| flagged | SSR in force | 20 |
| flagged | 20-day dollar volume under $1M | 2 |
| flagged | waiting for entry | 2 |
| flagged | waiting for bars | 2 |
| flagged | opened above the run's high | 1 |
| unflagged | SSR in force | 56 |
| unflagged | opened above the run's high | 14 |
| unflagged | waiting for bars | 13 |
| unflagged | 20-day dollar volume under $1M | 8 |
| unflagged | no red day | 4 |
| unflagged | waiting for entry | 4 |
| unflagged | waiting for a red day | 2 |
| unflagged | price under $1 | 1 |
| controls | 20-day dollar volume under $1M | 33 |
| controls | SSR in force | 2 |
| controls | price under $1 | 2 |
| controls | waiting for a red day | 2 |
| controls | waiting for entry | 2 |
| controls | waiting for bars | 2 |
| controls | no red day | 1 |
