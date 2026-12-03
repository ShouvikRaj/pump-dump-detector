# Stage 1 candidates

Updated 2026-12-03T15:13:08Z by run `47135444603`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CRM | 2026-12-03 00:53 | mention spike | 53 | 1.71 | 38 | 0 | wallstreetbets 53 | NYSE | #12 | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybaiv9/comment/19tjanm7dq3ya/) |
| ASML | 2026-12-03 00:53 | mention spike | 12 | 6.86 | 9 | 0 | wallstreetbets 12 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yb7nw2/comment/19tjj7mvl1sro/) |
| JEM | 2026-12-02 00:40 | mention spike | 1 | 3.0 | 1 | 0 | smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ybq5zg/) |
| ALAB | 2026-12-03 00:46 | mention spike | 1 | 2.0 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tistu81lheq/) |
| CRDO | 2026-12-01 21:53 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| MRVL | 2026-12-01 21:53 | mention spike | 2 | 33.57 | 2 | 0 | smallstreetbets 1, wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1ybanqb/comment/19tjhevu1qsx0/) |
| SLS | 2026-12-02 00:40 | mention spike | 1 | 5.29 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybaiv9/comment/19tj7q8zbwcqs/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
