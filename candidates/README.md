# Stage 1 candidates

Updated 2026-12-10T09:47:59Z by run `48518141743`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| GME | 2026-12-10 00:39 | mention spike | 20 | 12.57 | 20 | 1 | wallstreetbets 20 | NYSE | #28 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhdycq/) |
| NYT | 2026-12-08 00:47 | mention spike | 1 | 10.29 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ygedkz/comment/19tv7js6pfipv/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
