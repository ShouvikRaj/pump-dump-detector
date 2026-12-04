# Stage 1 candidates

Updated 2026-12-04T17:43:04Z by run `47389012643`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| MSTR | 2026-12-04 00:41 | mention spike | 32 | 24.57 | 29 | 0 | wallstreetbets 29, smallstreetbets 3 | Nasdaq | #2 | [link](https://www.reddit.com/r/smallstreetbets/comments/1yctu1j/) |
| ECC | 2026-12-04 00:41 | mention spike | 1 | 4.43 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc2uve/comment/19tkvps15ltvp/) |
| IONQ | 2026-12-04 00:41 | mention spike | 3 | 1.57 | 3 | 0 | wallstreetbets 3 | NYSE | #22 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl5tfd19nj6/) |
| LAES | 2026-12-04 00:41 | mention spike | 4 | 16.43 | 3 | 0 | wallstreetbets 3, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yckoin/) |
| CRM | 2026-12-03 00:53 | mention spike | 2 | 13.57 | 2 | 0 | wallstreetbets 2 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yclfqf/comment/19tmedgrxuso1/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
