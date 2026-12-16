# Stage 1 candidates

Updated 2026-12-16T13:55:57Z by run `49813063609`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BYND | 2026-12-16 00:51 | mention spike | 35 | 7.43 | 23 | 2 | wallstreetbets 30, smallstreetbets 4, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ym772z/) |
| INTC | 2026-12-16 00:51 | mention spike | 10 | 6.43 | 6 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylr7vs/comment/19u6heudi9vad/) |
| EWY | 2026-12-16 00:51 | mention spike | 2 | 2.0 | 2 | 0 | wallstreetbets 2 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yldnac/comment/19u5x91d565et/) |
| ANT | 2026-12-16 00:51 | mention spike | 583 | 248.0 | 318 | 0 | wallstreetbets 581, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylvqo1/) |
| ORCL | 2026-12-14 21:43 | mention spike | 70 | 65.86 | 41 | 0 | wallstreetbets 70 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ym6yfz/comment/19u7lgnsjqj1e/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
