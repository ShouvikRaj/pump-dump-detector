# Stage 1 candidates

Updated 2026-12-16T23:40:57Z by run `49933672231`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BYND | 2026-12-16 00:51 | mention spike | 4 | 11.71 | 4 | 1 | wallstreetbets 3, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ym772z/) |
| INTC | 2026-12-16 00:51 | mention spike | 3 | 7.43 | 2 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ym6yfz/comment/19u7us5a9jffl/) |
| EWY | 2026-12-16 00:51 | mention spike | 0 |  | 0 | 0 |  | NYSE Arca |  |  |
| ANT | 2026-12-16 00:51 | mention spike | 127 | 294.86 | 85 | 0 | wallstreetbets 127 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ymmsua/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
