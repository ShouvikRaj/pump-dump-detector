# Stage 1 candidates

Updated 2026-12-04T23:12:08Z by run `47444437696`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| VTI | 2026-12-04 23:12 | mention spike | 10 | 2.57 | 10 | 0 | wallstreetbets 9, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/comment/19tmtr1h1m0u9/) |
| ORCL | 2026-12-04 20:23 | mention spike | 12 | 5.86 | 11 | 0 | wallstreetbets 12 | NYSE | #4 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yclw6e/) |
| MSTR | 2026-12-04 00:41 | mention spike | 31 | 26.0 | 23 | 0 | wallstreetbets 27, smallstreetbets 4 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd1cx7/) |
| ECC | 2026-12-04 00:41 | mention spike | 0 |  | 0 | 0 |  | NYSE |  |  |
| IONQ | 2026-12-04 00:41 | mention spike | 2 | 1.86 | 2 | 0 | wallstreetbets 2 | NYSE | #5 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwurg/) |
| LAES | 2026-12-04 00:41 | mention spike | 2 | 16.86 | 2 | 0 | pennystocks 1, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwn8g/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
