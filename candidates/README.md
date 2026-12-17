# Stage 1 candidates

Updated 2026-12-17T00:44:49Z by run `49942249728`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BZAI | 2026-12-17 00:44 | mention spike | 10 | 0.86 | 6 | 0 | pennystocks 9, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1ym18ta/comment/19u80jrzsgdtv/) |
| NYT | 2026-12-17 00:44 | mention spike | 12 | 3.43 | 12 | 0 | wallstreetbets 12 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ym6yfz/comment/19u7gtd3hq19e/) |
| BYND | 2026-12-16 00:51 | mention spike | 15 | 12.0 | 14 | 1 | wallstreetbets 11, smallstreetbets 3, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ym772z/) |
| INTC | 2026-12-16 00:51 | mention spike | 7 | 7.86 | 6 | 0 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ym6yfz/comment/19u7us5a9jffl/) |
| EWY | 2026-12-16 00:51 | mention spike | 1 | 2.29 | 1 | 0 | wallstreetbets 1 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ylr7vs/comment/19u6opxyji9pf/) |
| ANT | 2026-12-16 00:51 | mention spike | 294 | 298.0 | 176 | 0 | wallstreetbets 294 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ymmsua/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
