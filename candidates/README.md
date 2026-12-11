# Stage 1 candidates

Updated 2026-12-11T11:54:02Z by run `48777256152`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| AMC | 2026-12-11 00:50 | mention spike | 11 | 3.57 | 11 | 0 | wallstreetbets 8, smallstreetbets 3 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhuk5c/comment/19txo1qiaohwi/) |
| BYND | 2026-12-11 00:50 | mention spike | 32 | 7.14 | 12 | 0 | wallstreetbets 32 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19tyhuqj5hxc1/) |
| GME | 2026-12-10 00:39 | mention spike | 51 | 15.43 | 46 | 0 | wallstreetbets 50, smallstreetbets 1 | NYSE | #10 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhxn54/) |
| IBKR | 2026-12-11 00:50 | mention spike | 19 | 5.86 | 18 | 0 | wallstreetbets 19 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhgml2/comment/19txsbsrao1r5/) |
| MOBX | 2026-12-11 00:50 | mention spike | 10 | 1.14 | 7 | 0 | pennystocks 9, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yhz0g8/) |
| SGOV | 2026-12-11 00:50 | mention spike | 13 | 3.71 | 11 | 0 | wallstreetbets 13 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19txnnp8k32mb/) |
| AVGO | 2026-12-11 00:50 | mention spike | 46 | 18.14 | 39 | 0 | wallstreetbets 42, smallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yhoh2a/) |
| TQQQ | 2026-12-11 03:05 | mention spike | 11 | 4.43 | 9 | 0 | wallstreetbets 10, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19txw3tbke2gy/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
