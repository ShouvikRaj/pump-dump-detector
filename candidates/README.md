# Stage 1 candidates

Updated 2026-12-11T13:53:58Z by run `48796444912`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| AMC | 2026-12-11 00:50 | mention spike | 10 | 3.71 | 10 | 0 | wallstreetbets 7, smallstreetbets 3 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhuk5c/comment/19txo1qiaohwi/) |
| AVGO | 2026-12-11 00:50 | mention spike | 49 | 18.29 | 39 | 0 | wallstreetbets 45, smallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yhoh2a/) |
| BYND | 2026-12-11 00:50 | mention spike | 27 | 7.86 | 10 | 0 | wallstreetbets 27 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19tyhuqj5hxc1/) |
| GME | 2026-12-10 00:39 | mention spike | 46 | 16.14 | 42 | 0 | wallstreetbets 45, smallstreetbets 1 | NYSE | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhxn54/) |
| SGOV | 2026-12-11 00:50 | mention spike | 13 | 3.71 | 11 | 0 | wallstreetbets 13 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19txnnp8k32mb/) |
| IBKR | 2026-12-11 00:50 | mention spike | 12 | 6.57 | 12 | 0 | wallstreetbets 12 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhgml2/comment/19txsbsrao1r5/) |
| MOBX | 2026-12-11 00:50 | mention spike | 8 | 1.43 | 6 | 0 | pennystocks 7, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yhz0g8/) |
| TQQQ | 2026-12-11 03:05 | mention spike | 11 | 4.43 | 9 | 0 | wallstreetbets 10, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19txw3tbke2gy/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
