# Stage 1 candidates

Updated 2026-12-11T16:58:50Z by run `48830963799`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| GME | 2026-12-10 00:39 | mention spike | 40 | 17.0 | 36 | 0 | wallstreetbets 40 | NYSE | #10 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhxn54/) |
| SGOV | 2026-12-11 00:50 | mention spike | 4 | 4.86 | 4 | 0 | wallstreetbets 4 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19txnnp8k32mb/) |
| AMC | 2026-12-11 00:50 | mention spike | 7 | 4.14 | 7 | 0 | wallstreetbets 6, smallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhuk5c/comment/19txo1qiaohwi/) |
| AVGO | 2026-12-11 00:50 | mention spike | 14 | 23.29 | 11 | 0 | wallstreetbets 11, smallstreetbets 3 | Nasdaq | #8 | [link](https://www.reddit.com/r/smallstreetbets/comments/1yhoh2a/) |
| BYND | 2026-12-11 00:50 | mention spike | 2 | 11.43 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19tyhuqj5hxc1/) |
| IBKR | 2026-12-11 00:50 | mention spike | 3 | 7.86 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhgml2/comment/19txsbsrao1r5/) |
| MOBX | 2026-12-11 00:50 | mention spike | 3 | 2.14 | 2 | 0 | pennystocks 3 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yhz0g8/) |
| TQQQ | 2026-12-11 03:05 | mention spike | 8 | 4.71 | 7 | 0 | wallstreetbets 7, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19txw3tbke2gy/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
