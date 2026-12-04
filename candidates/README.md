# Stage 1 candidates

Updated 2026-12-04T08:37:04Z by run `47298430883`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| MSTR | 2026-12-04 00:41 | mention spike | 41 | 21.14 | 34 | 0 | wallstreetbets 40, smallstreetbets 1 | Nasdaq | #19 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yca5bm/) |
| ECC | 2026-12-04 00:41 | mention spike | 8 | 3.43 | 8 | 0 | wallstreetbets 8 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc2uve/comment/19tkvps15ltvp/) |
| IONQ | 2026-12-04 00:41 | mention spike | 5 | 1.29 | 5 | 0 | wallstreetbets 5 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl5tfd19nj6/) |
| LAES | 2026-12-04 00:41 | mention spike | 25 | 13.29 | 20 | 0 | pennystocks 15, wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc2qqh/) |
| CRM | 2026-12-03 00:53 | mention spike | 1 | 13.57 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl5zw4bnkv7/) |
| ASML | 2026-12-03 00:53 | mention spike | 3 | 8.86 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycb8vi/comment/19tlqmwwtjplw/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
