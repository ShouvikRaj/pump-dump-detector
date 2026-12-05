# Stage 1 candidates

Updated 2026-12-05T06:32:07Z by run `47488969943`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ASTS | 2026-12-05 01:01 | mention spike | 15 | 8.71 | 13 | 0 | wallstreetbets 14, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/) |
| AVGO | 2026-12-05 00:55 | mention spike | 22 | 7.57 | 20 | 0 | wallstreetbets 20, smallstreetbets 2 | Nasdaq | #9 | [link](https://www.reddit.com/r/smallstreetbets/comments/1yci99a/) |
| GLD | 2026-12-05 00:55 | mention spike | 12 | 5.0 | 8 | 0 | wallstreetbets 12 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd0nbo/) |
| MSTR | 2026-12-04 00:41 | mention spike | 113 | 30.57 | 78 | 0 | wallstreetbets 108, smallstreetbets 5 | Nasdaq | #3 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd67rd/) |
| ORCL | 2026-12-04 20:23 | mention spike | 27 | 6.71 | 21 | 0 | wallstreetbets 27 | NYSE | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yclw6e/) |
| RETO | 2026-12-05 00:55 | mention spike | 23 | 2.0 | 13 | 0 | pennystocks 23 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yct7sw/) |
| SMCI | 2026-12-05 00:55 | mention spike | 19 | 2.71 | 16 | 0 | wallstreetbets 19 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycunb2/) |
| VOO | 2026-12-05 00:55 | mention spike | 33 | 12.29 | 33 | 0 | wallstreetbets 32, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn6adrrgdqc/) |
| VTI | 2026-12-04 23:12 | mention spike | 15 | 2.14 | 14 | 0 | wallstreetbets 14, smallstreetbets 1 | NYSE Arca | #27 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn6d9j4m4jp/) |
| SOXS | 2026-12-05 00:55 | mention spike | 12 | 4.0 | 9 | 0 | wallstreetbets 12 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn5zn834ade/) |
| AMD | 2026-12-05 00:55 | mention spike | 68 | 41.29 | 50 | 0 | wallstreetbets 67, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yd3xix/) |
| NVDA | 2026-12-05 00:55 | mention spike | 666 | 326.57 | 369 | 1 | wallstreetbets 663, smallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd5dd7/) |
| SCHD | 2026-12-05 00:55 | mention spike | 9 | 1.43 | 8 | 0 | wallstreetbets 9 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmvtjm24v44/) |
| IBIT | 2026-12-05 00:55 | mention spike | 10 | 3.14 | 9 | 0 | wallstreetbets 10 | Nasdaq | #26 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmxuqv1rl34/) |
| META | 2026-12-05 00:55 | mention spike | 13 | 9.86 | 12 | 0 | wallstreetbets 13 | Nasdaq | #30 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmw98ngrog5/) |
| ECC | 2026-12-04 00:41 | mention spike | 2 | 5.0 | 2 | 0 | wallstreetbets 2 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd0gdx/comment/19tmyjnutdts4/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
