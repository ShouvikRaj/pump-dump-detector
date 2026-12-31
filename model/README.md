# Stage 5 model

Updated 2026-12-31T00:12:34Z. Rule `model-v3` (docs/stage5.md on the code branch), written down before any model was trained. Every candidate is scored once, by the LightGBM model of the week it was flagged in (trained on the labels available before that week began, recent ones weighted more), and the score goes into the prospective log `model/predictions.csv`. **crash**: a close 40% or more below the flag price within 10 sessions (the avoid signal, first). **pump**: Stage 4's pump label. A candidate is flagged when its score is at least twice the base rate.

## This week's models (week of 2026-12-28)

| Target | Status | Trained on | Positives | Base rate | Flag at | Feature groups |
|---|---|---|---|---|---|---|
| crash | trained | 1738 rows | 47 | 6.6% | 13% | chatter, text, llm, price_volume, size, short_interest, filings, history, technical |
| pump | trained | 1738 rows | 12 | 1.7% | 3.4% | chatter, text, llm, price_volume, size, short_interest, filings, history, technical |

What this week's crash model leans on (share of split gain): `volatility_20d` 21%, `pct_from_52w_high` 13%, `turnover_last` 9%, `float_log` 6%, `ret_20d` 4%, `move_since_close` 4%, `length_log` 3%, `days_since_report` 3%.

What this week's pump model leans on (share of split gain): `volatility_20d` 13%, `pct_from_52w_high` 12%, `institution_pct` 8%, `length_log` 7%, `rel_vol_today_log` 5%, `report_hard_news` 5%, `max_ret_20d` 4%, `runners_breadth` 4%.

## Latest candidates (last 7 days)

No candidates scored in the last 7 days.

## Development walk-forward (flags before 2027-01-04)

Each development week replayed exactly as it would have run: its model trained only on labels available before the week began, scoring that week's candidates. Results count candidates whose label has settled.

### crash

| Candidates | n | Positives | Base rate | Flagged | Precision | Recall | F1 | Lift | AP | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| all candidates | 286 | 19 | 6.6% | 30 | 47% | 74% | 0.57 | 7.0x | 0.68 | 0.90 |
| low float runner | 9 | 4 | 44% | 7 | 57% | 100% | 0.73 | 1.3x | 1.00 | 1.00 |
| other | 277 | 15 | 5.4% | 23 | 43% | 67% | 0.53 | 8.0x | 0.57 | 0.88 |
| pump types together | 9 | 4 | 44% | 7 | 57% | 100% | 0.73 | 1.3x | 1.00 | 1.00 |
| weeks of 2026-11-02 to 2026-11-16 | 193 | 13 | 6.7% | 19 | 47% | 69% | 0.56 | 7.0x | 0.66 | 0.89 |
| weeks of 2026-11-23 to 2026-11-30 | 63 | 3 | 4.8% | 9 | 33% | 100% | 0.50 | 7.0x | 1.00 | 1.00 |
| weeks of 2026-12-07 to 2026-12-14 | 30 | 3 | 10% | 2 | 100% | 67% | 0.80 | 10.0x | 0.81 | 0.95 |

| Model | AP | Precision | Recall | F1 |
|---|---|---|---|---|
| all groups | 0.68 | 47% | 74% | 0.57 |
| market only | 0.66 | 44% | 74% | 0.55 |
| social only | 0.39 | 48% | 53% | 0.50 |

| Robustness check | Result | Detail |
|---|---|---|
| beats the base rate | pass | precision 47% vs base rate 6.6%; AP 0.68 |
| separate periods | pass | precision 47% vs 6.7%; precision 33% vs 4.8%; precision 100% vs 10% |
| per pump type | not enough data | needs 5 positives in a pump type |
| beats the control group | pass | flagged 45% vs their controls 5.2% |
| survives slippage | pass | flagged mean 10-session return -32.8% vs unflagged -4.1% (needs -3% or lower) |

Verdict: **not robust yet** (some checks need more labels).

Feature groups: all used; weak groups are pruned once the replay holds 20 positive candidates (19 so far).

### pump

| Candidates | n | Positives | Base rate | Flagged | Precision | Recall | F1 | Lift | AP | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| all candidates | 91 | 1 | 1.1% | 3 | 0% | 0% | 0.00 | 0.0x | 0.08 | 0.87 |
| low float runner | 4 | 0 | 0% | 1 | 0% | - | - | - | - | - |
| other | 87 | 1 | 1.1% | 2 | 0% | 0% | 0.00 | 0.0x | 0.09 | 0.88 |
| pump types together | 4 | 0 | 0% | 1 | 0% | - | - | - | - | - |
| weeks of 2026-11-23 to 2026-11-30 | 63 | 1 | 1.6% | 3 | 0% | 0% | 0.00 | 0.0x | 0.09 | 0.84 |
| weeks of 2026-12-07 to 2026-12-07 | 22 | 0 | 0% | 0 | - | - | - | - | - | - |
| weeks of 2026-12-14 to 2026-12-14 | 6 | 0 | 0% | 0 | - | - | - | - | - | - |

| Model | AP | Precision | Recall | F1 |
|---|---|---|---|---|
| all groups | 0.08 | 0% | 0% | 0.00 |
| market only | 0.10 | 0% | 0% | 0.00 |
| social only | 0.25 | - | 0% | - |

| Robustness check | Result | Detail |
|---|---|---|
| beats the base rate | not enough data | 1 positives (needs 10) |
| separate periods | not enough data | needs 3 positives in each of three blocks of weeks |
| per pump type | not enough data | needs 5 positives in a pump type |
| beats the control group | not enough data | 3 flagged with settled controls (needs 10) |
| survives slippage | not enough data | 3 flagged with a 10-session return (needs 10) |

Verdict: **not robust yet** (some checks need more labels).

Feature groups: all used; weak groups are pruned once the replay holds 20 positive candidates (1 so far).

## Hold-out (flags from 2027-01-04)

Still locked, with 0 hold-out candidates so far. They are scored like any other, but their scores are not compared with their outcomes until collection has finished and every hold-out label has settled; then they are evaluated once, into `model/holdout.md`.
