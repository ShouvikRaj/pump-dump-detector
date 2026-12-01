# Stage 1 candidates

Updated 2026-12-01T15:03:07Z by run `46673525252`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BE | 2026-12-01 13:41 | mention spike | 10 | 0.0 | 9 | 0 | wallstreetbets 10 | NYSE | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9ks20/) |
| GOOG | 2026-12-01 00:44 | mention spike | 55 | 20.14 | 35 | 0 | wallstreetbets 54, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9drxr/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 39 | 19.14 | 22 | 0 | wallstreetbets 39 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tguufxqkggx/) |
| HOOD | 2026-12-01 00:44 | mention spike | 14 | 6.14 | 13 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9kmly/) |
| PANW | 2026-12-01 00:44 | mention spike | 9 | 1.14 | 6 | 0 | wallstreetbets 9 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9nb7d/) |
| LAES | 2026-11-30 18:54 | mention spike | 5 | 3.57 | 5 | 0 | pennystocks 3, smallstreetbets 1, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1y9g2es/) |
| TSLA | 2026-11-30 15:22 | mention spike | 18 | 26.0 | 16 | 0 | wallstreetbets 18 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9u2jf/) |
| SPCX | 2026-12-01 00:44 | mention spike | 33 | 24.86 | 27 | 0 | wallstreetbets 33 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tgu4ure3jad/) |
| MSTR | 2026-12-01 00:44 | mention spike | 11 | 15.14 | 8 | 0 | wallstreetbets 11 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9jqwq/comment/19tgnmsmegxr7/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
