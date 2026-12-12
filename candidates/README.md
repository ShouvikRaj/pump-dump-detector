# Stage 1 candidates

Updated 2026-12-12T04:31:36Z by run `48930963078`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CRWV | 2026-12-12 01:12 | mention spike | 19 | 6.71 | 14 | 0 | wallstreetbets 19 | Nasdaq | #17 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yis3lh/) |
| DELL | 2026-12-11 17:14 | mention spike | 20 | 2.86 | 13 | 0 | wallstreetbets 19, smallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yio1bz/) |
| GOOG | 2026-12-12 01:04 | mention spike | 136 | 25.43 | 78 | 0 | wallstreetbets 136 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yic56u/) |
| GOOGL | 2026-12-12 01:34 | mention spike | 68 | 25.0 | 35 | 0 | wallstreetbets 68 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzawb78y0sk/) |
| IREN | 2026-12-12 01:12 | mention spike | 13 | 3.43 | 12 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tze75379vut/) |
| NBIS | 2026-12-12 01:34 | mention spike | 28 | 12.0 | 22 | 0 | wallstreetbets 28 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzapw6qi8aq/) |
| NFLX | 2026-12-12 01:34 | mention spike | 24 | 4.71 | 16 | 0 | wallstreetbets 24 | Nasdaq | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzc44inzd6r/) |
| PFG | 2026-12-12 01:34 | mention spike | 9 | 0.14 | 6 | 0 | wallstreetbets 9 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzejo0fniip/) |
| AMZN | 2026-12-12 01:34 | mention spike | 18 | 9.29 | 16 | 0 | wallstreetbets 18 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzg6y8zgdqc/) |
| TLT | 2026-12-12 01:04 | mention spike | 8 | 5.29 | 4 | 0 | wallstreetbets 8 | Nasdaq | #30 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzahaodxpj4/) |
| GME | 2026-12-10 00:39 | mention spike | 24 | 22.71 | 20 | 0 | wallstreetbets 24 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yim0f3/) |
| SGOV | 2026-12-11 00:50 | mention spike | 5 | 5.86 | 4 | 0 | wallstreetbets 5 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yim5jp/comment/19tzancl3sz0l/) |
| AMC | 2026-12-11 00:50 | mention spike | 1 | 5.86 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimexp/) |
| AVGO | 2026-12-11 00:50 | mention spike | 53 | 26.14 | 30 | 0 | wallstreetbets 53 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhxrpw/comment/19tzexzn1ttc4/) |
| BYND | 2026-12-11 00:50 | mention spike | 5 | 11.86 | 5 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yi8tuz/comment/19tyu0u4dojdv/) |
| IBKR | 2026-12-11 00:50 | mention spike | 4 | 9.29 | 4 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yi8tuz/comment/19tz8h31gfdb5/) |
| MOBX | 2026-12-11 00:50 | mention spike | 1 | 2.86 | 1 | 0 | pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yi38ci/comment/19tyz4giso1b8/) |
| TQQQ | 2026-12-11 03:05 | mention spike | 6 | 5.29 | 6 | 0 | wallstreetbets 6 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yihycj/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
