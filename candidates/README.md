# Stage 1 candidates

Updated 2026-12-03T10:23:08Z by run `47084726716`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ASML | 2026-12-03 00:53 | mention spike | 15 | 6.71 | 12 | 0 | wallstreetbets 15 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yb7nw2/comment/19tjj7mvl1sro/) |
| CRM | 2026-12-03 00:53 | mention spike | 54 | 1.57 | 39 | 0 | wallstreetbets 54 | NYSE | #13 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybaiv9/comment/19tjanm7dq3ya/) |
| JEM | 2026-12-02 00:40 | mention spike | 8 | 2.0 | 8 | 0 | wallstreetbets 4, pennystocks 3, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ybq5zg/) |
| ALAB | 2026-12-03 00:46 | mention spike | 9 | 0.86 | 4 | 0 | wallstreetbets 9 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tistu81lheq/) |
| CRDO | 2026-12-01 21:53 | mention spike | 9 | 9.0 | 5 | 0 | wallstreetbets 9 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tiq93vqlt2d/) |
| MRVL | 2026-12-01 21:53 | mention spike | 31 | 29.43 | 25 | 0 | wallstreetbets 30, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| SLS | 2026-12-02 00:40 | mention spike | 1 | 5.29 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybaiv9/comment/19tj7q8zbwcqs/) |
| IREN | 2026-12-02 00:40 | mention spike | 14 | 12.14 | 7 | 0 | wallstreetbets 13, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| CBRS | 2026-12-01 17:14 | mention spike | 4 | 6.86 | 4 | 1 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yb5mn0/) |
| AVGO | 2026-12-02 00:40 | mention spike | 4 | 5.86 | 4 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybdou9/comment/19tjjmy50ufsw/) |
| MSFT | 2026-12-02 00:40 | mention spike | 13 | 15.29 | 13 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybaiv9/comment/19tj8tso5i1z6/) |
| RBRK | 2026-12-02 00:40 | mention spike | 1 | 3.57 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tira5phymp1/) |
| INTC | 2026-12-02 00:40 | mention spike | 5 | 8.43 | 4 | 0 | wallstreetbets 4, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ybanqb/comment/19tjhevu1qsx0/) |
| AMZN | 2026-12-02 01:39 | mention spike | 22 | 16.71 | 16 | 0 | wallstreetbets 22 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybbdg6/comment/19tjdby0hzwjm/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
