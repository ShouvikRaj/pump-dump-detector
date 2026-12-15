# Stage 1 candidates

Updated 2026-12-15T00:44:04Z by run `49430018599`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ORCL | 2026-12-14 21:43 | mention spike | 151 | 13.57 | 93 | 0 | wallstreetbets 150, smallstreetbets 1 | NYSE | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ykqp6w/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
