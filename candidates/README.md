# Stage 1 candidates

Updated 2026-12-05T02:21:27Z by run `47466389447`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| AMD | 2026-12-05 00:55 | mention spike | 79 | 39.86 | 56 | 0 | wallstreetbets 78, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yd3xix/) |
| AVGO | 2026-12-05 00:55 | mention spike | 22 | 7.43 | 20 | 0 | wallstreetbets 20, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yci99a/) |
| GLD | 2026-12-05 00:55 | mention spike | 14 | 4.71 | 10 | 0 | wallstreetbets 14 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd0nbo/) |
| MSTR | 2026-12-04 00:41 | mention spike | 115 | 30.0 | 81 | 0 | wallstreetbets 110, smallstreetbets 5 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd1cx7/) |
| NVDA | 2026-12-05 00:55 | mention spike | 727 | 317.43 | 399 | 1 | wallstreetbets 724, smallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd5dd7/) |
| ORCL | 2026-12-04 20:23 | mention spike | 29 | 6.0 | 20 | 0 | wallstreetbets 29 | NYSE | #6 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yclw6e/) |
| RETO | 2026-12-05 00:55 | mention spike | 22 | 2.0 | 13 | 0 | pennystocks 22 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yct7sw/) |
| SMCI | 2026-12-05 00:55 | mention spike | 18 | 2.86 | 16 | 0 | wallstreetbets 18 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycunb2/) |
| SOXS | 2026-12-05 00:55 | mention spike | 18 | 3.14 | 12 | 0 | wallstreetbets 18 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmuzk9rdcp0/) |
| VOO | 2026-12-05 00:55 | mention spike | 34 | 12.57 | 34 | 0 | wallstreetbets 33, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/comment/19tn29kzuplfl/) |
| VTI | 2026-12-04 23:12 | mention spike | 14 | 2.57 | 13 | 0 | wallstreetbets 13, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/comment/19tmtr1h1m0u9/) |
| ASTS | 2026-12-05 01:01 | mention spike | 15 | 8.86 | 12 | 0 | wallstreetbets 14, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/) |
| SCHD | 2026-12-05 00:55 | mention spike | 9 | 1.57 | 8 | 0 | wallstreetbets 9 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmvtjm24v44/) |
| IBIT | 2026-12-05 00:55 | mention spike | 10 | 3.14 | 9 | 0 | wallstreetbets 10 | Nasdaq | #9 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmxuqv1rl34/) |
| META | 2026-12-05 00:55 | mention spike | 17 | 9.29 | 16 | 0 | wallstreetbets 17 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmw98ngrog5/) |
| ECC | 2026-12-04 00:41 | mention spike | 4 | 4.71 | 3 | 0 | wallstreetbets 4 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd0gdx/comment/19tmyjnutdts4/) |
| IONQ | 2026-12-04 00:41 | mention spike | 5 | 3.29 | 4 | 0 | wallstreetbets 5 | NYSE | #13 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwurg/) |
| LAES | 2026-12-04 00:41 | mention spike | 7 | 18.71 | 7 | 0 | pennystocks 4, wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwn8g/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
