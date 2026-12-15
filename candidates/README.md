# Stage 1 candidates

Updated 2026-12-15T12:30:06Z by run `49540148485`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| GLD | 2026-12-15 01:07 | mention spike | 16 | 3.57 | 5 | 0 | wallstreetbets 16 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yky1q7/comment/19u512mo09ni9/) |
| ORCL | 2026-12-14 21:43 | mention spike | 235 | 15.14 | 128 | 1 | wallstreetbets 234, smallstreetbets 1 | NYSE | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ykqp6w/) |
| ASTS | 2026-12-15 01:07 | mention spike | 14 | 8.57 | 11 | 2 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yle1xd/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
