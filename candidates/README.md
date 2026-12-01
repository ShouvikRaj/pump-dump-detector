# Stage 1 candidates

Updated 2026-12-01T02:00:05Z by run `46557015896`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| GOOG | 2026-12-01 00:44 | mention spike | 63 | 18.14 | 38 | 0 | wallstreetbets 62, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9drxr/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 53 | 19.0 | 24 | 0 | wallstreetbets 53 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9jqwq/comment/19tfre22u0lwk/) |
| HOOD | 2026-12-01 00:44 | mention spike | 17 | 5.57 | 15 | 0 | wallstreetbets 17 | Nasdaq | #7 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9kmly/) |
| LAES | 2026-11-30 18:54 | mention spike | 26 | 0.57 | 21 | 0 | pennystocks 14, wallstreetbets 10, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1y9g2es/) |
| MSTR | 2026-12-01 00:44 | mention spike | 31 | 13.29 | 22 | 0 | wallstreetbets 31 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y96vni/) |
| PANW | 2026-12-01 00:44 | mention spike | 11 | 0.86 | 7 | 0 | wallstreetbets 11 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9nb7d/) |
| SPCX | 2026-12-01 00:44 | mention spike | 56 | 22.14 | 48 | 0 | wallstreetbets 56 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9jqwq/comment/19tftdct0x6ua/) |
| TSLA | 2026-11-30 15:22 | mention spike | 73 | 18.71 | 56 | 0 | wallstreetbets 73 | Nasdaq | #26 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9ihns/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
