# Stage 1 candidates

Updated 2026-12-08T14:24:03Z by run `48080845676`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| STRC | 2026-12-08 00:47 | mention spike | 13 | 3.29 | 9 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yf4dt9/comment/19trzwpxlehs0/) |
| LULU | 2026-12-08 00:47 | mention spike | 6 | 4.43 | 5 | 0 | wallstreetbets 6 | Nasdaq | #11 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfuoi3/comment/19ttbckjnsr50/) |
| NYT | 2026-12-08 00:47 | mention spike | 7 | 5.14 | 7 | 0 | wallstreetbets 7 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfei1m/comment/19ts6n8he1psz/) |
| IBKR | 2026-12-08 00:47 | mention spike | 3 | 5.86 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yfei1m/comment/19ts6yozbnmxu/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
