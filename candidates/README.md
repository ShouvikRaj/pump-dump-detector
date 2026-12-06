# Stage 1 candidates

Updated 2026-12-06T00:54:00Z by run `47589584860`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| DJT | 2026-12-06 00:45 | mention spike | 17 | 5.57 | 14 | 0 | wallstreetbets 16, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydphgp/) |
| ECC | 2026-12-06 00:54 | mention spike | 27 | 5.29 | 20 | 0 | wallstreetbets 27 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydn97h/comment/19topz1iepb34/) |
| SMCI | 2026-12-05 00:55 | mention spike | 12 | 5.0 | 8 | 0 | wallstreetbets 12 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19to88ajbkf42/) |
| VTI | 2026-12-04 23:12 | mention spike | 6 | 3.71 | 6 | 0 | wallstreetbets 6 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/comment/19tnvaampbc1t/) |
| VOO | 2026-12-05 00:55 | mention spike | 22 | 15.0 | 22 | 0 | wallstreetbets 21, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tojtr4qae81/) |
| AVGO | 2026-12-05 00:55 | mention spike | 5 | 10.57 | 5 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydon2c/) |
| MSTR | 2026-12-04 00:41 | mention spike | 89 | 46.29 | 73 | 0 | wallstreetbets 85, smallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydq014/) |
| RETO | 2026-12-05 00:55 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| ORCL | 2026-12-04 20:23 | mention spike | 14 | 10.0 | 12 | 0 | wallstreetbets 14 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tojetpzyzr8/) |
| ASTS | 2026-12-05 01:01 | mention spike | 11 | 9.57 | 11 | 0 | wallstreetbets 11 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tohjsvxv3ic/) |
| GLD | 2026-12-05 00:55 | mention spike | 6 | 6.43 | 3 | 0 | wallstreetbets 6 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19to7b4ttwx37/) |
| SOXS | 2026-12-05 00:55 | mention spike | 3 | 5.43 | 3 | 0 | wallstreetbets 3 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19to699ng9bwh/) |
| AMD | 2026-12-05 00:55 | mention spike | 24 | 46.29 | 21 | 0 | wallstreetbets 24 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydp3y7/comment/19tojjr5zt3sz/) |
| NVDA | 2026-12-05 00:55 | mention spike | 226 | 395.29 | 164 | 1 | wallstreetbets 225, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydvdw0/) |
| SCHD | 2026-12-05 00:55 | mention spike | 3 | 3.43 | 2 | 0 | wallstreetbets 3 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tnwqrdlddvo/) |
| IBIT | 2026-12-05 00:55 | mention spike | 10 | 4.29 | 9 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19togpd8wp75u/) |
| META | 2026-12-05 00:55 | mention spike | 7 | 11.14 | 7 | 0 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydp3y7/comment/19tor4ldc7a81/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
