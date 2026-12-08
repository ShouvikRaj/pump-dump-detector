# Stage 1 candidates

Updated 2026-12-08T10:11:57Z by run `48037063671`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| STRC | 2026-12-08 00:47 | mention spike | 14 | 3.14 | 10 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yf4dt9/) |
| LULU | 2026-12-08 00:47 | mention spike | 10 | 3.71 | 7 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yf0fwu/comment/19tsgcssc79k3/) |
| NYT | 2026-12-08 00:47 | mention spike | 9 | 4.86 | 9 | 0 | wallstreetbets 9 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfei1m/comment/19ts6n8he1psz/) |
| IBKR | 2026-12-08 00:47 | mention spike | 4 | 6.14 | 4 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfei1m/comment/19ts6yozbnmxu/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
