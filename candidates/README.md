# Stage 1 candidates

Updated 2026-12-08T04:14:53Z by run `47984802632`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| LULU | 2026-12-08 00:47 | mention spike | 12 | 3.57 | 8 | 0 | wallstreetbets 12 | Nasdaq | #20 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yf0fwu/comment/19tsgcssc79k3/) |
| NYT | 2026-12-08 00:47 | mention spike | 11 | 4.57 | 11 | 0 | wallstreetbets 11 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfei1m/comment/19ts6n8he1psz/) |
| STRC | 2026-12-08 00:47 | mention spike | 14 | 3.29 | 10 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yf4dt9/) |
| IBKR | 2026-12-08 00:47 | mention spike | 8 | 5.29 | 8 | 0 | wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfei1m/comment/19ts6yozbnmxu/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
