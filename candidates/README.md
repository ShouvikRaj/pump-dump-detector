# Stage 1 candidates

Updated 2026-12-16T17:28:36Z by run `49859284881`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BYND | 2026-12-16 00:51 | mention spike | 17 | 9.86 | 15 | 2 | wallstreetbets 13, smallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ym772z/) |
| INTC | 2026-12-16 00:51 | mention spike | 7 | 7.0 | 6 | 0 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ym6yfz/comment/19u7us5a9jffl/) |
| EWY | 2026-12-16 00:51 | mention spike | 0 |  | 0 | 0 |  | NYSE Arca |  |  |
| ANT | 2026-12-16 00:51 | mention spike | 223 | 294.14 | 154 | 0 | wallstreetbets 221, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylvqo1/) |
| ORCL | 2026-12-14 21:43 | mention spike | 23 | 72.71 | 18 | 0 | wallstreetbets 23 | NYSE | #21 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ym6yfz/comment/19u7un3zd3ra8/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
