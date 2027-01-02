# Stage 5 model

Updated 2027-01-02T00:19:34Z. Rule `model-v3` (docs/stage5.md on the code branch), written down before any model was trained. Every candidate is scored once, by the LightGBM model of the week it was flagged in (trained on the labels available before that week began, recent ones weighted more), and the score goes into the prospective log `model/predictions.csv`. **crash**: a close 40% or more below the flag price within 10 sessions (the avoid signal, first). **pump**: Stage 4's pump label. A candidate is flagged when its score is at least twice the base rate.

## This week's models (week of 2026-12-28)

| Target | Status | Trained on | Positives | Base rate | Flag at | Feature groups |
|---|---|---|---|---|---|---|
| crash | trained | 1738 rows | 47 | 6.6% | 13% | text, llm, price_volume, filings, technical |
| pump | trained | 1738 rows | 12 | 1.7% | 3.4% | chatter, text, llm, price_volume, size, short_interest, filings, history, technical |

What this week's crash model leans on (share of split gain): `volatility_20d` 27%, `pct_from_52w_high` 20%, `ret_20d` 5%, `move_since_close` 4%, `length_log` 4%, `dollar_vol_log` 3%, `off_high` 3%, `days_since_report` 3%.

What this week's pump model leans on (share of split gain): `volatility_20d` 13%, `pct_from_52w_high` 12%, `institution_pct` 8%, `length_log` 7%, `rel_vol_today_log` 5%, `report_hard_news` 5%, `max_ret_20d` 4%, `runners_breadth` 4%.

## Latest candidates (last 7 days)

No candidates scored in the last 7 days.

## Development walk-forward (flags before 2027-01-04)

Each development week replayed exactly as it would have run: its model trained only on labels available before the week began, scoring that week's candidates. Results count candidates whose label has settled.

### crash

| Candidates | n | Positives | Base rate | Flagged | Precision | Recall | F1 | Lift | AP | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| all candidates | 291 | 20 | 6.9% | 31 | 48% | 75% | 0.59 | 7.0x | 0.67 | 0.90 |
| low float runner | 9 | 4 | 44% | 7 | 57% | 100% | 0.73 | 1.3x | 1.00 | 1.00 |
| other | 282 | 16 | 5.7% | 24 | 46% | 69% | 0.55 | 8.1x | 0.57 | 0.89 |
| pump types together | 9 | 4 | 44% | 7 | 57% | 100% | 0.73 | 1.3x | 1.00 | 1.00 |
| weeks of 2026-11-02 to 2026-11-16 | 193 | 13 | 6.7% | 19 | 47% | 69% | 0.56 | 7.0x | 0.66 | 0.89 |
| weeks of 2026-11-23 to 2026-11-30 | 63 | 3 | 4.8% | 9 | 33% | 100% | 0.50 | 7.0x | 1.00 | 1.00 |
| weeks of 2026-12-07 to 2026-12-14 | 35 | 4 | 11% | 3 | 100% | 75% | 0.86 | 8.8x | 0.85 | 0.95 |

| Model | AP | Precision | Recall | F1 |
|---|---|---|---|---|
| all groups | 0.67 | 48% | 75% | 0.59 |
| deployed (pruned; picked on these weeks) | 0.69 | 31% | 80% | 0.45 |
| market only | 0.65 | 44% | 70% | 0.54 |
| social only | 0.43 | 50% | 55% | 0.52 |

| Robustness check | Result | Detail |
|---|---|---|
| beats the base rate | pass | precision 48% vs base rate 6.9%; AP 0.67 |
| separate periods | pass | precision 47% vs 6.7%; precision 33% vs 4.8%; precision 100% vs 11% |
| per pump type | not enough data | needs 5 positives in a pump type |
| beats the control group | pass | flagged 48% vs their controls 4.8% |
| survives slippage | pass | flagged mean 10-session return -34.2% vs unflagged -4.1% (needs -3% or lower) |

Verdict: **not robust yet** (some checks need more labels).

Feature groups (AP with all groups 0.67; without each: chatter 0.68, text 0.66, llm 0.67, price_volume 0.64, size 0.70, short_interest 0.69, filings 0.64, history 0.67, technical 0.67). Pruned as weak: chatter, size, short_interest, history.

### pump

| Candidates | n | Positives | Base rate | Flagged | Precision | Recall | F1 | Lift | AP | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| all candidates | 97 | 1 | 1.0% | 3 | 0% | 0% | 0.00 | 0.0x | 0.07 | 0.86 |
| low float runner | 4 | 0 | 0% | 1 | 0% | - | - | - | - | - |
| other | 93 | 1 | 1.1% | 2 | 0% | 0% | 0.00 | 0.0x | 0.08 | 0.88 |
| pump types together | 4 | 0 | 0% | 1 | 0% | - | - | - | - | - |
| weeks of 2026-11-23 to 2026-11-30 | 63 | 1 | 1.6% | 3 | 0% | 0% | 0.00 | 0.0x | 0.09 | 0.84 |
| weeks of 2026-12-07 to 2026-12-07 | 22 | 0 | 0% | 0 | - | - | - | - | - | - |
| weeks of 2026-12-14 to 2026-12-14 | 12 | 0 | 0% | 0 | - | - | - | - | - | - |

| Model | AP | Precision | Recall | F1 |
|---|---|---|---|---|
| all groups | 0.07 | 0% | 0% | 0.00 |
| market only | 0.10 | 0% | 0% | 0.00 |
| social only | 0.17 | 0% | 0% | 0.00 |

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
