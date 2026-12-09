# Stage 1 candidates

Updated 2026-12-09T17:51:42Z by run `48366644022`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| NYT | 2026-12-08 00:47 | mention spike | 8 | 7.86 | 8 | 0 | wallstreetbets 8 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yg7ibr/comment/19tu53xs0mznk/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
