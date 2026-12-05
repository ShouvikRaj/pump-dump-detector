# Stage 1 candidates

Updated 2026-12-05T21:34:04Z by run `47571343978`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| SMCI | 2026-12-05 00:55 | mention spike | 14 | 3.0 | 11 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn5h1r8sy9w/) |
| VTI | 2026-12-04 23:12 | mention spike | 2 | 3.71 | 2 | 0 | wallstreetbets 2 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn6d9j4m4jp/) |
| VOO | 2026-12-05 00:55 | mention spike | 8 | 14.71 | 8 | 0 | wallstreetbets 8 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tojtr4qae81/) |
| AVGO | 2026-12-05 00:55 | mention spike | 6 | 9.43 | 6 | 0 | wallstreetbets 6 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydon2c/) |
| MSTR | 2026-12-04 00:41 | mention spike | 52 | 39.57 | 39 | 0 | wallstreetbets 48, smallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydq014/) |
| RETO | 2026-12-05 00:55 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| ORCL | 2026-12-04 20:23 | mention spike | 6 | 9.29 | 6 | 0 | wallstreetbets 6 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tojetpzyzr8/) |
| ASTS | 2026-12-05 01:01 | mention spike | 3 | 9.43 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn6bdwikvwk/) |
| GLD | 2026-12-05 00:55 | mention spike | 5 | 5.57 | 3 | 0 | wallstreetbets 5 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd0nbo/) |
| SOXS | 2026-12-05 00:55 | mention spike | 4 | 5.0 | 3 | 0 | wallstreetbets 4 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn5zn834ade/) |
| AMD | 2026-12-05 00:55 | mention spike | 11 | 44.71 | 8 | 0 | wallstreetbets 10, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yd3xix/) |
| NVDA | 2026-12-05 00:55 | mention spike | 267 | 360.29 | 162 | 0 | wallstreetbets 265, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydon2c/) |
| SCHD | 2026-12-05 00:55 | mention spike | 4 | 2.14 | 3 | 0 | wallstreetbets 4 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmvtjm24v44/) |
| IBIT | 2026-12-05 00:55 | mention spike | 4 | 3.57 | 4 | 0 | wallstreetbets 4 | Nasdaq | #11 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmxuqv1rl34/) |
| META | 2026-12-05 00:55 | mention spike | 2 | 10.86 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmw98ngrog5/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
