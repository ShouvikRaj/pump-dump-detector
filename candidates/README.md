# Stage 1 candidates

Updated 2026-12-01T15:57:08Z by run `46684154626`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BE | 2026-12-01 13:41 | mention spike | 10 | 0.0 | 9 | 0 | wallstreetbets 10 | NYSE | #3 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9ks20/) |
| HOOD | 2026-12-01 00:44 | mention spike | 13 | 6.29 | 12 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9kmly/) |
| GOOG | 2026-12-01 00:44 | mention spike | 34 | 23.14 | 28 | 0 | wallstreetbets 33, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9drxr/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 23 | 21.43 | 17 | 0 | wallstreetbets 23 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tguufxqkggx/) |
| PANW | 2026-12-01 00:44 | mention spike | 3 | 2.0 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9nb7d/) |
| LAES | 2026-11-30 18:54 | mention spike | 4 | 3.71 | 4 | 0 | pennystocks 2, smallstreetbets 1, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1y9g2es/) |
| TSLA | 2026-11-30 15:22 | mention spike | 12 | 26.71 | 12 | 0 | wallstreetbets 12 | Nasdaq | #28 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9u2jf/) |
| SPCX | 2026-12-01 00:44 | mention spike | 27 | 25.71 | 24 | 0 | wallstreetbets 27 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tgu4ure3jad/) |
| MSTR | 2026-12-01 00:44 | mention spike | 11 | 15.14 | 8 | 0 | wallstreetbets 11 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9jqwq/comment/19tgnmsmegxr7/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
