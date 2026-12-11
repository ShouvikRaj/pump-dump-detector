# Stage 1 candidates

Updated 2026-12-11T17:27:15Z by run `48836064742`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| DELL | 2026-12-11 17:14 | mention spike | 11 | 1.43 | 10 | 0 | wallstreetbets 11 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yi8tuz/comment/19tyx6px4vew1/) |
| GME | 2026-12-10 00:39 | mention spike | 40 | 17.0 | 36 | 0 | wallstreetbets 40 | NYSE | #14 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhxn54/) |
| SGOV | 2026-12-11 00:50 | mention spike | 6 | 4.86 | 5 | 0 | wallstreetbets 6 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yi8tuz/comment/19tyyh7g1dd7l/) |
| AMC | 2026-12-11 00:50 | mention spike | 5 | 4.43 | 5 | 0 | wallstreetbets 4, smallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhuk5c/comment/19txo1qiaohwi/) |
| AVGO | 2026-12-11 00:50 | mention spike | 22 | 23.29 | 19 | 0 | wallstreetbets 19, smallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yhoh2a/) |
| BYND | 2026-12-11 00:50 | mention spike | 3 | 11.57 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yi8tuz/comment/19tyu0u4dojdv/) |
| IBKR | 2026-12-11 00:50 | mention spike | 5 | 7.86 | 5 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yicxnl/comment/19tyugy1x10f8/) |
| MOBX | 2026-12-11 00:50 | mention spike | 2 | 2.29 | 2 | 0 | pennystocks 2 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yhz0g8/) |
| TQQQ | 2026-12-11 03:05 | mention spike | 7 | 4.86 | 7 | 0 | wallstreetbets 6, smallstreetbets 1 | Nasdaq | #30 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19txw3tbke2gy/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
