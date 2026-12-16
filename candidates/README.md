# Stage 1 candidates

Updated 2026-12-16T00:16:49Z by run `49681240624`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ORCL | 2026-12-14 21:43 | mention spike | 42 | 44.0 | 26 | 0 | wallstreetbets 42 | NYSE | #24 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylr7vs/comment/19u6jdqjy7w6d/) |
| GLD | 2026-12-15 01:07 | mention spike | 2 | 5.57 | 2 | 0 | wallstreetbets 2 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yldnac/comment/19u62jsgor4ys/) |
| ASTS | 2026-12-15 01:07 | mention spike | 6 | 9.29 | 4 | 2 | wallstreetbets 6 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yle1xd/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
