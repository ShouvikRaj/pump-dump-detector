# Stage 1 candidates

Updated 2026-12-01T21:03:04Z by run `46743578548`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BE | 2026-12-01 13:41 | mention spike | 10 | 0.0 | 9 | 0 | wallstreetbets 10 | NYSE | #3 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9ks20/) |
| CBRS | 2026-12-01 17:14 | mention spike | 12 | 0.57 | 7 | 1 | wallstreetbets 12 | Nasdaq | #24 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaae1x/) |
| HOOD | 2026-12-01 00:44 | mention spike | 15 | 5.86 | 13 | 0 | wallstreetbets 15 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaba7y/) |
| GOOG | 2026-12-01 00:44 | mention spike | 15 | 24.71 | 13 | 0 | wallstreetbets 15 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tguylazzhic/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 10 | 23.0 | 10 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th43nf4mq90/) |
| PANW | 2026-12-01 00:44 | mention spike | 2 | 2.14 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9nb7d/) |
| LAES | 2026-11-30 18:54 | mention spike | 4 | 4.29 | 4 | 0 | pennystocks 3, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1y9ugva/comment/19th6kuf3ghuq/) |
| TSLA | 2026-11-30 15:22 | mention spike | 14 | 26.86 | 14 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9u2jf/) |
| SPCX | 2026-12-01 00:44 | mention spike | 25 | 26.0 | 22 | 0 | wallstreetbets 25 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th3w8mgb0bp/) |
| MSTR | 2026-12-01 00:44 | mention spike | 9 | 15.29 | 7 | 0 | wallstreetbets 9 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th3iq8x23c4/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
