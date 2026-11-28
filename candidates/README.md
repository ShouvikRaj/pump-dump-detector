# Stage 1 candidates

Updated 2026-11-28T17:37:08Z by run `46170978803`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| SAP | 2026-11-28 00:38 | mention spike | 5 | 1.71 | 5 | 0 | wallstreetbets 5 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y6tk99/comment/19tapzshbfawy/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
