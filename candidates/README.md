# Stage 1 candidates

Updated 2026-12-05T13:20:05Z by run `47524231450`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| AVGO | 2026-12-05 00:55 | mention spike | 20 | 7.86 | 18 | 0 | wallstreetbets 19, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn58re06ged/) |
| MSTR | 2026-12-04 00:41 | mention spike | 88 | 34.57 | 67 | 0 | wallstreetbets 83, smallstreetbets 5 | Nasdaq | #18 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd67rd/) |
| RETO | 2026-12-05 00:55 | mention spike | 19 | 2.29 | 12 | 0 | pennystocks 19 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yct7sw/) |
| SMCI | 2026-12-05 00:55 | mention spike | 19 | 2.71 | 16 | 0 | wallstreetbets 19 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycunb2/) |
| VOO | 2026-12-05 00:55 | mention spike | 30 | 12.43 | 30 | 0 | wallstreetbets 30 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn6adrrgdqc/) |
| VTI | 2026-12-04 23:12 | mention spike | 15 | 2.0 | 14 | 0 | wallstreetbets 14, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn6d9j4m4jp/) |
| ORCL | 2026-12-04 20:23 | mention spike | 18 | 7.57 | 15 | 0 | wallstreetbets 18 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn4q2es02gx/) |
| ASTS | 2026-12-05 01:01 | mention spike | 13 | 8.57 | 12 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/) |
| GLD | 2026-12-05 00:55 | mention spike | 9 | 5.43 | 6 | 0 | wallstreetbets 9 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd0nbo/) |
| SOXS | 2026-12-05 00:55 | mention spike | 10 | 4.29 | 7 | 0 | wallstreetbets 10 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn5zn834ade/) |
| AMD | 2026-12-05 00:55 | mention spike | 58 | 41.57 | 41 | 0 | wallstreetbets 57, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yd3xix/) |
| NVDA | 2026-12-05 00:55 | mention spike | 606 | 332.57 | 343 | 1 | wallstreetbets 603, smallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydh6d5/) |
| SCHD | 2026-12-05 00:55 | mention spike | 8 | 1.57 | 7 | 0 | wallstreetbets 8 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmvtjm24v44/) |
| IBIT | 2026-12-05 00:55 | mention spike | 9 | 3.29 | 8 | 0 | wallstreetbets 9 | Nasdaq | #17 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmxuqv1rl34/) |
| META | 2026-12-05 00:55 | mention spike | 10 | 10.14 | 9 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmw98ngrog5/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
