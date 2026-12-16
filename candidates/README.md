# Stage 1 candidates

Updated 2026-12-16T00:51:42Z by run `49685442034`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ANT | 2026-12-16 00:51 | mention spike | 579 | 180.71 | 316 | 0 | wallstreetbets 577, smallstreetbets 2 | Nasdaq | #29 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylvqo1/) |
| BYND | 2026-12-16 00:51 | mention spike | 34 | 7.14 | 22 | 1 | wallstreetbets 30, smallstreetbets 3, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yluczn/) |
| EWY | 2026-12-16 00:51 | mention spike | 16 | 0.0 | 15 | 0 | wallstreetbets 16 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yldnac/comment/19u5x91d565et/) |
| INTC | 2026-12-16 00:51 | mention spike | 16 | 5.14 | 10 | 0 | wallstreetbets 16 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylr7vs/comment/19u6heudi9vad/) |
| ORCL | 2026-12-14 21:43 | mention spike | 110 | 45.29 | 61 | 0 | wallstreetbets 110 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylr7vs/comment/19u6jdqjy7w6d/) |
| GLD | 2026-12-15 01:07 | mention spike | 7 | 5.86 | 4 | 0 | wallstreetbets 7 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yldnac/comment/19u62jsgor4ys/) |
| ASTS | 2026-12-15 01:07 | mention spike | 13 | 9.29 | 10 | 2 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yle1xd/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
