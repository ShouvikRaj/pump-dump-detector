# Stage 1 candidates

Updated 2026-12-08T21:03:13Z by run `48160618281`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| STRC | 2026-12-08 00:47 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| LULU | 2026-12-08 00:47 | mention spike | 8 | 4.29 | 7 | 0 | wallstreetbets 8 | Nasdaq | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfuoi3/comment/19ttkghnn75nm/) |
| NYT | 2026-12-08 00:47 | mention spike | 9 | 5.43 | 8 | 0 | wallstreetbets 9 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yg1nrt/comment/19ttppk3oji1x/) |
| IBKR | 2026-12-08 00:47 | mention spike | 2 | 5.86 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfei1m/comment/19ts6yozbnmxu/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
