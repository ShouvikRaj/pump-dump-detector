# Stage 1 candidates

Updated 2026-12-12T21:31:20Z by run `49028599101`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| NFLX | 2026-12-12 01:34 | mention spike | 1 | 7.14 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzc44inzd6r/) |
| GOOG | 2026-12-12 01:04 | mention spike | 10 | 37.71 | 7 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzg5u9kgsjn/) |
| IREN | 2026-12-12 01:12 | mention spike | 5 | 4.43 | 4 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yjcqtj/) |
| NBIS | 2026-12-12 01:34 | mention spike | 2 | 13.43 | 2 | 0 | smallstreetbets 1, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yj9n2z/comment/19u0uzqxt6eit/) |
| CRWV | 2026-12-12 01:12 | mention spike | 6 | 8.0 | 4 | 0 | wallstreetbets 6 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yjcqtj/) |
| DELL | 2026-12-11 17:14 | mention spike | 2 | 5.29 | 2 | 0 | smallstreetbets 1, wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yio1bz/) |
| GOOGL | 2026-12-12 01:34 | mention spike | 1 | 28.71 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzawb78y0sk/) |
| PFG | 2026-12-12 01:34 | mention spike | 1 | 1.29 | 1 | 0 | wallstreetbets 1 | Nasdaq | #8 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzejo0fniip/) |
| AMZN | 2026-12-12 01:34 | mention spike | 2 | 10.29 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzg6y8zgdqc/) |
| TLT | 2026-12-12 01:04 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| GME | 2026-12-10 00:39 | mention spike | 1 | 24.0 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yinver/comment/19tzg1nlxom5d/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
