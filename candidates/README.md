# Stage 1 candidates

Updated 2026-12-08T15:04:16Z by run `48088842300`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| STRC | 2026-12-08 00:47 | mention spike | 10 | 3.71 | 8 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yf4dt9/comment/19trzwpxlehs0/) |
| LULU | 2026-12-08 00:47 | mention spike | 6 | 4.29 | 5 | 0 | wallstreetbets 6 | Nasdaq | #6 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfuoi3/comment/19ttbckjnsr50/) |
| NYT | 2026-12-08 00:47 | mention spike | 6 | 5.29 | 6 | 0 | wallstreetbets 6 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfei1m/comment/19ts6n8he1psz/) |
| IBKR | 2026-12-08 00:47 | mention spike | 3 | 5.86 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfei1m/comment/19ts6yozbnmxu/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
