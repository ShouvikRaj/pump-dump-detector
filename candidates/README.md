# Stage 1 candidates

Updated 2026-12-16T03:34:03Z by run `49710705307`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BYND | 2026-12-16 00:51 | mention spike | 36 | 7.29 | 24 | 1 | wallstreetbets 32, smallstreetbets 3, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yluczn/) |
| INTC | 2026-12-16 00:51 | mention spike | 14 | 5.57 | 10 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylr7vs/comment/19u6heudi9vad/) |
| EWY | 2026-12-16 00:51 | mention spike | 8 | 1.14 | 8 | 0 | wallstreetbets 8 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yldnac/comment/19u5x91d565et/) |
| ANT | 2026-12-16 00:51 | mention spike | 584 | 240.57 | 321 | 0 | wallstreetbets 582, smallstreetbets 2 | Nasdaq | #13 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylvqo1/) |
| ORCL | 2026-12-14 21:43 | mention spike | 102 | 60.86 | 56 | 0 | wallstreetbets 102 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylr7vs/comment/19u6jdqjy7w6d/) |
| GLD | 2026-12-15 01:07 | mention spike | 6 | 6.29 | 4 | 0 | wallstreetbets 6 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yldnac/comment/19u62jsgor4ys/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
