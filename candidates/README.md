# Stage 1 candidates

Updated 2026-12-01T23:29:07Z by run `46769400885`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CBRS | 2026-12-01 17:14 | mention spike | 12 | 0.43 | 7 | 1 | wallstreetbets 12 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaae1x/) |
| CRDO | 2026-12-01 21:53 | mention spike | 15 | 0.57 | 11 | 0 | wallstreetbets 15 | Nasdaq | #3 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thg9fj1cvz7/) |
| MRVL | 2026-12-01 21:53 | mention spike | 76 | 4.57 | 52 | 0 | wallstreetbets 76 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaadn2/) |
| HOOD | 2026-12-01 00:44 | mention spike | 4 | 7.43 | 3 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaba7y/) |
| BE | 2026-12-01 13:41 | mention spike | 1 | 1.29 | 1 | 0 | wallstreetbets 1 | NYSE | #15 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tguyzabixr5/) |
| GOOG | 2026-12-01 00:44 | mention spike | 14 | 25.14 | 13 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thfybdlohy9/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 8 | 22.57 | 7 | 0 | wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thg9ae8vb38/) |
| PANW | 2026-12-01 00:44 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| LAES | 2026-11-30 18:54 | mention spike | 4 | 4.29 | 4 | 0 | pennystocks 3, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1y9ugva/comment/19th6kuf3ghuq/) |
| TSLA | 2026-11-30 15:22 | mention spike | 11 | 26.86 | 11 | 0 | wallstreetbets 11 | Nasdaq | #8 | [link](https://www.reddit.com/r/wallstreetbets/comments/1y9u2jf/) |
| SPCX | 2026-12-01 00:44 | mention spike | 13 | 27.71 | 11 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thg9ae8vb38/) |
| MSTR | 2026-12-01 00:44 | mention spike | 2 | 16.29 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th3iq8x23c4/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
