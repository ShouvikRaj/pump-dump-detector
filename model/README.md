# Stage 5 model

Updated 2026-12-06T07:19:23Z. Rule `model-v3` (docs/stage5.md on the code branch), written down before any model was trained. Every candidate is scored once, by the LightGBM model of the week it was flagged in (trained on the labels available before that week began, recent ones weighted more), and the score goes into the prospective log `model/predictions.csv`. **crash**: a close 40% or more below the flag price within 10 sessions (the avoid signal, first). **pump**: Stage 4's pump label. A candidate is flagged when its score is at least twice the base rate.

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
| 2026-12-04 00:41 | ECC | other | 0.3% | 0.0% | 0% / 0% / 0% / 0% | All documents discuss cryptographic concepts (ECC, RSA, quantum computing) unrelated to the stock Eagle Point Credit Company. |
| 2026-12-04 00:41 | IONQ | other | 3.5% | 0.1% | 100% / 20% / 0% / 0% | Users discuss IONQ, with some urging purchases and others shorting or selling. |
| 2026-12-04 00:41 | LAES | other | **35%** | 0.6% | 100% / 22% / 5.0% / 0% | Users discuss LAES stock, citing post-quantum security news and price surges, with mixed bullish hype and bearish warnings. |
| 2026-12-04 00:41 | MSTR | other | 1.4% | 0.1% | 100% / 2.5% / 7.5% / 0% | Chatter discusses MSTR price drops, shorting, and skepticism about the stock's value and potential for a dump. |
| 2026-12-03 00:53 | ASML | other | 0.4% | 0.0% | 100% / 29% / 0% / 21% | Users discuss ASML's role in chip manufacturing, China's supply chain, and a fabricated news story about a massive machine purchase. |
| 2026-12-03 00:53 | CRM | other | 0.2% | 0.0% | 100% / 0% / 0% / 0% | Users discuss CRM's earnings beat and subsequent price drop, debating the validity of the move and comparing it to SNOW. |
| 2026-12-03 00:46 | ALAB | other | 2.2% | 0.2% | 100% / 10% / 0% / 30% | Users discuss ALAB's potential S&P 500 inclusion and subsequent price movements. |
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

## Development walk-forward (flags before 2027-01-04)

Each development week replayed exactly as it would have run: its model trained only on labels available before the week began, scoring that week's candidates. Results count candidates whose label has settled.

### crash

| Candidates | n | Positives | Base rate | Flagged | Precision | Recall | F1 | Lift | AP | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| all candidates | 189 | 15 | 7.9% | 20 | 55% | 73% | 0.63 | 6.9x | 0.74 | 0.90 |
| low float runner | 6 | 3 | 50% | 5 | 60% | 100% | 0.75 | 1.2x | 1.00 | 1.00 |
| other | 183 | 12 | 6.6% | 15 | 53% | 67% | 0.59 | 8.1x | 0.65 | 0.89 |
| pump types together | 6 | 3 | 50% | 5 | 60% | 100% | 0.75 | 1.2x | 1.00 | 1.00 |
| weeks of 2026-11-02 to 2026-11-09 | 148 | 11 | 7.4% | 13 | 62% | 73% | 0.67 | 8.3x | 0.69 | 0.89 |
| weeks of 2026-11-16 to 2026-11-23 | 40 | 3 | 7.5% | 6 | 33% | 67% | 0.44 | 4.4x | 0.78 | 0.95 |
| weeks of 2026-11-30 to 2026-11-30 | 1 | 1 | 100% | 1 | 100% | 100% | 1.00 | 1.0x | 1.00 | - |

| Model | AP | Precision | Recall | F1 |
|---|---|---|---|---|
| all groups | 0.74 | 55% | 73% | 0.63 |
| market only | 0.72 | 55% | 80% | 0.65 |
| social only | 0.39 | 54% | 47% | 0.50 |

| Robustness check | Result | Detail |
|---|---|---|
| beats the base rate | pass | precision 55% vs base rate 7.9%; AP 0.74 |
| separate periods | not enough data | needs 3 positives in each of three blocks of weeks |
| per pump type | not enough data | needs 5 positives in a pump type |
| beats the control group | pass | flagged 47% vs their controls 2.9% |
| survives slippage | pass | flagged mean 10-session return -37.1% vs unflagged -6.3% (needs -3% or lower) |

Verdict: **not robust yet** (some checks need more labels).

Feature groups: all used; weak groups are pruned once the replay holds 20 positive candidates (15 so far).

### pump

| Candidates | n | Positives | Base rate | Flagged | Precision | Recall | F1 | Lift | AP | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| all candidates | 10 | 0 | 0% | 1 | 0% | - | - | - | - | - |
| other | 10 | 0 | 0% | 1 | 0% | - | - | - | - | - |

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
| beats the control group | not enough data | 0 flagged with settled controls (needs 10) |
| survives slippage | not enough data | 0 flagged with a 10-session return (needs 10) |

Verdict: **not robust yet** (some checks need more labels).

Feature groups: all used; weak groups are pruned once the replay holds 20 positive candidates (0 so far).

## Hold-out (flags from 2027-01-04)

Still locked, with 0 hold-out candidates so far. They are scored like any other, but their scores are not compared with their outcomes until collection has finished and every hold-out label has settled; then they are evaluated once, into `model/holdout.md`.
