# Stage 1 candidates

Updated 2026-12-17T00:58:49Z by run `49944341481`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BZAI | 2026-12-17 00:44 | mention spike | 10 | 0.86 | 6 | 0 | pennystocks 9, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1ym18ta/comment/19u80jrzsgdtv/) |
| JPM | 2026-12-17 00:55 | mention spike | 11 | 3.57 | 8 | 0 | wallstreetbets 11 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ym6yfz/comment/19u7twtet1o82/) |
| MRVL | 2026-12-17 00:55 | mention spike | 12 | 2.14 | 9 | 0 | wallstreetbets 12 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ymcho6/comment/19u7s1er1nt39/) |
| NYT | 2026-12-17 00:44 | mention spike | 13 | 3.71 | 11 | 0 | wallstreetbets 13 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ymkibw/comment/19u89zrg1hz1f/) |
| BYND | 2026-12-16 00:51 | mention spike | 15 | 12.29 | 13 | 1 | wallstreetbets 11, smallstreetbets 3, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ym772z/) |
| INTC | 2026-12-16 00:51 | mention spike | 21 | 7.86 | 8 | 0 | wallstreetbets 21 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ymkibw/comment/19u874uwe5iua/) |
| EWY | 2026-12-16 00:51 | mention spike | 0 |  | 0 | 0 |  | NYSE Arca |  |  |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
