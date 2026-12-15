# Stage 1 candidates

Updated 2026-12-15T16:53:35Z by run `49594982746`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ORCL | 2026-12-14 21:43 | mention spike | 205 | 21.57 | 115 | 1 | wallstreetbets 204, smallstreetbets 1 | NYSE | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yldnac/comment/19u5u6ec43mqp/) |
| GLD | 2026-12-15 01:07 | mention spike | 5 | 5.14 | 1 | 0 | wallstreetbets 5 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yky1q7/comment/19u512mo09ni9/) |
| ASTS | 2026-12-15 01:07 | mention spike | 7 | 9.71 | 4 | 2 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yle1xd/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
