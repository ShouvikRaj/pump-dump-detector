# Stage 1 candidates

Updated 2026-12-09T08:06:28Z by run `48257687768`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| NYT | 2026-12-08 00:47 | mention spike | 26 | 5.57 | 21 | 0 | wallstreetbets 26 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yg7ibr/comment/19tu53xs0mznk/) |
| STRC | 2026-12-08 00:47 | mention spike | 1 | 5.29 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfuoi3/comment/19tthssladuua/) |
| LULU | 2026-12-08 00:47 | mention spike | 8 | 5.71 | 8 | 0 | wallstreetbets 8 | Nasdaq | #10 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yg86um/comment/19tu7ijmcatxh/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
