# Stage 1 candidates

Updated 2026-12-12T06:43:13Z by run `48942906312`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CRWV | 2026-12-12 01:12 | mention spike | 17 | 6.86 | 12 | 0 | wallstreetbets 17 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yiwenn/) |
| DELL | 2026-12-11 17:14 | mention spike | 20 | 2.86 | 13 | 0 | wallstreetbets 19, smallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yio1bz/) |
| GOOG | 2026-12-12 01:04 | mention spike | 134 | 25.14 | 77 | 0 | wallstreetbets 134 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yic56u/) |
| IREN | 2026-12-12 01:12 | mention spike | 13 | 3.43 | 12 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tze75379vut/) |
| NFLX | 2026-12-12 01:34 | mention spike | 23 | 4.86 | 15 | 0 | wallstreetbets 23 | Nasdaq | #16 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzc44inzd6r/) |
| NBIS | 2026-12-12 01:34 | mention spike | 27 | 12.0 | 21 | 0 | wallstreetbets 27 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzapw6qi8aq/) |
| GOOGL | 2026-12-12 01:34 | mention spike | 64 | 25.43 | 34 | 0 | wallstreetbets 64 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzawb78y0sk/) |
| PFG | 2026-12-12 01:34 | mention spike | 8 | 0.29 | 6 | 0 | wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzejo0fniip/) |
| AMZN | 2026-12-12 01:34 | mention spike | 18 | 8.71 | 16 | 0 | wallstreetbets 18 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzg6y8zgdqc/) |
| TLT | 2026-12-12 01:04 | mention spike | 8 | 5.29 | 4 | 0 | wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzahaodxpj4/) |
| GME | 2026-12-10 00:39 | mention spike | 23 | 22.71 | 20 | 0 | wallstreetbets 23 | NYSE | #20 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yim0f3/) |
| SGOV | 2026-12-11 00:50 | mention spike | 5 | 6.14 | 4 | 0 | wallstreetbets 5 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yim5jp/comment/19tzancl3sz0l/) |
| AMC | 2026-12-11 00:50 | mention spike | 1 | 6.14 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimexp/) |
| AVGO | 2026-12-11 00:50 | mention spike | 51 | 26.57 | 29 | 0 | wallstreetbets 51 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yivn35/) |
| BYND | 2026-12-11 00:50 | mention spike | 4 | 12.0 | 4 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yi8tuz/comment/19tyu0u4dojdv/) |
| IBKR | 2026-12-11 00:50 | mention spike | 3 | 9.57 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yi8tuz/comment/19tz8h31gfdb5/) |
| MOBX | 2026-12-11 00:50 | mention spike | 1 | 2.86 | 1 | 0 | pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yi38ci/comment/19tyz4giso1b8/) |
| TQQQ | 2026-12-11 03:05 | mention spike | 6 | 5.14 | 6 | 0 | wallstreetbets 6 | Nasdaq | #23 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yihycj/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
