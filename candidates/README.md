# Stage 1 candidates

Updated 2026-12-15T16:29:18Z by run `49589643404`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ORCL | 2026-12-14 21:43 | mention spike | 212 | 20.57 | 119 | 1 | wallstreetbets 211, smallstreetbets 1 | NYSE | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yldnac/comment/19u5u6ec43mqp/) |
| GLD | 2026-12-15 01:07 | mention spike | 8 | 4.71 | 1 | 0 | wallstreetbets 8 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yky1q7/comment/19u512mo09ni9/) |
| ASTS | 2026-12-15 01:07 | mention spike | 7 | 9.71 | 4 | 2 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yle1xd/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
