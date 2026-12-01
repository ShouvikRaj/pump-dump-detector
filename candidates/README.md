# Stage 1 candidates

Updated 2026-12-01T12:37:08Z by run `46647058809`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| GOOG | 2026-12-01 00:44 | mention spike | 58 | 19.0 | 35 | 0 | wallstreetbets 57, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9drxr/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 47 | 18.0 | 21 | 0 | wallstreetbets 47 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9jqwq/comment/19tfre22u0lwk/) |
| HOOD | 2026-12-01 00:44 | mention spike | 16 | 5.71 | 14 | 0 | wallstreetbets 16 | Nasdaq | #15 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9kmly/) |
| LAES | 2026-11-30 18:54 | mention spike | 15 | 2.14 | 12 | 0 | pennystocks 8, wallstreetbets 5, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1y9g2es/) |
| PANW | 2026-12-01 00:44 | mention spike | 10 | 1.0 | 6 | 0 | wallstreetbets 10 | Nasdaq | #27 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9nb7d/) |
| TSLA | 2026-11-30 15:22 | mention spike | 51 | 21.43 | 37 | 0 | wallstreetbets 51 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9u2jf/) |
| SPCX | 2026-12-01 00:44 | mention spike | 44 | 23.43 | 35 | 0 | wallstreetbets 44 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9jqwq/comment/19tgoam6qa0v7/) |
| MSTR | 2026-12-01 00:44 | mention spike | 16 | 14.43 | 13 | 0 | wallstreetbets 16 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9jqwq/comment/19tgnmsmegxr7/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
