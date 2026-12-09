# Stage 1 candidates

Updated 2026-12-09T00:12:38Z by run `48193260223`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| STRC | 2026-12-08 00:47 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| LULU | 2026-12-08 00:47 | mention spike | 4 | 4.57 | 4 | 0 | wallstreetbets 4 | Nasdaq | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfuoi3/comment/19ttkghnn75nm/) |
| NYT | 2026-12-08 00:47 | mention spike | 7 | 5.71 | 6 | 0 | wallstreetbets 7 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yg1nrt/comment/19ttppk3oji1x/) |
| IBKR | 2026-12-08 00:47 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
