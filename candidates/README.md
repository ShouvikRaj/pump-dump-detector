# Stage 1 candidates

Updated 2026-11-30T18:54:09Z by run `46488473694`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| LAES | 2026-11-30 18:54 | mention spike | 10 | 0.57 | 9 | 0 | pennystocks 4, wallstreetbets 4, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1y9g2es/) |
| TSLA | 2026-11-30 15:22 | mention spike | 37 | 18.29 | 29 | 0 | wallstreetbets 37 | Nasdaq | #3 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y95dyb/comment/19tfc7m1tenwg/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
