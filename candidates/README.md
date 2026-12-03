# Stage 1 candidates

Updated 2026-12-03T19:26:07Z by run `47184593231`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CRM | 2026-12-03 00:53 | mention spike | 52 | 1.86 | 37 | 0 | wallstreetbets 52 | NYSE | #12 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybaiv9/comment/19tjanm7dq3ya/) |
| ASML | 2026-12-03 00:53 | mention spike | 8 | 7.29 | 8 | 0 | wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yb7nw2/comment/19tjj7mvl1sro/) |
| JEM | 2026-12-02 00:40 | mention spike | 1 | 3.0 | 1 | 0 | smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ybq5zg/) |
| ALAB | 2026-12-03 00:46 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| CRDO | 2026-12-01 21:53 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| MRVL | 2026-12-01 21:53 | mention spike | 1 | 33.43 | 1 | 0 | smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ybanqb/comment/19tjhevu1qsx0/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
