# Stage 5 model

Updated 2026-12-18T00:16:27Z. Rule `model-v3` (docs/stage5.md on the code branch), written down before any model was trained. Every candidate is scored once, by the LightGBM model of the week it was flagged in (trained on the labels available before that week began, recent ones weighted more), and the score goes into the prospective log `model/predictions.csv`. **crash**: a close 40% or more below the flag price within 10 sessions (the avoid signal, first). **pump**: Stage 4's pump label. A candidate is flagged when its score is at least twice the base rate.

## This week's models (week of 2026-12-14)

| Target | Status | Trained on | Positives | Base rate | Flag at | Feature groups |
|---|---|---|---|---|---|---|
| crash | trained | 1567 rows | 44 | 6.8% | 14% | chatter, text, llm, price_volume, size, short_interest, filings, history, technical |
| pump | trained | 1567 rows | 11 | 1.7% | 3.4% | chatter, text, llm, price_volume, size, short_interest, filings, history, technical |

What this week's crash model leans on (share of split gain): `volatility_20d` 27%, `pct_from_52w_high` 12%, `float_log` 4%, `move_since_close` 4%, `ret_20d` 4%, `days_since_report` 3%, `max_ret_20d` 3%, `length_log` 3%.

What this week's pump model leans on (share of split gain): `volatility_20d` 19%, `institution_pct` 9%, `pct_from_52w_high` 7%, `max_ret_20d` 6%, `report_hard_news` 5%, `move_since_close` 5%, `ret_1d` 4%, `vol_60m_rel` 4%.

## Latest candidates (last 7 days)

Scores as logged when each candidate was first seen; flagged ones in bold. The LLM column gives the shares of the posts shown that are about the company, pitch it, warn about it and state a company event (counted only when its quote checks out).

| Flagged (UTC) | Ticker | Archetype | Crash risk | Pump risk | LLM about / pitch / warning / event | What the chatter was about |
|---|---|---|---|---|---|---|
| 2026-12-17 13:36 | MRNA | other | 1.7% | 0.1% | 100% / 0% / 0% / 4.3% | Chatter discusses a sudden price surge driven by a cancer vaccine partnership with Merck, with mixed reactions ranging from excitement to skepticism. |
| 2026-12-17 10:56 | OLB | other | **17%** | 0.5% | 100% / 10% / 0% / 0% | Users discuss OLB's price surge, potential targets, and link it to ATM suspension news. |
| 2026-12-17 00:55 | JPM | other | 0.1% | 0.0% | 100% / 0% / 0% / 0% | Users discuss a specific JPM settlement lawsuit and speculate on stock price movements. |
| 2026-12-17 00:55 | MRVL | other | 2.5% | 0.1% | 100% / 50% / 0% / 0% | Users discuss MRVL stock in relation to a movie titled 'Doomsday', with mixed bullish and bearish sentiments. |
| 2026-12-17 00:44 | BZAI | other | **24%** | 3.1% | 100% / 0% / 0% / 0% | Users discuss BZAI price movement, volume, and express bullish optimism without specific company events. |
| 2026-12-17 00:44 | NYT | other | 0.0% | 0.0% | 0% / 0% / 0% / 0% | All documents discuss the New York Times Company's reporting on NVIDIA CEO Jensen Huang, not the stock itself. |
| 2026-12-16 00:51 | ANT | other | 1.1% | 0.0% | 100% / 7.5% / 10% / 0% | Chatter discusses ANT price movements, alleging manipulation by Leopold, and speculating on future targets. |
| 2026-12-16 00:51 | BYND | other | 1.7% | 0.3% | 100% / 2.9% / 2.9% / 0% | Mixed chatter on BYND includes bullish squeeze talk, bearish debt warnings, and general price discussion. |
| 2026-12-16 00:51 | EWY | other | 1.7% | 0.9% | 100% / 0% / 0% / 12% | Users discuss EWY's large overnight drop, attributing it to an ex-dividend event rather than a crash. |
| 2026-12-16 00:51 | INTC | other | 0.4% | 0.0% | 100% / 0% / 0% / 0% | Users discuss INTC price drops, bearish sentiment, and short positions, with no specific company events mentioned. |
| 2026-12-15 01:07 | ASTS | other | 0.5% | 0.1% | 100% / 0% / 15% / 0% | Users discuss ASTS performance, express skepticism about launches, and warn of potential scams or dumps. |
| 2026-12-15 01:07 | GLD | other | 0.5% | 0.0% | 100% / 0% / 0% / 0% | Users express extreme bearish sentiment, discussing shorting strategies and predicting continued price drops for GLD. |
| 2026-12-14 21:43 | ORCL | other | 0.4% | 0.0% | 100% / 0% / 10% / 2.5% | Users discuss ORCL earnings, express skepticism about the stock, and warn of a potential pump-and-dump scheme. |
| 2026-12-12 01:34 | AMZN | other | 0.1% | 0.0% | 100% / 0% / 0% / 0% | Mixed chatter on AMZN ranging from bullish buy recommendations to bearish concerns about cash flow and spending. |
| 2026-12-12 01:34 | GOOGL | other | 0.2% | 0.0% | 100% / 0% / 0% / 0% | Users express extreme bearish sentiment, complaining about price drops, losses, and the stock's poor performance. |
| 2026-12-12 01:34 | NBIS | other | 2.8% | 0.2% | 100% / 0% / 10% / 0% | Users express extreme bearishness, calling the stock a scam, garbage, and predicting a drop to zero. |
| 2026-12-12 01:34 | NFLX | other | 0.2% | 0.0% | 100% / 0% / 0% / 0% | Users discuss NFLX price movements, speculate on AI and World Cup events, and express mixed bullish and bearish opinions. |
| 2026-12-12 01:34 | PFG | other | 0.1% | 0.0% | 100% / 0% / 0% / 50% | Users discuss a major cybersecurity outage affecting Principal Financial Group's 401(k) access, speculating on bankruptcy and selling puts. |
| 2026-12-12 01:12 | CRWV | other | 1.1% | 0.1% | 100% / 0% / 5.6% / 0% | Users discuss CoreWeave's financial risks, potential bankruptcy, and debt issues while some express bearish views. |
| 2026-12-12 01:12 | IREN | other | 1.3% | 0.3% | 100% / 0% / 0% / 0% | Users discuss IREN's price decline, express bearish views, and compare it to other stocks without specific corporate events. |
| 2026-12-12 01:04 | GOOG | other | 0.2% | 0.0% | 100% / 2.5% / 5.0% / 0% | Mixed chatter on GOOG ranging from bearish warnings about dilution and AI spending to bullish undervaluation arguments and price targets. |
| 2026-12-12 01:04 | TLT | other | 0.1% | 0.0% | 100% / 0% / 0% / 0% | Users discuss holding TLT long, mention yield drops, and note bearish chart patterns. |
| 2026-12-11 17:14 | DELL | other | 0.6% | 0.1% | 100% / 9.1% / 0% / 0% | Users discuss DELL's price drop, joke about Michael Dell, and speculate on a rebound. |
| 2026-12-11 03:05 | TQQQ | other | 5.5% | 0.4% | 100% / 0% / 0% / 0% | Users discuss TQQQ positions, express bearish views, and joke about a reverse split. |
| 2026-12-11 00:50 | AMC | other | 0.2% | 0.0% | 100% / 0% / 0% / 0% | Users discuss AMC stock performance, express bullish sentiment, and make jokes about working at the company. |
| 2026-12-11 00:50 | AVGO | other | 0.3% | 0.0% | 100% / 0% / 0% / 0% | Chatter discusses AVGO's unusual performance relative to peers, with mixed opinions on earnings and market manipulation. |
| 2026-12-11 00:50 | BYND | low float runner | 2.3% | 0.7% | 100% / 42% / 0% / 0% | Users discuss a massive price rally and set price targets for BYND. |
| 2026-12-11 00:50 | IBKR | other | 0.0% | 0.0% | 100% / 0% / 0% / 0% | Users discuss Interactive Brokers Group as a broker platform, comparing it to competitors like Schwab and Robinhood. |
| 2026-12-11 00:50 | MOBX | low float runner | **78%** | 0.5% | 100% / 18% / 0% / 0% | Users discuss MOBX price targets, breakout levels, and express bullish optimism about potential gains. |
| 2026-12-11 00:50 | SGOV | other | 0.1% | 0.0% | 100% / 13% / 0% / 0% | Users discuss SGOV as a safe-haven asset and cash alternative, with some urging others to buy. |

## Development walk-forward (flags before 2027-01-04)

Each development week replayed exactly as it would have run: its model trained only on labels available before the week began, scoring that week's candidates. Results count candidates whose label has settled.

### crash

| Candidates | n | Positives | Base rate | Flagged | Precision | Recall | F1 | Lift | AP | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| all candidates | 243 | 17 | 7.0% | 28 | 46% | 76% | 0.58 | 6.6x | 0.72 | 0.91 |
| low float runner | 8 | 4 | 50% | 7 | 57% | 100% | 0.73 | 1.1x | 1.00 | 1.00 |
| other | 235 | 13 | 5.5% | 21 | 43% | 69% | 0.53 | 7.7x | 0.61 | 0.88 |
| pump types together | 8 | 4 | 50% | 7 | 57% | 100% | 0.73 | 1.1x | 1.00 | 1.00 |
| weeks of 2026-11-02 to 2026-11-09 | 148 | 11 | 7.4% | 13 | 62% | 73% | 0.67 | 8.3x | 0.69 | 0.89 |
| weeks of 2026-11-16 to 2026-11-23 | 62 | 3 | 4.8% | 10 | 20% | 67% | 0.31 | 4.1x | 0.74 | 0.94 |
| weeks of 2026-11-30 to 2026-12-07 | 33 | 3 | 9.1% | 5 | 60% | 100% | 0.75 | 6.6x | 1.00 | 1.00 |

| Model | AP | Precision | Recall | F1 |
|---|---|---|---|---|
| all groups | 0.72 | 46% | 76% | 0.58 |
| market only | 0.71 | 45% | 82% | 0.58 |
| social only | 0.36 | 45% | 53% | 0.49 |

| Robustness check | Result | Detail |
|---|---|---|
| beats the base rate | pass | precision 46% vs base rate 7.0%; AP 0.72 |
| separate periods | pass | precision 62% vs 7.4%; precision 20% vs 4.8%; precision 60% vs 9.1% |
| per pump type | not enough data | needs 5 positives in a pump type |
| beats the control group | pass | flagged 42% vs their controls 5.8% |
| survives slippage | pass | flagged mean 10-session return -32.0% vs unflagged -5.9% (needs -3% or lower) |

Verdict: **not robust yet** (some checks need more labels).

Feature groups: all used; weak groups are pruned once the replay holds 20 positive candidates (17 so far).

### pump

| Candidates | n | Positives | Base rate | Flagged | Precision | Recall | F1 | Lift | AP | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| all candidates | 59 | 1 | 1.7% | 3 | 0% | 0% | 0.00 | 0.0x | 0.09 | 0.83 |
| low float runner | 2 | 0 | 0% | 1 | 0% | - | - | - | - | - |
| other | 57 | 1 | 1.8% | 2 | 0% | 0% | 0.00 | 0.0x | 0.11 | 0.86 |
| pump types together | 2 | 0 | 0% | 1 | 0% | - | - | - | - | - |
| weeks of 2026-11-23 to 2026-11-30 | 53 | 1 | 1.9% | 3 | 0% | 0% | 0.00 | 0.0x | 0.10 | 0.83 |
| weeks of 2026-12-07 to 2026-12-07 | 5 | 0 | 0% | 0 | - | - | - | - | - | - |
| weeks of 2026-12-14 to 2026-12-14 | 1 | 0 | 0% | 0 | - | - | - | - | - | - |

| Model | AP | Precision | Recall | F1 |
|---|---|---|---|---|
| all groups | 0.09 | 0% | 0% | 0.00 |
| market only | 0.11 | 0% | 0% | 0.00 |
| social only | 0.33 | - | 0% | - |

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
