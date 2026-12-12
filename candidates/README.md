# Stage 1 candidates

Updated 2026-12-12T14:52:45Z by run `48987906392`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| GOOG | 2026-12-12 01:04 | mention spike | 90 | 29.43 | 49 | 0 | wallstreetbets 90 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzg5u9kgsjn/) |
| IREN | 2026-12-12 01:12 | mention spike | 13 | 3.0 | 12 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tze75379vut/) |
| NBIS | 2026-12-12 01:34 | mention spike | 25 | 11.43 | 20 | 0 | wallstreetbets 25 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yiwenn/comment/19u02cdqui91f/) |
| NFLX | 2026-12-12 01:34 | mention spike | 23 | 4.57 | 15 | 0 | wallstreetbets 23 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzc44inzd6r/) |
| CRWV | 2026-12-12 01:12 | mention spike | 13 | 7.0 | 10 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yiwenn/) |
| DELL | 2026-12-11 17:14 | mention spike | 14 | 3.71 | 10 | 0 | wallstreetbets 13, smallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yio1bz/) |
| GOOGL | 2026-12-12 01:34 | mention spike | 36 | 26.86 | 18 | 0 | wallstreetbets 36 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzawb78y0sk/) |
| PFG | 2026-12-12 01:34 | mention spike | 4 | 0.86 | 4 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzejo0fniip/) |
| AMZN | 2026-12-12 01:34 | mention spike | 9 | 9.86 | 9 | 0 | wallstreetbets 9 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzg6y8zgdqc/) |
| TLT | 2026-12-12 01:04 | mention spike | 4 | 5.71 | 2 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yimayc/comment/19tzahaodxpj4/) |
| GME | 2026-12-10 00:39 | mention spike | 13 | 23.86 | 12 | 0 | wallstreetbets 13 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yim0f3/) |
| SGOV | 2026-12-11 00:50 | mention spike | 5 | 5.86 | 4 | 0 | wallstreetbets 5 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yim5jp/comment/19tzancl3sz0l/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
