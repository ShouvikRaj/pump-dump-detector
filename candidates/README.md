# Stage 1 candidates

Updated 2026-12-12T01:12:53Z by run `48910969204`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| DELL | 2026-12-11 17:14 | mention spike | 16 | 2.43 | 13 | 0 | wallstreetbets 15, smallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yio1bz/) |
| GOOG | 2026-12-12 01:04 | mention spike | 90 | 24.29 | 61 | 0 | wallstreetbets 90 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yic56u/) |
| TLT | 2026-12-12 01:04 | mention spike | 10 | 3.86 | 8 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzahaodxpj4/) |
| CRWV | 2026-12-12 01:12 | mention spike | 18 | 6.57 | 14 | 0 | wallstreetbets 18 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yim5jp/) |
| IREN | 2026-12-12 01:12 | mention spike | 13 | 3.0 | 12 | 0 | wallstreetbets 13 | Nasdaq | #28 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tz9mgrqeflu/) |
| GME | 2026-12-10 00:39 | mention spike | 15 | 22.14 | 12 | 0 | wallstreetbets 15 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yim0f3/) |
| SGOV | 2026-12-11 00:50 | mention spike | 3 | 5.71 | 3 | 0 | wallstreetbets 3 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yi8tuz/comment/19tyyh7g1dd7l/) |
| AMC | 2026-12-11 00:50 | mention spike | 2 | 5.43 | 2 | 0 | wallstreetbets 2 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimexp/) |
| AVGO | 2026-12-11 00:50 | mention spike | 31 | 23.86 | 23 | 0 | wallstreetbets 31 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yi8tuz/comment/19tyyli7xvk83/) |
| BYND | 2026-12-11 00:50 | mention spike | 6 | 11.43 | 6 | 0 | wallstreetbets 6 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yi8tuz/comment/19tyu0u4dojdv/) |
| IBKR | 2026-12-11 00:50 | mention spike | 4 | 8.29 | 4 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yicxnl/comment/19tyugy1x10f8/) |
| MOBX | 2026-12-11 00:50 | mention spike | 2 | 2.43 | 2 | 0 | pennystocks 2 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yhz0g8/) |
| TQQQ | 2026-12-11 03:05 | mention spike | 7 | 5.0 | 7 | 0 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yihycj/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
