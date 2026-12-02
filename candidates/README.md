# Stage 1 candidates

Updated 2026-12-02T00:26:14Z by run `46777544098`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CBRS | 2026-12-01 17:14 | mention spike | 12 | 0.43 | 7 | 1 | wallstreetbets 12 | Nasdaq | #23 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaae1x/) |
| CRDO | 2026-12-01 21:53 | mention spike | 21 | 0.71 | 16 | 0 | wallstreetbets 21 | Nasdaq | #5 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thm4lvr8fz9/) |
| MRVL | 2026-12-01 21:53 | mention spike | 96 | 4.43 | 66 | 0 | wallstreetbets 96 | Nasdaq | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaadn2/) |
| HOOD | 2026-12-01 00:44 | mention spike | 4 | 7.29 | 3 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaba7y/) |
| BE | 2026-12-01 13:41 | mention spike | 1 | 1.57 | 1 | 0 | wallstreetbets 1 | NYSE | #15 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tguyzabixr5/) |
| GOOG | 2026-12-01 00:44 | mention spike | 15 | 29.0 | 14 | 0 | wallstreetbets 15 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thm4x706hgj/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 11 | 27.29 | 7 | 0 | wallstreetbets 11 | Nasdaq | #24 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thlm8n04ter/) |
| PANW | 2026-12-01 00:44 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| LAES | 2026-11-30 18:54 | mention spike | 4 | 4.43 | 4 | 0 | pennystocks 3, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1y9ugva/comment/19th6kuf3ghuq/) |
| TSLA | 2026-11-30 15:22 | mention spike | 15 | 28.29 | 14 | 0 | wallstreetbets 15 | Nasdaq | #8 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaj3af/) |
| SPCX | 2026-12-01 00:44 | mention spike | 17 | 29.0 | 13 | 0 | wallstreetbets 17 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thlm8n04ter/) |
| MSTR | 2026-12-01 00:44 | mention spike | 3 | 17.57 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thjsmwrzjs2/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
