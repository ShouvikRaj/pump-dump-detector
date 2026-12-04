# Stage 1 candidates

Updated 2026-12-04T11:14:06Z by run `47322980183`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| MSTR | 2026-12-04 00:41 | mention spike | 29 | 23.43 | 25 | 0 | wallstreetbets 28, smallstreetbets 1 | Nasdaq | #16 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yclho3/) |
| ECC | 2026-12-04 00:41 | mention spike | 6 | 3.71 | 6 | 0 | wallstreetbets 6 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc2uve/comment/19tkvps15ltvp/) |
| IONQ | 2026-12-04 00:41 | mention spike | 3 | 1.57 | 3 | 0 | wallstreetbets 3 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl5tfd19nj6/) |
| LAES | 2026-12-04 00:41 | mention spike | 19 | 14.29 | 14 | 0 | pennystocks 14, wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yckoin/) |
| CRM | 2026-12-03 00:53 | mention spike | 1 | 13.57 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl5zw4bnkv7/) |
| ASML | 2026-12-03 00:53 | mention spike | 3 | 8.86 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycb8vi/comment/19tlqmwwtjplw/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
