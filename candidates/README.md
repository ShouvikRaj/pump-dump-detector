# Stage 1 candidates

Updated 2026-12-06T01:46:13Z by run `47594227867`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ECC | 2026-12-06 00:54 | mention spike | 27 | 5.57 | 21 | 0 | wallstreetbets 27 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd4vc2/comment/19totslan4b7n/) |
| DJT | 2026-12-06 00:45 | mention spike | 15 | 6.29 | 13 | 0 | wallstreetbets 14, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydphgp/) |
| SMCI | 2026-12-05 00:55 | mention spike | 12 | 5.14 | 8 | 0 | wallstreetbets 12 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19to88ajbkf42/) |
| VTI | 2026-12-04 23:12 | mention spike | 6 | 4.57 | 6 | 0 | wallstreetbets 6 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/comment/19tnvaampbc1t/) |
| VOO | 2026-12-05 00:55 | mention spike | 21 | 17.14 | 21 | 0 | wallstreetbets 20, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tojtr4qae81/) |
| AVGO | 2026-12-05 00:55 | mention spike | 5 | 11.29 | 5 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydon2c/) |
| MSTR | 2026-12-04 00:41 | mention spike | 79 | 53.86 | 64 | 0 | wallstreetbets 75, smallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydq014/) |
| RETO | 2026-12-05 00:55 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| ORCL | 2026-12-04 20:23 | mention spike | 13 | 12.57 | 11 | 0 | wallstreetbets 13 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tojetpzyzr8/) |
| ASTS | 2026-12-05 01:01 | mention spike | 10 | 10.0 | 10 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tohjsvxv3ic/) |
| GLD | 2026-12-05 00:55 | mention spike | 6 | 8.29 | 3 | 0 | wallstreetbets 6 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19to7b4ttwx37/) |
| SOXS | 2026-12-05 00:55 | mention spike | 3 | 5.43 | 3 | 0 | wallstreetbets 3 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19to699ng9bwh/) |
| AMD | 2026-12-05 00:55 | mention spike | 22 | 48.14 | 19 | 0 | wallstreetbets 22 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydp3y7/comment/19tojjr5zt3sz/) |
| NVDA | 2026-12-05 00:55 | mention spike | 203 | 416.29 | 145 | 1 | wallstreetbets 202, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydvdw0/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
