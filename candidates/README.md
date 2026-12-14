# Stage 1 candidates

Updated 2026-12-14T21:43:06Z by run `49399600927`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ORCL | 2026-12-14 21:43 | mention spike | 126 | 13.43 | 86 | 0 | wallstreetbets 126 | NYSE | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ykqp6w/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
