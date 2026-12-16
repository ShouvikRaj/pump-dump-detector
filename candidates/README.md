# Stage 1 candidates

Updated 2026-12-16T15:03:19Z by run `49827010085`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BYND | 2026-12-16 00:51 | mention spike | 27 | 8.43 | 20 | 2 | wallstreetbets 23, smallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ym772z/) |
| INTC | 2026-12-16 00:51 | mention spike | 7 | 6.86 | 6 | 0 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylr7vs/comment/19u6heudi9vad/) |
| EWY | 2026-12-16 00:51 | mention spike | 0 |  | 0 | 0 |  | NYSE Arca |  |  |
| ANT | 2026-12-16 00:51 | mention spike | 486 | 259.29 | 287 | 0 | wallstreetbets 484, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylvqo1/) |
| ORCL | 2026-12-14 21:43 | mention spike | 49 | 68.57 | 31 | 0 | wallstreetbets 49 | NYSE | #28 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ym6yfz/comment/19u7lgnsjqj1e/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
