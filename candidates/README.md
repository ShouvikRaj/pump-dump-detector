# Stage 1 candidates

Updated 2026-12-04T00:41:07Z by run `47236710122`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ECC | 2026-12-04 00:41 | mention spike | 16 | 2.29 | 14 | 0 | wallstreetbets 16 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc2uve/comment/19tkvps15ltvp/) |
| IONQ | 2026-12-04 00:41 | mention spike | 10 | 0.57 | 10 | 1 | wallstreetbets 10 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl5tfd19nj6/) |
| LAES | 2026-12-04 00:41 | mention spike | 40 | 11.14 | 26 | 0 | wallstreetbets 25, pennystocks 15 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc2qqh/) |
| MSTR | 2026-12-04 00:41 | mention spike | 61 | 18.43 | 44 | 0 | wallstreetbets 61 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yca5bm/) |
| CRM | 2026-12-03 00:53 | mention spike | 13 | 11.86 | 13 | 0 | wallstreetbets 13 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl5zw4bnkv7/) |
| ASML | 2026-12-03 00:53 | mention spike | 6 | 8.43 | 6 | 1 | wallstreetbets 6 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5aob/comment/19tl676ektzds/) |
| JEM | 2026-12-02 00:40 | mention spike | 3 | 3.0 | 3 | 0 | pennystocks 1, smallstreetbets 1, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5fsj/) |
| ALAB | 2026-12-03 00:46 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
