# Stage 1 candidates

Updated 2026-12-06T04:10:06Z by run `47606480673`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ECC | 2026-12-06 00:54 | mention spike | 26 | 5.71 | 20 | 0 | wallstreetbets 26 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd4vc2/comment/19totslan4b7n/) |
| DJT | 2026-12-06 00:45 | mention spike | 10 | 7.29 | 9 | 0 | wallstreetbets 9, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydphgp/) |
| SMCI | 2026-12-05 00:55 | mention spike | 10 | 5.71 | 6 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19to88ajbkf42/) |
| VTI | 2026-12-04 23:12 | mention spike | 1 | 5.29 | 1 | 0 | wallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycwxto/comment/19tnvaampbc1t/) |
| VOO | 2026-12-05 00:55 | mention spike | 15 | 18.43 | 15 | 0 | wallstreetbets 14, smallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydseio/comment/19toxtdh0hb4x/) |
| AVGO | 2026-12-05 00:55 | mention spike | 4 | 11.57 | 4 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydon2c/) |
| MSTR | 2026-12-04 00:41 | mention spike | 64 | 56.57 | 53 | 0 | wallstreetbets 60, smallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydq014/) |
| RETO | 2026-12-05 00:55 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| ORCL | 2026-12-04 20:23 | mention spike | 10 | 13.0 | 8 | 0 | wallstreetbets 10 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tojetpzyzr8/) |
| ASTS | 2026-12-05 01:01 | mention spike | 6 | 10.43 | 6 | 0 | wallstreetbets 6 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tohjsvxv3ic/) |
| GLD | 2026-12-05 00:55 | mention spike | 5 | 8.43 | 3 | 0 | wallstreetbets 5 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19to7b4ttwx37/) |
| SOXS | 2026-12-05 00:55 | mention spike | 2 | 5.71 | 2 | 0 | wallstreetbets 2 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19to699ng9bwh/) |
| AMD | 2026-12-05 00:55 | mention spike | 17 | 48.43 | 15 | 0 | wallstreetbets 17 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydve4n/comment/19tovn7oa4kat/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
