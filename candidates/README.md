# Stage 1 candidates

Updated 2026-12-01T22:36:05Z by run `46760500481`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CBRS | 2026-12-01 17:14 | mention spike | 12 | 0.43 | 7 | 1 | wallstreetbets 12 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaae1x/) |
| CRDO | 2026-12-01 21:53 | mention spike | 15 | 0.57 | 11 | 0 | wallstreetbets 15 | Nasdaq | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thg9fj1cvz7/) |
| MRVL | 2026-12-01 21:53 | mention spike | 77 | 4.57 | 52 | 0 | wallstreetbets 77 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaadn2/) |
| HOOD | 2026-12-01 00:44 | mention spike | 7 | 7.0 | 6 | 0 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaba7y/) |
| BE | 2026-12-01 13:41 | mention spike | 4 | 0.86 | 3 | 0 | wallstreetbets 4 | NYSE | #21 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tguyzabixr5/) |
| GOOG | 2026-12-01 00:44 | mention spike | 15 | 25.0 | 14 | 0 | wallstreetbets 15 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thfybdlohy9/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 9 | 22.57 | 8 | 0 | wallstreetbets 9 | Nasdaq | #29 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thg9ae8vb38/) |
| PANW | 2026-12-01 00:44 | mention spike | 1 | 2.29 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9nb7d/) |
| LAES | 2026-11-30 18:54 | mention spike | 4 | 4.29 | 4 | 0 | pennystocks 3, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1y9ugva/comment/19th6kuf3ghuq/) |
| TSLA | 2026-11-30 15:22 | mention spike | 11 | 27.0 | 11 | 0 | wallstreetbets 11 | Nasdaq | #4 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9u2jf/) |
| SPCX | 2026-12-01 00:44 | mention spike | 18 | 27.29 | 15 | 0 | wallstreetbets 18 | Nasdaq | #18 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thg9ae8vb38/) |
| MSTR | 2026-12-01 00:44 | mention spike | 2 | 16.29 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th3iq8x23c4/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
