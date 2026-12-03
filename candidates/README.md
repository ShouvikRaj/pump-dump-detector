# Stage 1 candidates

Updated 2026-12-03T00:46:10Z by run `47004286825`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| JEM | 2026-12-02 00:40 | mention spike | 10 | 1.57 | 8 | 0 | wallstreetbets 7, pennystocks 3 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yaz9ny/) |
| ALAB | 2026-12-03 00:46 | mention spike | 10 | 0.86 | 5 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tistu81lheq/) |
| CRDO | 2026-12-01 21:53 | mention spike | 13 | 4.71 | 6 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tiq93vqlt2d/) |
| MRVL | 2026-12-01 21:53 | mention spike | 43 | 23.29 | 36 | 0 | wallstreetbets 42, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| SLS | 2026-12-02 00:40 | mention spike | 2 | 5.43 | 2 | 0 | pennystocks 1, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1y9ugva/comment/19thrdim4fmuc/) |
| IREN | 2026-12-02 00:40 | mention spike | 14 | 12.29 | 8 | 0 | wallstreetbets 13, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| CBRS | 2026-12-01 17:14 | mention spike | 4 | 5.43 | 4 | 1 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yb5mn0/) |
| AVGO | 2026-12-02 00:40 | mention spike | 1 | 5.86 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thxzhmte2n7/) |
| MSFT | 2026-12-02 00:40 | mention spike | 15 | 12.0 | 14 | 0 | wallstreetbets 15 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tiwac7gr7tx/) |
| RBRK | 2026-12-02 00:40 | mention spike | 1 | 3.43 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tira5phymp1/) |
| INTC | 2026-12-02 00:40 | mention spike | 6 | 9.0 | 5 | 0 | wallstreetbets 6 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tisya2hfk2q/) |
| AMZN | 2026-12-02 01:39 | mention spike | 27 | 15.29 | 20 | 0 | wallstreetbets 27 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybaiv9/comment/19tjavrd5pxmr/) |
| PLTR | 2026-12-02 00:40 | mention spike | 5 | 5.14 | 5 | 0 | wallstreetbets 4, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ybanqb/comment/19tjb1wd3tcyr/) |
| USO | 2026-12-02 00:40 | mention spike | 5 | 2.71 | 4 | 0 | wallstreetbets 5 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tit0kpu8hgg/) |
| RDDT | 2026-12-02 00:46 | mention spike | 5 | 11.0 | 3 | 0 | wallstreetbets 5 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybd9bh/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
