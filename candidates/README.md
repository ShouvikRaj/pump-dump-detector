# Stage 1 candidates

Updated 2026-12-11T01:08:58Z by run `48686991828`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| AMC | 2026-12-11 00:50 | mention spike | 17 | 2.71 | 14 | 0 | wallstreetbets 14, smallstreetbets 3 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhdqz4/) |
| AVGO | 2026-12-11 00:50 | mention spike | 49 | 17.71 | 40 | 0 | wallstreetbets 45, smallstreetbets 4 | Nasdaq | #14 | [link](https://www.reddit.com/r/smallstreetbets/comments/1yhoh2a/) |
| BYND | 2026-12-11 00:50 | mention spike | 31 | 7.29 | 11 | 0 | wallstreetbets 31 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhg2xk/comment/19tx6l528n5i9/) |
| GME | 2026-12-10 00:39 | mention spike | 57 | 14.86 | 48 | 0 | wallstreetbets 56, smallstreetbets 1 | NYSE | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhxn54/) |
| IBKR | 2026-12-11 00:50 | mention spike | 24 | 5.43 | 20 | 0 | wallstreetbets 24 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhgml2/) |
| MOBX | 2026-12-11 00:50 | mention spike | 11 | 0.86 | 8 | 0 | pennystocks 10, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yhk1qs/) |
| SGOV | 2026-12-11 00:50 | mention spike | 15 | 3.57 | 13 | 0 | wallstreetbets 15 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhtgwi/comment/19txnnp8k32mb/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
