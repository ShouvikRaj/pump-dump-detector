# Stage 1 candidates

Updated 2026-12-04T05:55:07Z by run `47277133942`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ECC | 2026-12-04 00:41 | mention spike | 16 | 2.29 | 14 | 0 | wallstreetbets 16 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc2uve/comment/19tkvps15ltvp/) |
| MSTR | 2026-12-04 00:41 | mention spike | 56 | 19.14 | 39 | 0 | wallstreetbets 55, smallstreetbets 1 | Nasdaq | #12 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yca5bm/) |
| IONQ | 2026-12-04 00:41 | mention spike | 9 | 0.71 | 9 | 1 | wallstreetbets 9 | NYSE | #26 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl5tfd19nj6/) |
| LAES | 2026-12-04 00:41 | mention spike | 32 | 12.29 | 23 | 0 | wallstreetbets 17, pennystocks 15 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc2qqh/) |
| CRM | 2026-12-03 00:53 | mention spike | 1 | 13.57 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl5zw4bnkv7/) |
| ASML | 2026-12-03 00:53 | mention spike | 2 | 9.0 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl676ektzds/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
