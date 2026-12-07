# Paper trading rule (`paper-v2`)

`paper-v2` (2026-12-07, below) changed only the short-sale restriction. `paper-v1` was written down on 2026-10-07, before any model was trained and before any Stage 3 outcome or Stage 4 label row was
opened, so the trades can't be fitted to results. Change it only as a new version written here first, with the
reason. Research behind each choice: `research/trading-risk-findings.md` in the project files.

No real money, ever. The simulator runs in GitHub Actions on Stage 3's daily bars (`track/daily.csv`), needs no
broker account, and is built once the first crash models exist. It starts trading (Phase 2 of the brief's plan) only
after the crash model passes its five robustness checks on the development replay (docs/stage5.md); until then
Phase 1, the prospective log `model/predictions.csv`, is the only output.

## The trade

The evidence (Robinhood herding, OTC tweet spikes, small-cap gap-ups) says attention spikes give back part of the
move within days, so the trade is a short after the spike has started to fail, held at most 10 sessions.

| | Rule |
|---|---|
| Which candidates | flagged by the crash model (score at least twice the base rate, docs/stage5.md); listed (not OTC); price $1 or more at entry; 20-day average dollar volume $1M or more |
| Entry | the open of the session after the first red day: the first session among sessions 0-5 after the flag (session 0 = the flag's own session if it hadn't closed yet) whose close is below the close before it. No red day by session 5 means no trade |
| Short-sale restriction (`paper-v2`) | SSR (SEC Rule 201) is in force at a session's open when the session before it fell 10% or more below its own previous close (low vs that close). If SSR is in force at the planned entry, the entry moves to the open of the next session without it, at most 3 sessions after the red day; otherwise no trade. The stop is then the highest high from the flag to the session before entry |
| Stop (upper barrier) | the highest high from the flag to the entry; a trade whose stop would be more than 30% above the entry is skipped |
| Profit target (lower barrier) | 30% below the entry |
| Time exit (vertical barrier) | the close of session 10 after entry |
| Fills | at the barrier price, or at the session's open if it opens beyond the barrier (gaps and halts are paid in full); if one session reaches both the stop and the target, the stop counts |

## Sizing and limits

| | Rule |
|---|---|
| Paper equity | $100,000 at the start |
| Risk per trade | 0.5% of current equity: shares = 0.005 x equity / (stop - entry), rounded down |
| Position cap | 5% of equity, and 1% of the stock's 20-day average dollar volume |
| Portfolio caps | at most 5 open shorts, at most 25% of equity short in total, one position per stock; a trade that would break a cap is skipped, not shrunk |
| Circuit breaker | no new entries once equity is 10% below its peak, until shouvik reviews it |
| Not in `paper-v1` | Kelly sizing and sizing by model score; considered after 100 paper trades, as `paper-v2` |

## Costs

| | Base case | Stress |
|---|---|---|
| Slippage, round trip | 2% of entry value | 3%, and 5% |
| Borrow fee | 50% a year on the entry value, per calendar day held | 200% a year |
| Commission | 0 | 0 |

If a free daily borrow-fee source becomes part of the data (the Interactive Brokers short-stock file is the
candidate), its fee replaces the base case and the stress stays at 200%.

## How it is judged (Phase 3)

- The same rule, unchanged, on candidates the model didn't flag and on the matched controls (Stage 2), so the result
  shows whether the model adds anything beyond "short anything that spiked".
- Reported per trade: expectancy after costs, hit rate, profit factor; for the account: worst drawdown and the
  Sharpe ratio, deflated for the three cost cases tried.
- **Profitable** only if, with at least 30 trades: expectancy is positive under 3% slippage and 200% borrow, and
  beats both comparison groups. Fewer than 30 trades is "not enough data yet", not a failure.
- Trades on hold-out candidates (flagged from 2027-01-04) are reported separately, once, with the model's hold-out
  evaluation.

## Changes

### `paper-v2` (2026-12-07)

`paper-v1` skipped every trade with SSR in force at entry. The first run of the simulator (2026-12-07, all trades
still shadow) skipped 20 of the 28 flagged candidates for that reason: a stock that is crashing usually falls 10% on
its red day, so the rule threw away the names the model is best at. Rule 201 doesn't forbid shorting; it lasts the
rest of the trigger day and the next day, so waiting it out is the realistic trade. shouvik chose this on a decision
card. What had been seen: the counts of skipped trades by reason, the one flagged shadow trade (SNDK, stopped out)
and the shadow results of the comparison groups. No return of any SSR-skipped trade had been worked out or looked at.

## How the code reads the rule (`paper.py`, 2026-12-07)

Added when the simulator was built, after the first crash models existed. None of it changes a rule above.

- Candidates come from the prospective log (`model/predictions.csv`): each one's first crash score; "flagged" is the
  log's own flag. Candidates whose week had no model are in neither group.
- Sessions are Stage 3's `k` (docs/stage3.md): session 0 is `k = 1` when the flag came during that session, so the
  red day is looked for in `k` 1-6 then, `k` 1-5 otherwise. The close before session `k = 1` is Stage 2's `last_close`.
- Prices are Stage 3's flag-time prices; the $1 check uses the actual price (`open x adj_factor`). If the entry opens
  at or above the run's high there is no sensible stop, so the trade is skipped.
- The entry session is the first of the 10; if tracking ends first, the trade is covered at the last close recorded.
- The account's equity, peak and circuit breaker move when trades close (realized, base costs). Position caps shrink
  a trade; portfolio caps skip it.
- "Matched controls" are the Stage 2 controls of the flagged candidates. Comparison groups are judged per trade, with
  no account limits.
- The gate: each `model` run writes `model/robust.json`; the first day it says the crash model is robust is kept in
  `paper/state.json`. Trades entered from that day are `paper`; earlier ones are `shadow` and are shown but never
  judged. The verdict compares mean net return per trade under the stress costs.
- Hold-out trades are not worked out at all until `model/holdout.md` exists.
- Outputs (`data` branch, rebuilt by every `model` run): `paper/trades.csv`, `paper/README.md`, `paper/state.json`.
