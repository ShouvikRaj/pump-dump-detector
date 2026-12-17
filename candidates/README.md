# Stage 1 candidates

Updated 2026-12-17T13:36:02Z by run `50065238082`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| OLB | 2026-12-17 10:56 | mention spike | 10 | 0.0 | 7 | 1 | pennystocks 10 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1ymzvvl/) |
| MRNA | 2026-12-17 13:36 | mention spike | 23 | 0.57 | 18 | 0 | wallstreetbets 23 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yn01h0/comment/19u9ef5srpjb6/) |
| MRVL | 2026-12-17 00:55 | mention spike | 8 | 2.86 | 6 | 0 | wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yn01h0/comment/19u9c427a1rsz/) |
| BZAI | 2026-12-17 00:44 | mention spike | 9 | 1.0 | 5 | 1 | pennystocks 9 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1ymzvvl/) |
| JPM | 2026-12-17 00:55 | mention spike | 8 | 4.71 | 4 | 0 | wallstreetbets 8 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ymkibw/comment/19u8l4v0kopsw/) |
| INTC | 2026-12-16 00:51 | mention spike | 20 | 8.29 | 7 | 0 | wallstreetbets 20 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yn01h0/comment/19u9ej1od9jpd/) |
| NYT | 2026-12-17 00:44 | mention spike | 4 | 4.86 | 4 | 0 | wallstreetbets 4 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yn01h0/comment/19u9diaf96ozl/) |
| BYND | 2026-12-16 00:51 | mention spike | 5 | 15.57 | 4 | 0 | wallstreetbets 3, smallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ymkdi7/comment/19u88m54ikp0g/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
