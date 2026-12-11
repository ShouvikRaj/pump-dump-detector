# Stage 1 candidates

Updated 2026-12-11T08:36:25Z by run `48746080561`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| AMC | 2026-12-11 00:50 | mention spike | 15 | 3.0 | 13 | 0 | wallstreetbets 12, smallstreetbets 3 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhuk5c/comment/19txo1qiaohwi/) |
| AVGO | 2026-12-11 00:50 | mention spike | 49 | 17.57 | 40 | 0 | wallstreetbets 45, smallstreetbets 4 | Nasdaq | #29 | [link](https://www.reddit.com/r/smallstreetbets/comments/1yhoh2a/) |
| BYND | 2026-12-11 00:50 | mention spike | 31 | 7.29 | 11 | 0 | wallstreetbets 31 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhg2xk/comment/19tx6l528n5i9/) |
| GME | 2026-12-10 00:39 | mention spike | 56 | 14.71 | 47 | 0 | wallstreetbets 55, smallstreetbets 1 | NYSE | #3 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhxn54/) |
| IBKR | 2026-12-11 00:50 | mention spike | 26 | 5.0 | 22 | 0 | wallstreetbets 26 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhgml2/) |
| MOBX | 2026-12-11 00:50 | mention spike | 11 | 1.0 | 8 | 0 | pennystocks 10, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yhz0g8/) |
| SGOV | 2026-12-11 00:50 | mention spike | 13 | 3.71 | 11 | 0 | wallstreetbets 13 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19txnnp8k32mb/) |
| TQQQ | 2026-12-11 03:05 | mention spike | 11 | 4.43 | 9 | 0 | wallstreetbets 10, smallstreetbets 1 | Nasdaq | #12 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19txw3tbke2gy/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
