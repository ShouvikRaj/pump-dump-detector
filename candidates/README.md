# Stage 1 candidates

Updated 2026-12-12T19:04:41Z by run `49013782137`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| NFLX | 2026-12-12 01:34 | mention spike | 3 | 6.86 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzc44inzd6r/) |
| GOOG | 2026-12-12 01:04 | mention spike | 22 | 37.14 | 18 | 0 | wallstreetbets 22 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzg5u9kgsjn/) |
| IREN | 2026-12-12 01:12 | mention spike | 5 | 4.14 | 5 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yj74th/) |
| NBIS | 2026-12-12 01:34 | mention spike | 2 | 13.57 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yiwenn/comment/19u02cdqui91f/) |
| CRWV | 2026-12-12 01:12 | mention spike | 8 | 7.43 | 7 | 0 | wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yiwenn/) |
| DELL | 2026-12-11 17:14 | mention spike | 5 | 4.86 | 5 | 0 | wallstreetbets 4, smallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yio1bz/) |
| GOOGL | 2026-12-12 01:34 | mention spike | 12 | 27.86 | 9 | 0 | wallstreetbets 12 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzawb78y0sk/) |
| PFG | 2026-12-12 01:34 | mention spike | 1 | 1.29 | 1 | 0 | wallstreetbets 1 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzejo0fniip/) |
| AMZN | 2026-12-12 01:34 | mention spike | 5 | 10.29 | 5 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzg6y8zgdqc/) |
| TLT | 2026-12-12 01:04 | mention spike | 1 | 5.86 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzahaodxpj4/) |
| GME | 2026-12-10 00:39 | mention spike | 5 | 24.29 | 5 | 0 | wallstreetbets 5 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yim0f3/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
