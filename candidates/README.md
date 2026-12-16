# Stage 1 candidates

Updated 2026-12-16T21:14:16Z by run `49906214695`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BYND | 2026-12-16 00:51 | mention spike | 13 | 10.43 | 12 | 2 | wallstreetbets 10, smallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ym772z/) |
| INTC | 2026-12-16 00:51 | mention spike | 6 | 7.14 | 5 | 0 | wallstreetbets 6 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ym6yfz/comment/19u7us5a9jffl/) |
| EWY | 2026-12-16 00:51 | mention spike | 0 |  | 0 | 0 |  | NYSE Arca |  |  |
| ANT | 2026-12-16 00:51 | mention spike | 200 | 284.43 | 142 | 0 | wallstreetbets 200 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylvqo1/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
