# Stage 1 candidates

Updated 2026-12-04T07:28:05Z by run `47289169033`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ECC | 2026-12-04 00:41 | mention spike | 13 | 2.71 | 12 | 0 | wallstreetbets 13 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc2uve/comment/19tkvps15ltvp/) |
| MSTR | 2026-12-04 00:41 | mention spike | 48 | 20.29 | 36 | 0 | wallstreetbets 47, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yca5bm/) |
| IONQ | 2026-12-04 00:41 | mention spike | 8 | 0.86 | 8 | 1 | wallstreetbets 8 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl5tfd19nj6/) |
| LAES | 2026-12-04 00:41 | mention spike | 29 | 12.71 | 21 | 0 | pennystocks 15, wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc2qqh/) |
| CRM | 2026-12-03 00:53 | mention spike | 1 | 13.57 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl5zw4bnkv7/) |
| ASML | 2026-12-03 00:53 | mention spike | 3 | 9.0 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycb8vi/comment/19tlqmwwtjplw/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
