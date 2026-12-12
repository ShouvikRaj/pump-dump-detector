# Stage 1 candidates

Updated 2026-12-12T20:24:18Z by run `49021907864`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| NFLX | 2026-12-12 01:34 | mention spike | 2 | 7.0 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzc44inzd6r/) |
| GOOG | 2026-12-12 01:04 | mention spike | 16 | 37.14 | 12 | 0 | wallstreetbets 16 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzg5u9kgsjn/) |
| IREN | 2026-12-12 01:12 | mention spike | 7 | 4.14 | 6 | 0 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yjcqtj/) |
| NBIS | 2026-12-12 01:34 | mention spike | 2 | 13.29 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yiwenn/comment/19u02cdqui91f/) |
| CRWV | 2026-12-12 01:12 | mention spike | 8 | 7.57 | 7 | 0 | wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yjcqtj/) |
| DELL | 2026-12-11 17:14 | mention spike | 4 | 5.0 | 4 | 0 | wallstreetbets 3, smallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yio1bz/) |
| GOOGL | 2026-12-12 01:34 | mention spike | 8 | 28.0 | 7 | 0 | wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzawb78y0sk/) |
| PFG | 2026-12-12 01:34 | mention spike | 1 | 1.29 | 1 | 0 | wallstreetbets 1 | Nasdaq | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzejo0fniip/) |
| AMZN | 2026-12-12 01:34 | mention spike | 3 | 10.29 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzg6y8zgdqc/) |
| TLT | 2026-12-12 01:04 | mention spike | 1 | 5.86 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzahaodxpj4/) |
| GME | 2026-12-10 00:39 | mention spike | 3 | 23.86 | 3 | 0 | wallstreetbets 3 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yim0f3/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
