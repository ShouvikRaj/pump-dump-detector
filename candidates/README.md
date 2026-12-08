# Stage 1 candidates

Updated 2026-12-08T00:47:58Z by run `47955880005`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| IBKR | 2026-12-08 00:47 | mention spike | 11 | 4.86 | 10 | 0 | wallstreetbets 11 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfei1m/comment/19ts6yozbnmxu/) |
| LULU | 2026-12-08 00:47 | mention spike | 11 | 3.57 | 7 | 0 | wallstreetbets 11 | Nasdaq | #26 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfei1m/comment/19tsb1cn00lwh/) |
| NYT | 2026-12-08 00:47 | mention spike | 13 | 4.29 | 12 | 0 | wallstreetbets 13 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfei1m/comment/19ts6n8he1psz/) |
| STRC | 2026-12-08 00:47 | mention spike | 14 | 3.29 | 10 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yf4dt9/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
