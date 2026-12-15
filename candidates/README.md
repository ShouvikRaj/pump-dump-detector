# Stage 1 candidates

Updated 2026-12-15T18:41:46Z by run `49617909021`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ORCL | 2026-12-14 21:43 | mention spike | 211 | 20.29 | 116 | 1 | wallstreetbets 210, smallstreetbets 1 | NYSE | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yldnac/comment/19u63hpwo2gv5/) |
| GLD | 2026-12-15 01:07 | mention spike | 3 | 5.43 | 2 | 0 | wallstreetbets 3 | NYSE Arca | #20 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yldnac/comment/19u62jsgor4ys/) |
| ASTS | 2026-12-15 01:07 | mention spike | 7 | 9.43 | 5 | 2 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yle1xd/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
