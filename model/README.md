# Stage 5 model

Updated 2026-12-02T21:24:56Z. Rule `model-v3` (docs/stage5.md on the code branch), written down before any model was trained. Every candidate is scored once, by the LightGBM model of the week it was flagged in (trained on the labels available before that week began, recent ones weighted more), and the score goes into the prospective log `model/predictions.csv`. **crash**: a close 40% or more below the flag price within 10 sessions (the avoid signal, first). **pump**: Stage 4's pump label. A candidate is flagged when its score is at least twice the base rate.

## This week's models (week of 2026-11-30)

| Target | Status | Trained on | Positives | Base rate | Flag at | Feature groups |
|---|---|---|---|---|---|---|
| crash | trained | 1345 rows | 39 | 7.4% | 15% | chatter, text, llm, price_volume, size, short_interest, filings, history, technical |
| pump | trained | 1341 rows | 8 | 1.5% | 3.1% | chatter, text, llm, price_volume, size, short_interest, filings, history, technical |

What this week's crash model leans on (share of split gain): `volatility_20d` 26%, `turnover_last` 13%, `ret_20d` 5%, `move_since_close` 4%, `days_since_report` 4%, `length_log` 3%, `pct_from_52w_high` 3%, `price_log` 3%.

What this week's pump model leans on (share of split gain): `volatility_20d` 18%, `reverse_splits_1y` 9%, `pct_from_52w_high` 8%, `off_high` 8%, `institution_pct` 7%, `gap_open` 7%, `rel_vol_today_log` 5%, `max_ret_20d` 5%.

## Latest candidates (last 7 days)

Scores as logged when each candidate was first seen; flagged ones in bold. The LLM column gives the shares of the posts shown that are about the company, pitch it, warn about it and state a company event (counted only when its quote checks out).

| Flagged (UTC) | Ticker | Archetype | Crash risk | Pump risk | LLM about / pitch / warning / event | What the chatter was about |
|---|---|---|---|---|---|---|
| 2026-12-02 01:39 | AMZN | other | 0.2% | 0.0% | 100% / 0% / 0% / 0% | Chatter discusses Amazon's new AI model, price drops, and general market sentiment without specific corporate events. |
| 2026-12-02 00:46 | RDDT | other | 0.5% | 0.0% | 100% / 0% / 0% / 0% | Users discuss RDDT valuation, volume, and potential catalysts like Google deals, with mixed sentiment and no specific corporate events mentioned. |
| 2026-12-02 00:40 | AVGO | other | 4.0% | 0.1% | 100% / 15% / 0% / 0% | Users discuss AVGO price movements, earnings anticipation, and list it alongside other tech stocks. |
| 2026-12-02 00:40 | INTC | other | 2.6% | 0.0% | 100% / 0% / 0% / 0% | Users discuss INTC price movements, potential rallies, and lack of specific news driving the sector. |
| 2026-12-02 00:40 | IREN | other | 4.1% | 0.1% | 100% / 66% / 6.9% / 0% | Users discuss IREN stock, with one post warning of a potential pump-and-dump scheme amidst hype. |
| 2026-12-02 00:40 | JEM | other | **85%** | 0.4% | 100% / 0% / 0% / 0% | Users discuss JEM price movements, express regret over missed gains, and note trading halts. |
| 2026-12-02 00:40 | MSFT | other | 0.1% | 0.0% | 100% / 0% / 0% / 0% | Users discuss MSFT price movements, express bearish opinions, and joke about the stock's performance. |
| 2026-12-02 00:40 | PLTR | other | 0.5% | 0.0% | 100% / 18% / 9.1% / 0% | Mixed chatter includes DCF analysis, price targets, and accusations of pump-and-dump schemes. |
| 2026-12-02 00:40 | RBRK | other | 0.8% | 0.1% | 100% / 22% / 5.6% / 5.6% | Chatter discusses RBRK earnings results, a subsequent trading halt, and mixed opinions ranging from bullish hype to bearish warnings. |
| 2026-12-02 00:40 | SLS | other | 5.4% | 0.1% | 100% / 33% / 0% / 6.7% | Users discuss SLS price movements, potential short squeezes, and reference a readout event. |
| 2026-12-02 00:40 | USO | other | 0.1% | 0.0% | 100% / 0% / 0% / 0% | Users discuss USO price movements, war news, and express bullish opinions without specific company events. |
| 2026-12-01 21:53 | CRDO | other | 9.9% | 0.2% | 100% / 0% / 0% / 0% | Users discuss CRDO earnings, express bearish sentiment, and speculate on insider selling. |
| 2026-12-01 21:53 | MRVL | other | 8.8% | 0.1% | 100% / 5.0% / 2.5% / 2.5% | Chatter focuses on MRVL earnings results, CEO news, and conflicting predictions of a pump or dump. |
| 2026-12-01 17:14 | CBRS | other | 1.7% | 0.1% | 100% / 27% / 9.1% / 9.1% | Users discuss CBRS price surge, Nvidia partnership, and potential pump-and-dump risks. |
| 2026-12-01 13:41 | BE | other | 3.3% | 0.0% | 100% / 0% / 0% / 20% | Chatter focuses on a SpaceX contract announcement driving a massive price surge in Bloom Energy stock. |
| 2026-12-01 00:44 | GOOG | other | 1.2% | 0.0% | 100% / 40% / 0% / 0% | Users express extreme bullishness, set price targets, and joke about GOOG rising, with no specific corporate events mentioned. |
| 2026-12-01 00:44 | GOOGL | other | 0.4% | 0.0% | 100% / 0% / 0% / 0% | Users discuss GOOGL price movements, volume, and rumors of insider news or government backing. |
| 2026-12-01 00:44 | HOOD | other | 0.9% | 0.0% | 100% / 0% / 0% / 5.9% | Users discuss weekend trading launch rumors, price targets, and general bullish sentiment for HOOD. |
| 2026-12-01 00:44 | MSTR | other | 1.8% | 0.0% | 100% / 0% / 0% / 6.2% | Chatter focuses on MSTR's removal from MSCI indexes, potential selling pressure, and mixed price reactions. |
| 2026-12-01 00:44 | PANW | other | 0.3% | 0.0% | 100% / 0% / 0% / 0% | Mixed chatter on PANW including shorting accusations, price targets, and references to accounting fraud allegations. |
| 2026-12-01 00:44 | SPCX | other | 2.5% | 0.0% | 100% / 0% / 0% / 2.5% | Chatter discusses a TSLA/SPCX merger, BE/SPCX data center deal, and general market sentiment. |
| 2026-11-30 18:54 | LAES | other | **17%** | 1.6% | 100% / 0% / 0% / 0% | Users discuss LAES price movements, speculate on quantum cybersecurity rumors, and share trade ideas without confirming specific corporate events. |
| 2026-11-30 15:22 | TSLA | other | 0.9% | 0.0% | 100% / 11% / 5.6% / 0% | Chatter discusses a rumored TSLA/SPCX merger, price targets, and accusations of fraud or pump-and-dump schemes. |
| 2026-11-28 00:38 | SAP | other | 0.2% | 0.0% | 100% / 0% / 0% / 0% | Users discuss SAP layoffs, software quality, and internal issues without specific buy/sell calls or confirmed events. |
| 2026-11-26 00:54 | AAPL | other | 0.1% | 0.0% | 100% / 0% / 0% / 0% | Users discuss AAPL's resilience, price action, and market dominance while expressing mixed sentiments and skepticism. |
| 2026-11-26 00:54 | META | other | 0.3% | 0.0% | 100% / 0% / 0% / 0% | Users discuss META's volatility, price drops, and potential rebounds without specific company events or pump-and-dump warnings. |
| 2026-11-26 00:54 | VTI | other | 0.1% | 0.0% | 100% / 0% / 0% / 0% | Users discuss VTI performance, compare it to other funds, and advise on long-term holding strategies. |
| 2026-11-26 00:44 | NRSN | low float runner | **76%** | **3.1%** | 100% / 17% / 0% / 17% | Chatter focuses on Phase 2b ALS trial data and aggressive price targets. |
| 2026-11-26 00:44 | SOXL | other | 2.3% | 0.1% | 100% / 0% / 0% / 0% | Users discuss SOXL's severe drawdown, express regret over buying, and joke about its volatility. |
| 2026-11-26 00:44 | SOXS | other | 12% | **2.7%** | 100% / 0% / 0% / 0% | Users discuss hedging strategies, price movements, and trading tactics for the SOXS ETF. |
| 2026-11-25 21:55 | SGOV | other | 0.1% | 0.0% | 100% / 0% / 0% / 0% | Users discuss SGOV as a safe haven or cash parking spot amidst market losses, contrasting it with riskier assets. |

## Development walk-forward (flags before 2027-01-04)

Each development week replayed exactly as it would have run: its model trained only on labels available before the week began, scoring that week's candidates. Results count candidates whose label has settled.

### crash

| Candidates | n | Positives | Base rate | Flagged | Precision | Recall | F1 | Lift | AP | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| all candidates | 169 | 13 | 7.7% | 17 | 53% | 69% | 0.60 | 6.9x | 0.69 | 0.89 |
| low float runner | 5 | 2 | 40% | 4 | 50% | 100% | 0.67 | 1.2x | 1.00 | 1.00 |
| other | 164 | 11 | 6.7% | 13 | 54% | 64% | 0.58 | 8.0x | 0.61 | 0.88 |
| pump types together | 5 | 2 | 40% | 4 | 50% | 100% | 0.67 | 1.2x | 1.00 | 1.00 |
| weeks of 2026-11-02 to 2026-11-02 | 87 | 4 | 4.6% | 6 | 50% | 75% | 0.60 | 10.9x | 0.64 | 0.78 |
| weeks of 2026-11-09 to 2026-11-09 | 61 | 7 | 11% | 7 | 71% | 71% | 0.71 | 6.2x | 0.80 | 0.95 |
| weeks of 2026-11-16 to 2026-11-16 | 21 | 2 | 9.5% | 4 | 25% | 50% | 0.33 | 2.6x | 0.67 | 0.89 |

| Model | AP | Precision | Recall | F1 |
|---|---|---|---|---|
| all groups | 0.69 | 53% | 69% | 0.60 |
| market only | 0.66 | 53% | 77% | 0.62 |
| social only | 0.35 | 50% | 46% | 0.48 |

| Robustness check | Result | Detail |
|---|---|---|
| beats the base rate | pass | precision 53% vs base rate 7.7%; AP 0.69 |
| separate periods | not enough data | needs 3 positives in each of three blocks of weeks |
| per pump type | not enough data | needs 5 positives in a pump type |
| beats the control group | pass | flagged 50% vs their controls 3.1% |
| survives slippage | pass | flagged mean 10-session return -39.6% vs unflagged -6.8% (needs -3% or lower) |

Verdict: **not robust yet** (some checks need more labels).

Feature groups: all used; weak groups are pruned once the replay holds 20 positive candidates (13 so far).

### pump

| Candidates | n | Positives | Base rate | Flagged | Precision | Recall | F1 | Lift | AP | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| all candidates | 5 | 0 | 0% | 0 | - | - | - | - | - | - |
| other | 5 | 0 | 0% | 0 | - | - | - | - | - | - |

| Model | AP | Precision | Recall | F1 |
|---|---|---|---|---|
| all groups | - | - | - | - |
| market only | - | - | - | - |
| social only | - | - | - | - |

| Robustness check | Result | Detail |
|---|---|---|
| beats the base rate | not enough data | 0 positives (needs 10) |
| separate periods | not enough data | needs 3 positives in each of three blocks of weeks |
| per pump type | not enough data | needs 5 positives in a pump type |
| beats the control group | not enough data | 0 flagged with settled controls (needs 10) |
| survives slippage | not enough data | 0 flagged with a 10-session return (needs 10) |

Verdict: **not robust yet** (some checks need more labels).

Feature groups: all used; weak groups are pruned once the replay holds 20 positive candidates (0 so far).

## Hold-out (flags from 2027-01-04)

Still locked, with 0 hold-out candidates so far. They are scored like any other, but their scores are not compared with their outcomes until collection has finished and every hold-out label has settled; then they are evaluated once, into `model/holdout.md`.
