# Stage 1 candidates

Updated 2026-12-03T01:33:20Z by run `47011597030`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ASML | 2026-12-03 00:53 | mention spike | 14 | 7.14 | 11 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yb7nw2/comment/19tjbcurcf3s3/) |
| CRM | 2026-12-03 00:53 | mention spike | 55 | 1.43 | 40 | 0 | wallstreetbets 55 | NYSE | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybaiv9/comment/19tjanm7dq3ya/) |
| JEM | 2026-12-02 00:40 | mention spike | 10 | 1.57 | 8 | 0 | wallstreetbets 7, pennystocks 3 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yaz9ny/) |
| ALAB | 2026-12-03 00:46 | mention spike | 9 | 1.0 | 4 | 0 | wallstreetbets 9 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tistu81lheq/) |
| CRDO | 2026-12-01 21:53 | mention spike | 13 | 8.43 | 6 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tiq93vqlt2d/) |
| MRVL | 2026-12-01 21:53 | mention spike | 42 | 27.86 | 36 | 0 | wallstreetbets 41, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| SLS | 2026-12-02 00:40 | mention spike | 2 | 5.57 | 2 | 0 | pennystocks 1, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybaiv9/comment/19tj7q8zbwcqs/) |
| IREN | 2026-12-02 00:40 | mention spike | 16 | 13.14 | 9 | 0 | wallstreetbets 15, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| CBRS | 2026-12-01 17:14 | mention spike | 4 | 6.86 | 4 | 1 | wallstreetbets 4 | Nasdaq | #28 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yb5mn0/) |
| AVGO | 2026-12-02 00:40 | mention spike | 4 | 6.0 | 4 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybaiv9/comment/19tj7zannt7r9/) |
| MSFT | 2026-12-02 00:40 | mention spike | 19 | 14.71 | 18 | 0 | wallstreetbets 19 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybaiv9/comment/19tj8tso5i1z6/) |
| RBRK | 2026-12-02 00:40 | mention spike | 1 | 3.57 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tira5phymp1/) |
| INTC | 2026-12-02 00:40 | mention spike | 6 | 9.14 | 5 | 0 | wallstreetbets 6 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tisya2hfk2q/) |
| AMZN | 2026-12-02 01:39 | mention spike | 28 | 16.71 | 20 | 0 | wallstreetbets 28 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybbdg6/comment/19tjdby0hzwjm/) |
| PLTR | 2026-12-02 00:40 | mention spike | 6 | 5.43 | 5 | 0 | wallstreetbets 5, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ybanqb/comment/19tjb1wd3tcyr/) |
| USO | 2026-12-02 00:40 | mention spike | 5 | 3.0 | 4 | 0 | wallstreetbets 5 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tit0kpu8hgg/) |
| RDDT | 2026-12-02 00:46 | mention spike | 4 | 11.86 | 4 | 0 | wallstreetbets 4 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybd9bh/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
