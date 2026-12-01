# Stage 1 candidates

Updated 2026-12-01T18:20:06Z by run `46713133776`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BE | 2026-12-01 13:41 | mention spike | 10 | 0.0 | 9 | 0 | wallstreetbets 10 | NYSE | #11 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9ks20/) |
| CBRS | 2026-12-01 17:14 | mention spike | 12 | 0.57 | 7 | 1 | wallstreetbets 12 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaae1x/) |
| HOOD | 2026-12-01 00:44 | mention spike | 14 | 6.29 | 12 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9kmly/) |
| GOOG | 2026-12-01 00:44 | mention spike | 16 | 25.43 | 14 | 0 | wallstreetbets 16 | Nasdaq | #7 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tguylazzhic/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 11 | 23.71 | 10 | 0 | wallstreetbets 11 | Nasdaq | #10 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th43nf4mq90/) |
| PANW | 2026-12-01 00:44 | mention spike | 2 | 2.14 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9nb7d/) |
| LAES | 2026-11-30 18:54 | mention spike | 4 | 3.86 | 4 | 0 | pennystocks 2, smallstreetbets 1, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1y9g2es/) |
| TSLA | 2026-11-30 15:22 | mention spike | 15 | 27.43 | 15 | 0 | wallstreetbets 15 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9u2jf/) |
| SPCX | 2026-12-01 00:44 | mention spike | 25 | 26.29 | 22 | 0 | wallstreetbets 25 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th3w8mgb0bp/) |
| MSTR | 2026-12-01 00:44 | mention spike | 10 | 15.29 | 8 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th3iq8x23c4/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
