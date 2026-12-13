# Stage 1 candidates

Updated 2026-12-13T01:56:41Z by run `49053571724`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| NFLX | 2026-12-12 01:34 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| GOOG | 2026-12-12 01:04 | mention spike | 1 | 39.14 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yivn35/comment/19u0gz20tfb2a/) |
| IREN | 2026-12-12 01:12 | mention spike | 3 | 4.57 | 2 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yjcqtj/) |
| NBIS | 2026-12-12 01:34 | mention spike | 3 | 13.14 | 3 | 0 | wallstreetbets 2, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yj9n2z/comment/19u0uzqxt6eit/) |
| CRWV | 2026-12-12 01:12 | mention spike | 13 | 8.0 | 11 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yjcqtj/) |
| DELL | 2026-12-11 17:14 | mention spike | 0 |  | 0 | 0 |  | NYSE |  |  |
| GOOGL | 2026-12-12 01:34 | mention spike | 2 | 27.71 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yhxrpw/comment/19u0t86qveqwy/) |
| PFG | 2026-12-12 01:34 | mention spike | 0 |  | 0 | 0 |  | Nasdaq | #26 |  |
| AMZN | 2026-12-12 01:34 | mention spike | 1 | 10.14 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yivn35/comment/19u0nrcmxklhd/) |
| TLT | 2026-12-12 01:04 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
