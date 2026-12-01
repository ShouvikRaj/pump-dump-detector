# Stage 1 candidates

Updated 2026-12-01T21:13:06Z by run `46746026232`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CBRS | 2026-12-01 17:14 | mention spike | 12 | 0.43 | 7 | 1 | wallstreetbets 12 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaae1x/) |
| HOOD | 2026-12-01 00:44 | mention spike | 14 | 6.0 | 12 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaba7y/) |
| BE | 2026-12-01 13:41 | mention spike | 9 | 0.14 | 8 | 0 | wallstreetbets 9 | NYSE | #6 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9ks20/) |
| GOOG | 2026-12-01 00:44 | mention spike | 14 | 24.86 | 12 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tguylazzhic/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 10 | 22.71 | 10 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th43nf4mq90/) |
| PANW | 2026-12-01 00:44 | mention spike | 1 | 2.29 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9nb7d/) |
| LAES | 2026-11-30 18:54 | mention spike | 4 | 4.29 | 4 | 0 | pennystocks 3, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1y9ugva/comment/19th6kuf3ghuq/) |
| TSLA | 2026-11-30 15:22 | mention spike | 14 | 26.86 | 14 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9u2jf/) |
| SPCX | 2026-12-01 00:44 | mention spike | 20 | 26.71 | 17 | 0 | wallstreetbets 20 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th3w8mgb0bp/) |
| MSTR | 2026-12-01 00:44 | mention spike | 5 | 15.86 | 5 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th3iq8x23c4/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
