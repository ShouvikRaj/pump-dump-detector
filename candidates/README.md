# Stage 1 candidates

Updated 2026-12-11T15:52:52Z by run `48818430080`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| GME | 2026-12-10 00:39 | mention spike | 42 | 16.71 | 38 | 0 | wallstreetbets 42 | NYSE | #5 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhxn54/) |
| SGOV | 2026-12-11 00:50 | mention spike | 9 | 4.29 | 9 | 0 | wallstreetbets 9 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19txnnp8k32mb/) |
| AMC | 2026-12-11 00:50 | mention spike | 9 | 3.86 | 9 | 0 | wallstreetbets 6, smallstreetbets 3 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhuk5c/comment/19txo1qiaohwi/) |
| AVGO | 2026-12-11 00:50 | mention spike | 21 | 22.29 | 18 | 0 | wallstreetbets 17, smallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yhoh2a/) |
| BYND | 2026-12-11 00:50 | mention spike | 4 | 11.14 | 4 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19tyhuqj5hxc1/) |
| IBKR | 2026-12-11 00:50 | mention spike | 7 | 7.29 | 7 | 0 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhgml2/comment/19txsbsrao1r5/) |
| MOBX | 2026-12-11 00:50 | mention spike | 4 | 2.0 | 3 | 0 | pennystocks 4 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yhz0g8/) |
| TQQQ | 2026-12-11 03:05 | mention spike | 9 | 4.71 | 8 | 0 | wallstreetbets 8, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19txw3tbke2gy/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
