# Stage 1 candidates

Updated 2026-12-03T21:13:06Z by run `47203819213`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CRM | 2026-12-03 00:53 | mention spike | 24 | 5.86 | 19 | 0 | wallstreetbets 24 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybaiv9/comment/19tjanm7dq3ya/) |
| ASML | 2026-12-03 00:53 | mention spike | 4 | 7.86 | 4 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yb7nw2/comment/19tjj7mvl1sro/) |
| JEM | 2026-12-02 00:40 | mention spike | 2 | 3.0 | 2 | 0 | smallstreetbets 1, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yc5fsj/) |
| ALAB | 2026-12-03 00:46 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| CRDO | 2026-12-01 21:53 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
