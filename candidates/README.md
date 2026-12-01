# Stage 1 candidates

Updated 2026-12-01T21:43:05Z by run `46750938586`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CBRS | 2026-12-01 17:14 | mention spike | 12 | 0.43 | 7 | 1 | wallstreetbets 12 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaae1x/) |
| HOOD | 2026-12-01 00:44 | mention spike | 10 | 6.57 | 8 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaba7y/) |
| BE | 2026-12-01 13:41 | mention spike | 7 | 0.43 | 6 | 0 | wallstreetbets 7 | NYSE | #25 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tguyzabixr5/) |
| GOOG | 2026-12-01 00:44 | mention spike | 13 | 24.86 | 11 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tguylazzhic/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 9 | 22.57 | 9 | 0 | wallstreetbets 9 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th43nf4mq90/) |
| PANW | 2026-12-01 00:44 | mention spike | 1 | 2.29 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9nb7d/) |
| LAES | 2026-11-30 18:54 | mention spike | 4 | 4.29 | 4 | 0 | pennystocks 3, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1y9ugva/comment/19th6kuf3ghuq/) |
| TSLA | 2026-11-30 15:22 | mention spike | 12 | 27.0 | 12 | 0 | wallstreetbets 12 | Nasdaq | #12 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9u2jf/) |
| SPCX | 2026-12-01 00:44 | mention spike | 14 | 27.57 | 12 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th3w8mgb0bp/) |
| MSTR | 2026-12-01 00:44 | mention spike | 4 | 16.0 | 4 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th3iq8x23c4/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
