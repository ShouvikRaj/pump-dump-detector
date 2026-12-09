# Stage 1 candidates

Updated 2026-12-09T00:47:08Z by run `48197307771`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| NYT | 2026-12-08 00:47 | mention spike | 26 | 5.71 | 21 | 0 | wallstreetbets 26 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yg65f6/comment/19ttydzor2dup/) |
| STRC | 2026-12-08 00:47 | mention spike | 2 | 5.14 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfuoi3/comment/19tthssladuua/) |
| LULU | 2026-12-08 00:47 | mention spike | 7 | 5.14 | 7 | 0 | wallstreetbets 7 | Nasdaq | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfuoi3/comment/19ttkghnn75nm/) |
| IBKR | 2026-12-08 00:47 | mention spike | 1 | 6.14 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfuoi3/comment/19tti6vrxxizm/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
