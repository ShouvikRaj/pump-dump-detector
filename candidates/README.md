# Stage 1 candidates

Updated 2026-11-30T17:19:08Z by run `46471442317`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| TSLA | 2026-11-30 15:22 | mention spike | 38 | 18.14 | 30 | 0 | wallstreetbets 38 | Nasdaq | #20 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y95dyb/comment/19tfc7m1tenwg/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
