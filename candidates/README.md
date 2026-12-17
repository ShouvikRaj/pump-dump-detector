# Stage 1 candidates

Updated 2026-12-17T14:55:33Z by run `50081418255`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| MRNA | 2026-12-17 13:36 | mention spike | 23 | 0.71 | 18 | 0 | wallstreetbets 22, smallstreetbets 1 | Nasdaq | #1 | [link](https://www.reddit.com/r/smallstreetbets/comments/1yn3w7e/) |
| OLB | 2026-12-17 10:56 | mention spike | 5 | 0.71 | 4 | 1 | pennystocks 5 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1ymzvvl/) |
| MRVL | 2026-12-17 00:55 | mention spike | 5 | 3.29 | 4 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yn01h0/comment/19u9c427a1rsz/) |
| BZAI | 2026-12-17 00:44 | mention spike | 6 | 1.43 | 5 | 1 | pennystocks 6 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1ymzvvl/) |
| JPM | 2026-12-17 00:55 | mention spike | 5 | 5.14 | 3 | 0 | wallstreetbets 5 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ymkibw/comment/19u8l4v0kopsw/) |
| INTC | 2026-12-16 00:51 | mention spike | 19 | 8.29 | 6 | 0 | wallstreetbets 19 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yn01h0/comment/19u9ej1od9jpd/) |
| NYT | 2026-12-17 00:44 | mention spike | 5 | 4.71 | 5 | 0 | wallstreetbets 5 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhkehc/comment/19u9eti1r8h36/) |
| BYND | 2026-12-16 00:51 | mention spike | 3 | 15.86 | 2 | 0 | wallstreetbets 2, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ymkdi7/comment/19u88m54ikp0g/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
