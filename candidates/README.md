# Stage 1 candidates

Updated 2026-12-10T21:58:38Z by run `48657161070`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| GME | 2026-12-10 00:39 | mention spike | 7 | 14.29 | 6 | 0 | wallstreetbets 6, smallstreetbets 1 | NYSE | #6 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhuk5c/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
