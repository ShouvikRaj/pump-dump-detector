# Stage 1 candidates

Updated 2026-12-01T05:32:05Z by run `46583015487`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| GOOG | 2026-12-01 00:44 | mention spike | 62 | 18.86 | 38 | 0 | wallstreetbets 61, smallstreetbets 1 | Nasdaq | #24 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9drxr/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 52 | 18.57 | 24 | 0 | wallstreetbets 52 | Nasdaq | #30 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9jqwq/comment/19tfre22u0lwk/) |
| HOOD | 2026-12-01 00:44 | mention spike | 18 | 5.43 | 16 | 0 | wallstreetbets 18 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9kmly/) |
| LAES | 2026-11-30 18:54 | mention spike | 22 | 1.14 | 17 | 0 | pennystocks 14, wallstreetbets 6, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1y9g2es/) |
| MSTR | 2026-12-01 00:44 | mention spike | 26 | 13.71 | 19 | 0 | wallstreetbets 26 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y96vni/) |
| PANW | 2026-12-01 00:44 | mention spike | 10 | 1.0 | 6 | 0 | wallstreetbets 10 | Nasdaq | #13 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9nb7d/) |
| SPCX | 2026-12-01 00:44 | mention spike | 48 | 23.0 | 40 | 0 | wallstreetbets 48 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9qacr/comment/19tg44luo52jp/) |
| TSLA | 2026-11-30 15:22 | mention spike | 59 | 20.57 | 43 | 0 | wallstreetbets 59 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9u2jf/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
