# Stage 1 candidates

Updated 2026-12-12T01:41:49Z by run `48913930542`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| AMZN | 2026-12-12 01:34 | mention spike | 20 | 8.86 | 17 | 0 | wallstreetbets 20 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzg6y8zgdqc/) |
| CRWV | 2026-12-12 01:12 | mention spike | 20 | 6.57 | 15 | 0 | wallstreetbets 20 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yis3lh/) |
| DELL | 2026-12-11 17:14 | mention spike | 22 | 2.43 | 14 | 0 | wallstreetbets 21, smallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yio1bz/) |
| GOOG | 2026-12-12 01:04 | mention spike | 137 | 24.43 | 78 | 0 | wallstreetbets 137 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yic56u/) |
| GOOGL | 2026-12-12 01:34 | mention spike | 70 | 23.14 | 36 | 0 | wallstreetbets 70 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzawb78y0sk/) |
| IREN | 2026-12-12 01:12 | mention spike | 13 | 3.29 | 12 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tze75379vut/) |
| NBIS | 2026-12-12 01:34 | mention spike | 30 | 11.86 | 23 | 0 | wallstreetbets 30 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzapw6qi8aq/) |
| NFLX | 2026-12-12 01:34 | mention spike | 25 | 4.43 | 17 | 0 | wallstreetbets 25 | Nasdaq | #12 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzc44inzd6r/) |
| PFG | 2026-12-12 01:34 | mention spike | 10 | 0.0 | 7 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzejo0fniip/) |
| TLT | 2026-12-12 01:04 | mention spike | 12 | 3.86 | 8 | 0 | wallstreetbets 12 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzahaodxpj4/) |
| GME | 2026-12-10 00:39 | mention spike | 26 | 22.14 | 22 | 0 | wallstreetbets 26 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yim0f3/) |
| SGOV | 2026-12-11 00:50 | mention spike | 5 | 5.71 | 4 | 0 | wallstreetbets 5 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yim5jp/comment/19tzancl3sz0l/) |
| AMC | 2026-12-11 00:50 | mention spike | 1 | 5.57 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimexp/) |
| AVGO | 2026-12-11 00:50 | mention spike | 58 | 23.86 | 34 | 0 | wallstreetbets 58 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhxrpw/comment/19tzexzn1ttc4/) |
| BYND | 2026-12-11 00:50 | mention spike | 6 | 11.43 | 6 | 0 | wallstreetbets 6 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yi8tuz/comment/19tyu0u4dojdv/) |
| IBKR | 2026-12-11 00:50 | mention spike | 5 | 8.29 | 5 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yi8tuz/comment/19tz8h31gfdb5/) |
| MOBX | 2026-12-11 00:50 | mention spike | 1 | 2.86 | 1 | 0 | pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yi38ci/comment/19tyz4giso1b8/) |
| TQQQ | 2026-12-11 03:05 | mention spike | 9 | 4.86 | 9 | 0 | wallstreetbets 9 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yihycj/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
