# Stage 1 candidates

Updated 2026-12-06T00:45:58Z by run `47588399839`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| DJT | 2026-12-06 00:45 | mention spike | 15 | 5.43 | 13 | 0 | wallstreetbets 14, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydphgp/) |
| SMCI | 2026-12-05 00:55 | mention spike | 11 | 4.86 | 7 | 0 | wallstreetbets 11 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydhyr8/comment/19to2h1ghp4lc/) |
| VTI | 2026-12-04 23:12 | mention spike | 6 | 3.71 | 6 | 0 | wallstreetbets 6 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/comment/19tnvaampbc1t/) |
| VOO | 2026-12-05 00:55 | mention spike | 20 | 14.86 | 20 | 0 | wallstreetbets 19, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tojtr4qae81/) |
| AVGO | 2026-12-05 00:55 | mention spike | 3 | 10.43 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydon2c/) |
| MSTR | 2026-12-04 00:41 | mention spike | 63 | 45.57 | 54 | 0 | wallstreetbets 59, smallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydq014/) |
| RETO | 2026-12-05 00:55 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| ORCL | 2026-12-04 20:23 | mention spike | 13 | 9.71 | 11 | 0 | wallstreetbets 13 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tojetpzyzr8/) |
| ASTS | 2026-12-05 01:01 | mention spike | 8 | 9.57 | 8 | 0 | wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/comment/19to2i941t5mq/) |
| GLD | 2026-12-05 00:55 | mention spike | 3 | 6.43 | 3 | 0 | wallstreetbets 3 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydbv1i/comment/19tnvphc3aep1/) |
| SOXS | 2026-12-05 00:55 | mention spike | 2 | 5.43 | 2 | 0 | wallstreetbets 2 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tndggckth8h/) |
| AMD | 2026-12-05 00:55 | mention spike | 16 | 45.86 | 14 | 0 | wallstreetbets 16 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydp3y7/comment/19tojjr5zt3sz/) |
| NVDA | 2026-12-05 00:55 | mention spike | 182 | 391.0 | 137 | 0 | wallstreetbets 181, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydvdw0/) |
| SCHD | 2026-12-05 00:55 | mention spike | 3 | 3.43 | 2 | 0 | wallstreetbets 3 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tnwqrdlddvo/) |
| IBIT | 2026-12-05 00:55 | mention spike | 4 | 4.29 | 4 | 0 | wallstreetbets 4 | Nasdaq | #24 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd2lh1/comment/19tnmyrboe83p/) |
| META | 2026-12-05 00:55 | mention spike | 3 | 11.14 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydhyr8/comment/19to0k57b911h/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
