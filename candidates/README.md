# Stage 1 candidates

Updated 2026-12-05T18:01:06Z by run `47550678809`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| SMCI | 2026-12-05 00:55 | mention spike | 16 | 2.71 | 13 | 0 | wallstreetbets 16 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn5h1r8sy9w/) |
| VOO | 2026-12-05 00:55 | mention spike | 25 | 12.57 | 25 | 0 | wallstreetbets 25 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn6adrrgdqc/) |
| VTI | 2026-12-04 23:12 | mention spike | 13 | 2.14 | 12 | 0 | wallstreetbets 12, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn6d9j4m4jp/) |
| AVGO | 2026-12-05 00:55 | mention spike | 11 | 9.0 | 11 | 0 | wallstreetbets 11 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn58re06ged/) |
| MSTR | 2026-12-04 00:41 | mention spike | 60 | 38.43 | 43 | 0 | wallstreetbets 56, smallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ydipgc/) |
| RETO | 2026-12-05 00:55 | mention spike | 1 | 4.14 | 1 | 0 | pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1ycfmju/comment/19tmswl8dc1og/) |
| ORCL | 2026-12-04 20:23 | mention spike | 5 | 9.43 | 5 | 0 | wallstreetbets 5 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn4q2es02gx/) |
| ASTS | 2026-12-05 01:01 | mention spike | 9 | 8.57 | 8 | 0 | wallstreetbets 9 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/) |
| GLD | 2026-12-05 00:55 | mention spike | 5 | 6.0 | 3 | 0 | wallstreetbets 5 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd0nbo/) |
| SOXS | 2026-12-05 00:55 | mention spike | 4 | 5.14 | 3 | 0 | wallstreetbets 4 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tn5zn834ade/) |
| AMD | 2026-12-05 00:55 | mention spike | 15 | 44.0 | 12 | 0 | wallstreetbets 14, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yd3xix/) |
| NVDA | 2026-12-05 00:55 | mention spike | 291 | 358.86 | 181 | 0 | wallstreetbets 289, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydm8l6/) |
| SCHD | 2026-12-05 00:55 | mention spike | 5 | 2.0 | 4 | 0 | wallstreetbets 5 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmvtjm24v44/) |
| IBIT | 2026-12-05 00:55 | mention spike | 5 | 3.71 | 5 | 0 | wallstreetbets 5 | Nasdaq | #5 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmxuqv1rl34/) |
| META | 2026-12-05 00:55 | mention spike | 4 | 10.57 | 3 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tmw98ngrog5/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
