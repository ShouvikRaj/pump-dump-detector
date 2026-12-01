# Stage 1 candidates

Updated 2026-12-01T13:41:08Z by run `46658463092`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| GOOG | 2026-12-01 00:44 | mention spike | 65 | 18.71 | 39 | 0 | wallstreetbets 64, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9drxr/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 47 | 18.0 | 22 | 0 | wallstreetbets 47 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tguufxqkggx/) |
| HOOD | 2026-12-01 00:44 | mention spike | 16 | 5.86 | 15 | 0 | wallstreetbets 16 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9kmly/) |
| LAES | 2026-11-30 18:54 | mention spike | 13 | 2.43 | 11 | 0 | pennystocks 7, wallstreetbets 4, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1y9g2es/) |
| PANW | 2026-12-01 00:44 | mention spike | 10 | 1.0 | 6 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9nb7d/) |
| BE | 2026-12-01 13:41 | mention spike | 10 | 0.0 | 9 | 0 | wallstreetbets 10 | NYSE | #3 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9ks20/) |
| TSLA | 2026-11-30 15:22 | mention spike | 29 | 24.43 | 23 | 0 | wallstreetbets 29 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9u2jf/) |
| SPCX | 2026-12-01 00:44 | mention spike | 40 | 24.0 | 32 | 0 | wallstreetbets 40 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tgu4ure3jad/) |
| MSTR | 2026-12-01 00:44 | mention spike | 15 | 14.57 | 12 | 0 | wallstreetbets 15 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9jqwq/comment/19tgnmsmegxr7/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
