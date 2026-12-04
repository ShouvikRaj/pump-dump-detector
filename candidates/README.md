# Stage 1 candidates

Updated 2026-12-04T22:35:07Z by run `47438666688`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ORCL | 2026-12-04 20:23 | mention spike | 12 | 5.86 | 11 | 0 | wallstreetbets 12 | NYSE | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yclw6e/) |
| MSTR | 2026-12-04 00:41 | mention spike | 33 | 25.71 | 26 | 0 | wallstreetbets 29, smallstreetbets 4 | Nasdaq | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd1cx7/) |
| ECC | 2026-12-04 00:41 | mention spike | 0 |  | 0 | 0 |  | NYSE |  |  |
| IONQ | 2026-12-04 00:41 | mention spike | 2 | 1.86 | 2 | 0 | wallstreetbets 2 | NYSE | #3 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwurg/) |
| LAES | 2026-12-04 00:41 | mention spike | 2 | 16.86 | 2 | 0 | pennystocks 1, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwn8g/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
