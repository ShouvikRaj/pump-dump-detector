# Stage 1 candidates

Updated 2026-12-04T09:44:05Z by run `47308470451`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| MSTR | 2026-12-04 00:41 | mention spike | 36 | 21.86 | 30 | 0 | wallstreetbets 35, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yca5bm/) |
| ECC | 2026-12-04 00:41 | mention spike | 7 | 3.57 | 7 | 0 | wallstreetbets 7 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc2uve/comment/19tkvps15ltvp/) |
| IONQ | 2026-12-04 00:41 | mention spike | 4 | 1.43 | 4 | 0 | wallstreetbets 4 | NYSE | #29 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl5tfd19nj6/) |
| LAES | 2026-12-04 00:41 | mention spike | 23 | 13.57 | 18 | 0 | pennystocks 14, wallstreetbets 9 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc2qqh/) |
| CRM | 2026-12-03 00:53 | mention spike | 1 | 13.57 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl5zw4bnkv7/) |
| ASML | 2026-12-03 00:53 | mention spike | 3 | 8.86 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycb8vi/comment/19tlqmwwtjplw/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
