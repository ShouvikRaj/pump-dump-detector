# Stage 1 candidates

Updated 2026-12-06T18:06:05Z by run `47682548821`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ECC | 2026-12-06 00:54 | mention spike | 14 | 7.43 | 13 | 0 | wallstreetbets 14 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yd4vc2/comment/19totslan4b7n/) |
| DJT | 2026-12-06 00:45 | mention spike | 4 | 7.43 | 4 | 0 | wallstreetbets 3, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydphgp/) |
| SMCI | 2026-12-05 00:55 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| VTI | 2026-12-04 23:12 | mention spike | 0 |  | 0 | 0 |  | NYSE Arca |  |  |
| VOO | 2026-12-05 00:55 | mention spike | 2 | 20.0 | 2 | 0 | wallstreetbets 2 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ydseio/comment/19toxtdh0hb4x/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
