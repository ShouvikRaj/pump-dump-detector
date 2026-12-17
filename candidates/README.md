# Stage 1 candidates

Updated 2026-12-17T03:53:40Z by run `49970993706`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| BZAI | 2026-12-17 00:44 | mention spike | 10 | 0.86 | 6 | 0 | pennystocks 9, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1ym18ta/comment/19u80jrzsgdtv/) |
| JPM | 2026-12-17 00:55 | mention spike | 14 | 4.0 | 9 | 0 | wallstreetbets 14 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ymkibw/comment/19u8l4v0kopsw/) |
| MRVL | 2026-12-17 00:55 | mention spike | 11 | 2.43 | 7 | 0 | wallstreetbets 11 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ymkibw/comment/19u8lqutppw9x/) |
| INTC | 2026-12-16 00:51 | mention spike | 21 | 8.29 | 8 | 0 | wallstreetbets 21 | Nasdaq | #29 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ymkibw/comment/19u8lw9828ntu/) |
| NYT | 2026-12-17 00:44 | mention spike | 10 | 3.86 | 9 | 0 | wallstreetbets 10 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ymkibw/comment/19u89zrg1hz1f/) |
| BYND | 2026-12-16 00:51 | mention spike | 12 | 14.43 | 10 | 1 | wallstreetbets 8, smallstreetbets 3, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ym772z/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
