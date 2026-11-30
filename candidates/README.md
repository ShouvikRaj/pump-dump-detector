# Stage 1 candidates

Updated 2026-11-30T16:15:05Z by run `46458703014`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| TSLA | 2026-11-30 15:22 | mention spike | 36 | 18.0 | 27 | 0 | wallstreetbets 36 | Nasdaq | #21 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y8u69k/comment/19tf4ssjp52v8/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
