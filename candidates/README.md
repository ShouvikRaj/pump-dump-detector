# Stage 1 candidates

Updated 2026-12-05T12:03:07Z by run `47517163072`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| AVGO | 2026-12-05 00:55 | mention spike | 21 | 7.71 | 19 | 0 | wallstreetbets 20, smallstreetbets 1 | Nasdaq | #30 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn58re06ged/) |
| MSTR | 2026-12-04 00:41 | mention spike | 94 | 33.43 | 72 | 0 | wallstreetbets 89, smallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd67rd/) |
| ORCL | 2026-12-04 20:23 | mention spike | 21 | 7.14 | 18 | 0 | wallstreetbets 21 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn4q2es02gx/) |
| RETO | 2026-12-05 00:55 | mention spike | 21 | 2.14 | 12 | 0 | pennystocks 21 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yct7sw/) |
| SMCI | 2026-12-05 00:55 | mention spike | 19 | 2.71 | 16 | 0 | wallstreetbets 19 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycunb2/) |
| VOO | 2026-12-05 00:55 | mention spike | 31 | 12.43 | 31 | 0 | wallstreetbets 31 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn6adrrgdqc/) |
| VTI | 2026-12-04 23:12 | mention spike | 15 | 2.0 | 14 | 0 | wallstreetbets 14, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn6d9j4m4jp/) |
| ASTS | 2026-12-05 01:01 | mention spike | 13 | 8.71 | 12 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/) |
| GLD | 2026-12-05 00:55 | mention spike | 10 | 5.29 | 7 | 0 | wallstreetbets 10 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd0nbo/) |
| SOXS | 2026-12-05 00:55 | mention spike | 10 | 4.29 | 7 | 0 | wallstreetbets 10 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn5zn834ade/) |
| AMD | 2026-12-05 00:55 | mention spike | 61 | 41.43 | 43 | 0 | wallstreetbets 60, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yd3xix/) |
| NVDA | 2026-12-05 00:55 | mention spike | 642 | 327.43 | 354 | 1 | wallstreetbets 639, smallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd5dd7/) |
| SCHD | 2026-12-05 00:55 | mention spike | 9 | 1.43 | 8 | 0 | wallstreetbets 9 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmvtjm24v44/) |
| IBIT | 2026-12-05 00:55 | mention spike | 9 | 3.29 | 8 | 0 | wallstreetbets 9 | Nasdaq | #27 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmxuqv1rl34/) |
| META | 2026-12-05 00:55 | mention spike | 11 | 10.0 | 10 | 0 | wallstreetbets 11 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmw98ngrog5/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
