# Stage 1 candidates

Updated 2026-12-05T00:24:04Z by run `47453104918`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ORCL | 2026-12-04 20:23 | mention spike | 14 | 5.86 | 13 | 0 | wallstreetbets 14 | NYSE | #9 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yclw6e/) |
| VTI | 2026-12-04 23:12 | mention spike | 10 | 2.57 | 10 | 0 | wallstreetbets 9, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/comment/19tmtr1h1m0u9/) |
| MSTR | 2026-12-04 00:41 | mention spike | 61 | 27.43 | 48 | 0 | wallstreetbets 58, smallstreetbets 3 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd1cx7/) |
| ECC | 2026-12-04 00:41 | mention spike | 1 | 4.57 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmy5pa9breq/) |
| IONQ | 2026-12-04 00:41 | mention spike | 1 | 2.43 | 1 | 0 | wallstreetbets 1 | NYSE | #7 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwurg/) |
| LAES | 2026-12-04 00:41 | mention spike | 2 | 17.57 | 2 | 0 | pennystocks 1, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwn8g/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
