# Stage 1 candidates

Updated 2026-12-11T00:28:07Z by run `48681226222`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| GME | 2026-12-10 00:39 | mention spike | 16 | 14.14 | 14 | 0 | wallstreetbets 15, smallstreetbets 1 | NYSE | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhxn54/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
