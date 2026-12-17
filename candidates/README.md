# Stage 1 candidates

Updated 2026-12-17T17:48:49Z by run `50118070496`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| MRNA | 2026-12-17 13:36 | mention spike | 35 | 0.71 | 29 | 0 | wallstreetbets 34, smallstreetbets 1 | Nasdaq | #1 | [link](https://www.reddit.com/r/smallstreetbets/comments/1yn3w7e/) |
| OLB | 2026-12-17 10:56 | mention spike | 1 | 1.29 | 1 | 1 | pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1ymzvvl/) |
| MRVL | 2026-12-17 00:55 | mention spike | 5 | 3.71 | 5 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yn01h0/comment/19u9lr1wbgr9d/) |
| BZAI | 2026-12-17 00:44 | mention spike | 4 | 1.71 | 4 | 1 | pennystocks 4 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1ymzvvl/) |
| JPM | 2026-12-17 00:55 | mention spike | 3 | 5.43 | 1 | 0 | wallstreetbets 3 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ymkibw/comment/19u8l4v0kopsw/) |
| INTC | 2026-12-16 00:51 | mention spike | 5 | 10.43 | 5 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yn01h0/comment/19u9nqam3bbb8/) |
| NYT | 2026-12-17 00:44 | mention spike | 3 | 5.0 | 3 | 0 | wallstreetbets 3 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhkehc/comment/19u9eti1r8h36/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
