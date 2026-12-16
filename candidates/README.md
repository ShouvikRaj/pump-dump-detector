# Stage 1 candidates

Updated 2026-12-16T09:43:54Z by run `49766913166`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BYND | 2026-12-16 00:51 | mention spike | 36 | 7.14 | 24 | 1 | wallstreetbets 32, smallstreetbets 3, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yluczn/) |
| INTC | 2026-12-16 00:51 | mention spike | 12 | 6.14 | 8 | 0 | wallstreetbets 12 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylr7vs/comment/19u6heudi9vad/) |
| EWY | 2026-12-16 00:51 | mention spike | 3 | 1.86 | 3 | 0 | wallstreetbets 3 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yldnac/comment/19u5x91d565et/) |
| ANT | 2026-12-16 00:51 | mention spike | 562 | 243.14 | 309 | 0 | wallstreetbets 560, smallstreetbets 2 | Nasdaq | #13 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylvqo1/) |
| ORCL | 2026-12-14 21:43 | mention spike | 96 | 62.29 | 51 | 0 | wallstreetbets 96 | NYSE | #23 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylr7vs/comment/19u6jdqjy7w6d/) |
| GLD | 2026-12-15 01:07 | mention spike | 6 | 6.43 | 4 | 0 | wallstreetbets 6 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yldnac/comment/19u62jsgor4ys/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
