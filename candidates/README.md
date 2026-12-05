# Stage 1 candidates

Updated 2026-12-05T03:25:29Z by run `47472777513`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| AMD | 2026-12-05 00:55 | mention spike | 77 | 40.14 | 54 | 0 | wallstreetbets 76, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yd3xix/) |
| ASTS | 2026-12-05 01:01 | mention spike | 16 | 8.86 | 13 | 0 | wallstreetbets 15, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/) |
| AVGO | 2026-12-05 00:55 | mention spike | 23 | 7.43 | 21 | 0 | wallstreetbets 21, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yci99a/) |
| GLD | 2026-12-05 00:55 | mention spike | 14 | 4.71 | 10 | 0 | wallstreetbets 14 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd0nbo/) |
| MSTR | 2026-12-04 00:41 | mention spike | 117 | 30.0 | 81 | 0 | wallstreetbets 112, smallstreetbets 5 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd67rd/) |
| NVDA | 2026-12-05 00:55 | mention spike | 730 | 320.71 | 399 | 1 | wallstreetbets 727, smallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd5dd7/) |
| ORCL | 2026-12-04 20:23 | mention spike | 32 | 6.0 | 23 | 0 | wallstreetbets 32 | NYSE | #21 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yclw6e/) |
| RETO | 2026-12-05 00:55 | mention spike | 22 | 2.0 | 13 | 0 | pennystocks 22 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yct7sw/) |
| SMCI | 2026-12-05 00:55 | mention spike | 19 | 2.71 | 16 | 0 | wallstreetbets 19 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycunb2/) |
| SOXS | 2026-12-05 00:55 | mention spike | 15 | 3.71 | 11 | 0 | wallstreetbets 15 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn5zn834ade/) |
| VOO | 2026-12-05 00:55 | mention spike | 36 | 12.43 | 36 | 0 | wallstreetbets 35, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn6adrrgdqc/) |
| VTI | 2026-12-04 23:12 | mention spike | 15 | 2.29 | 14 | 0 | wallstreetbets 14, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn6d9j4m4jp/) |
| SCHD | 2026-12-05 00:55 | mention spike | 9 | 1.57 | 8 | 0 | wallstreetbets 9 | NYSE Arca | #27 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmvtjm24v44/) |
| IBIT | 2026-12-05 00:55 | mention spike | 10 | 3.14 | 9 | 0 | wallstreetbets 10 | Nasdaq | #5 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmxuqv1rl34/) |
| META | 2026-12-05 00:55 | mention spike | 16 | 9.43 | 15 | 0 | wallstreetbets 16 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmw98ngrog5/) |
| ECC | 2026-12-04 00:41 | mention spike | 4 | 4.71 | 3 | 0 | wallstreetbets 4 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd0gdx/comment/19tmyjnutdts4/) |
| IONQ | 2026-12-04 00:41 | mention spike | 5 | 3.29 | 4 | 0 | wallstreetbets 5 | NYSE | #10 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwurg/) |
| LAES | 2026-12-04 00:41 | mention spike | 8 | 18.71 | 8 | 0 | pennystocks 4, wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwn8g/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
