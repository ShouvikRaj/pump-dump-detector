# Stage 1 candidates

Updated 2026-12-09T01:17:00Z by run `48203127785`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| NYT | 2026-12-08 00:47 | mention spike | 27 | 5.71 | 22 | 0 | wallstreetbets 27 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yg7ibr/comment/19tu53xs0mznk/) |
| STRC | 2026-12-08 00:47 | mention spike | 1 | 5.29 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfuoi3/comment/19tthssladuua/) |
| LULU | 2026-12-08 00:47 | mention spike | 10 | 5.43 | 10 | 0 | wallstreetbets 10 | Nasdaq | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yg86um/comment/19tu7ijmcatxh/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
