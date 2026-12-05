# Stage 1 candidates

Updated 2026-12-05T01:01:41Z by run `47457877631`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| AMD | 2026-12-05 00:55 | mention spike | 86 | 38.86 | 61 | 0 | wallstreetbets 85, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yd3xix/) |
| AVGO | 2026-12-05 00:55 | mention spike | 22 | 7.43 | 20 | 0 | wallstreetbets 20, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yci99a/) |
| GLD | 2026-12-05 00:55 | mention spike | 14 | 4.71 | 10 | 0 | wallstreetbets 14 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd0nbo/) |
| MSTR | 2026-12-04 00:41 | mention spike | 116 | 29.86 | 82 | 0 | wallstreetbets 111, smallstreetbets 5 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd1cx7/) |
| NVDA | 2026-12-05 00:55 | mention spike | 746 | 314.57 | 410 | 1 | wallstreetbets 743, smallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd44cb/) |
| ORCL | 2026-12-04 20:23 | mention spike | 30 | 5.86 | 21 | 0 | wallstreetbets 30 | NYSE | #7 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yclw6e/) |
| RETO | 2026-12-05 00:55 | mention spike | 22 | 2.0 | 13 | 0 | pennystocks 22 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yct7sw/) |
| SCHD | 2026-12-05 00:55 | mention spike | 10 | 1.43 | 9 | 0 | wallstreetbets 10 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmvtjm24v44/) |
| SMCI | 2026-12-05 00:55 | mention spike | 18 | 2.86 | 16 | 0 | wallstreetbets 18 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycunb2/) |
| SOXS | 2026-12-05 00:55 | mention spike | 18 | 3.14 | 12 | 0 | wallstreetbets 18 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmuzk9rdcp0/) |
| VOO | 2026-12-05 00:55 | mention spike | 33 | 12.71 | 33 | 0 | wallstreetbets 32, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/comment/19tmtzqm5d77l/) |
| VTI | 2026-12-04 23:12 | mention spike | 14 | 2.57 | 13 | 0 | wallstreetbets 13, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/comment/19tmtr1h1m0u9/) |
| ASTS | 2026-12-05 01:01 | mention spike | 15 | 8.71 | 12 | 0 | wallstreetbets 14, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/) |
| IBIT | 2026-12-05 00:55 | mention spike | 11 | 3.0 | 10 | 0 | wallstreetbets 11 | Nasdaq | #13 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmxuqv1rl34/) |
| META | 2026-12-05 00:55 | mention spike | 19 | 9.0 | 18 | 0 | wallstreetbets 19 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmw98ngrog5/) |
| ECC | 2026-12-04 00:41 | mention spike | 4 | 4.71 | 3 | 0 | wallstreetbets 4 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd0gdx/comment/19tmyjnutdts4/) |
| IONQ | 2026-12-04 00:41 | mention spike | 8 | 2.86 | 6 | 0 | wallstreetbets 8 | NYSE | #6 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwurg/) |
| LAES | 2026-12-04 00:41 | mention spike | 7 | 18.71 | 7 | 0 | pennystocks 4, wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwn8g/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
