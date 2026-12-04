# Stage 1 candidates

Updated 2026-12-04T20:36:06Z by run `47419305332`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ORCL | 2026-12-04 20:23 | mention spike | 13 | 5.71 | 12 | 0 | wallstreetbets 13 | NYSE | #5 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yclw6e/) |
| MSTR | 2026-12-04 00:41 | mention spike | 34 | 24.86 | 29 | 0 | wallstreetbets 31, smallstreetbets 3 | Nasdaq | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycyfpl/) |
| ECC | 2026-12-04 00:41 | mention spike | 0 |  | 0 | 0 |  | NYSE |  |  |
| IONQ | 2026-12-04 00:41 | mention spike | 4 | 1.57 | 4 | 0 | wallstreetbets 4 | NYSE | #6 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwurg/) |
| LAES | 2026-12-04 00:41 | mention spike | 3 | 16.71 | 3 | 0 | wallstreetbets 2, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwn8g/) |
| CRM | 2026-12-03 00:53 | mention spike | 2 | 13.57 | 2 | 0 | wallstreetbets 2 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yclfqf/comment/19tmedgrxuso1/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
