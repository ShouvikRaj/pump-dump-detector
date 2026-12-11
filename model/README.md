# Stage 5 model

Updated 2026-12-11T14:54:48Z. Rule `model-v3` (docs/stage5.md on the code branch), written down before any model was trained. Every candidate is scored once, by the LightGBM model of the week it was flagged in (trained on the labels available before that week began, recent ones weighted more), and the score goes into the prospective log `model/predictions.csv`. **crash**: a close 40% or more below the flag price within 10 sessions (the avoid signal, first). **pump**: Stage 4's pump label. A candidate is flagged when its score is at least twice the base rate.

## This week's models (week of 2026-12-07)

| Target | Status | Trained on | Positives | Base rate | Flag at | Feature groups |
|---|---|---|---|---|---|---|
| crash | trained | 1488 rows | 40 | 6.8% | 14% | chatter, text, llm, price_volume, size, short_interest, filings, history, technical |
| pump | trained | 1487 rows | 10 | 1.6% | 3.1% | chatter, text, llm, price_volume, size, short_interest, filings, history, technical |

What this week's crash model leans on (share of split gain): `volatility_20d` 26%, `pct_from_52w_high` 6%, `ret_20d` 6%, `days_since_report` 4%, `max_ret_20d` 4%, `move_since_close` 4%, `price_log` 4%, `length_log` 4%.

What this week's pump model leans on (share of split gain): `pct_from_52w_high` 21%, `off_high` 8%, `institution_pct` 8%, `volatility_20d` 8%, `gap_open` 7%, `vol_60m_rel` 5%, `reverse_splits_1y` 5%, `rel_vol_today_log` 4%.

## Latest candidates (last 7 days)

Scores as logged when each candidate was first seen; flagged ones in bold. The LLM column gives the shares of the posts shown that are about the company, pitch it, warn about it and state a company event (counted only when its quote checks out).

| Flagged (UTC) | Ticker | Archetype | Crash risk | Pump risk | LLM about / pitch / warning / event | What the chatter was about |
|---|---|---|---|---|---|---|
| 2026-12-11 03:05 | TQQQ | other | 5.5% | 0.4% | 100% / 0% / 0% / 0% | Users discuss TQQQ positions, express bearish views, and joke about a reverse split. |
| 2026-12-11 00:50 | AMC | other | 0.2% | 0.0% | 100% / 0% / 0% / 0% | Users discuss AMC stock performance, express bullish sentiment, and make jokes about working at the company. |
| 2026-12-11 00:50 | AVGO | other | 0.3% | 0.0% | 100% / 0% / 0% / 0% | Chatter discusses AVGO's unusual performance relative to peers, with mixed opinions on earnings and market manipulation. |
| 2026-12-11 00:50 | BYND | low float runner | 2.3% | 0.7% | 100% / 42% / 0% / 0% | Users discuss a massive price rally and set price targets for BYND. |
| 2026-12-11 00:50 | IBKR | other | 0.0% | 0.0% | 100% / 0% / 0% / 0% | Users discuss Interactive Brokers Group as a broker platform, comparing it to competitors like Schwab and Robinhood. |
| 2026-12-11 00:50 | MOBX | low float runner | **78%** | 0.5% | 100% / 18% / 0% / 0% | Users discuss MOBX price targets, breakout levels, and express bullish optimism about potential gains. |
| 2026-12-11 00:50 | SGOV | other | 0.1% | 0.0% | 100% / 13% / 0% / 0% | Users discuss SGOV as a safe-haven asset and cash alternative, with some urging others to buy. |
| 2026-12-10 00:39 | GME | other | 0.0% | 0.0% | 100% / 0% / 0% / 0% | Users discuss GME's Bitcoin exit, past squeeze, and current subreddit moderation rules regarding positive news. |
| 2026-12-08 00:47 | IBKR | other | 0.1% | 0.0% | 100% / 0% / 0% / 0% | Users discuss IBKR app glitches, market hours confusion, and liquidity issues, with no mention of the stock itself. |
| 2026-12-08 00:47 | LULU | other | 0.1% | 0.0% | 100% / 0% / 0% / 0% | Users discuss LULU earnings, express bearish views, and make unrelated jokes about the brand. |
| 2026-12-08 00:47 | NYT | other | 0.1% | 0.0% | 100% / 0% / 0% / 0% | Users discuss NYT's journalism, political bias, and relationship with Nvidia, with no specific stock events or purchase pitches. |
| 2026-12-08 00:47 | STRC | other | 0.2% | 0.0% | 100% / 0% / 0% / 7.1% | Users discuss MSTR's sale of common stock to buy back STRC preferred shares and Bitcoin, debating the financial implications. |
| 2026-12-06 00:54 | ECC | other | 0.4% | 0.0% | 0% / 0% / 0% / 0% | All documents discuss cryptographic vulnerabilities in ECC encryption related to Bitcoin, not the stock Eagle Point Credit Company. |
| 2026-12-06 00:45 | DJT | other | 6.9% | 0.1% | 100% / 0% / 0% / 33% | Users discuss DJT's Bitcoin-backed loans, margin calls, and potential liquidation risks. |
| 2026-12-05 01:01 | ASTS | other | 1.6% | 0.1% | 100% / 6.7% / 0% / 0% | Users discuss ASTS losses, meme status, and potential rallies without specific company events. |
| 2026-12-05 00:55 | AMD | other | 7.4% | 0.1% | 100% / 0% / 0% / 0% | Chatter focuses on AMD's stock price drop, comparisons to Nvidia, and speculation about insider selling and AI chip deals. |
| 2026-12-05 00:55 | AVGO | other | 0.5% | 0.0% | 100% / 0% / 0% / 23% | Users discuss upcoming AVGO earnings, express bearish views on the stock, and speculate on AI sector volatility. |
| 2026-12-05 00:55 | GLD | other | 0.1% | 0.0% | 100% / 0% / 0% / 0% | Users discuss GLD price volatility, trade losses, and general market sentiment without specific company events. |
| 2026-12-05 00:55 | IBIT | other | 0.4% | 0.1% | 100% / 0% / 0% / 0% | Users discuss buying, selling, and holding IBIT calls and puts with mixed sentiment. |
| 2026-12-05 00:55 | META | other | 0.3% | 0.0% | 100% / 0% / 0% / 0% | Users discuss META price action, compare it to competitors like ANT, and express mixed opinions on its future value. |
| 2026-12-05 00:55 | NVDA | other | 7.3% | 0.3% | 100% / 0% / 0% / 7.5% | Chatter focuses on NVDA's 10-Q delay, CEO investigation, and potential regulatory issues amidst price volatility. |
| 2026-12-05 00:55 | RETO | other | **79%** | 1.7% | 100% / 0% / 4.5% / 0% | Users discuss a massive price drop and potential pump-and-dump scheme for RETO, with one post listing it as a major loser. |
| 2026-12-05 00:55 | SCHD | other | 0.1% | 0.1% | 100% / 0% / 0% / 0% | Users discuss owning SCHD as a long-term dividend investment and defensive strategy. |
| 2026-12-05 00:55 | SMCI | other | 0.7% | 0.0% | 100% / 0% / 0% / 0% | Users compare NVIDIA's recent issues to Super Micro Computer's past accounting scandals and filing delays. |
| 2026-12-05 00:55 | SOXS | other | **30%** | 2.8% | 100% / 0% / 0% / 0% | Users discuss trading SOXS, noting volatility, holding positions, and making jokes about the stock. |
| 2026-12-05 00:55 | VOO | other | 0.5% | 0.0% | 100% / 0% / 0% / 0% | Users discuss VOO as a safe, long-term investment alternative to gambling or active trading. |
| 2026-12-04 23:12 | VTI | other | 0.2% | 0.0% | 100% / 0% / 0% / 0% | Users discuss VTI as a safe, long-term index fund investment, contrasting it with riskier assets. |
| 2026-12-04 20:23 | ORCL | other | 0.5% | 0.0% | 100% / 0% / 0% / 0% | Chatter discusses ORCL price levels, potential CDS ETFs, and unrelated OpenAI news. |

## Development walk-forward (flags before 2027-01-04)

Each development week replayed exactly as it would have run: its model trained only on labels available before the week began, scoring that week's candidates. Results count candidates whose label has settled.

### crash

| Candidates | n | Positives | Base rate | Flagged | Precision | Recall | F1 | Lift | AP | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| all candidates | 210 | 15 | 7.1% | 24 | 46% | 73% | 0.56 | 6.4x | 0.68 | 0.90 |
| low float runner | 7 | 3 | 43% | 6 | 50% | 100% | 0.67 | 1.2x | 1.00 | 1.00 |
| other | 203 | 12 | 5.9% | 18 | 44% | 67% | 0.53 | 7.5x | 0.58 | 0.88 |
| pump types together | 7 | 3 | 43% | 6 | 50% | 100% | 0.67 | 1.2x | 1.00 | 1.00 |
| weeks of 2026-11-02 to 2026-11-09 | 148 | 11 | 7.4% | 13 | 62% | 73% | 0.67 | 8.3x | 0.69 | 0.89 |
| weeks of 2026-11-16 to 2026-11-23 | 61 | 3 | 4.9% | 10 | 20% | 67% | 0.31 | 4.1x | 0.74 | 0.94 |
| weeks of 2026-11-30 to 2026-11-30 | 1 | 1 | 100% | 1 | 100% | 100% | 1.00 | 1.0x | 1.00 | - |

| Model | AP | Precision | Recall | F1 |
|---|---|---|---|---|
| all groups | 0.68 | 46% | 73% | 0.56 |
| market only | 0.67 | 44% | 80% | 0.57 |
| social only | 0.32 | 41% | 47% | 0.44 |

| Robustness check | Result | Detail |
|---|---|---|
| beats the base rate | pass | precision 46% vs base rate 7.1%; AP 0.68 |
| separate periods | not enough data | needs 3 positives in each of three blocks of weeks |
| per pump type | not enough data | needs 5 positives in a pump type |
| beats the control group | pass | flagged 43% vs their controls 6.5% |
| survives slippage | pass | flagged mean 10-session return -35.3% vs unflagged -5.6% (needs -3% or lower) |

Verdict: **not robust yet** (some checks need more labels).

Feature groups: all used; weak groups are pruned once the replay holds 20 positive candidates (15 so far).

### pump

| Candidates | n | Positives | Base rate | Flagged | Precision | Recall | F1 | Lift | AP | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| all candidates | 24 | 0 | 0% | 3 | 0% | - | - | - | - | - |
| low float runner | 2 | 0 | 0% | 1 | 0% | - | - | - | - | - |
| other | 22 | 0 | 0% | 2 | 0% | - | - | - | - | - |
| pump types together | 2 | 0 | 0% | 1 | 0% | - | - | - | - | - |
| weeks of 2026-11-23 to 2026-11-23 | 16 | 0 | 0% | 3 | 0% | - | - | - | - | - |
| weeks of 2026-11-30 to 2026-11-30 | 5 | 0 | 0% | 0 | - | - | - | - | - | - |
| weeks of 2026-12-07 to 2026-12-07 | 3 | 0 | 0% | 0 | - | - | - | - | - | - |

| Model | AP | Precision | Recall | F1 |
|---|---|---|---|---|
| all groups | - | 0% | - | - |
| market only | - | 0% | - | - |
| social only | - | - | - | - |

| Robustness check | Result | Detail |
|---|---|---|
| beats the base rate | not enough data | 0 positives (needs 10) |
| separate periods | not enough data | needs 3 positives in each of three blocks of weeks |
| per pump type | not enough data | needs 5 positives in a pump type |
| beats the control group | not enough data | 3 flagged with settled controls (needs 10) |
| survives slippage | not enough data | 3 flagged with a 10-session return (needs 10) |

Verdict: **not robust yet** (some checks need more labels).

Feature groups: all used; weak groups are pruned once the replay holds 20 positive candidates (0 so far).

## Hold-out (flags from 2027-01-04)

Still locked, with 0 hold-out candidates so far. They are scored like any other, but their scores are not compared with their outcomes until collection has finished and every hold-out label has settled; then they are evaluated once, into `model/holdout.md`.
