# Stage 1 candidates

Updated 2026-12-07T14:35:10Z by run `47843542246`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| ECC | 2026-12-06 00:54 | mention spike | 2 | 10.0 | 2 | 0 | wallstreetbets 2 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ycza0g/comment/19tq871n47af8/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
