# Stage 1 candidates

Updated 2026-12-02T23:03:06Z by run `46990589383`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CRDO | 2026-12-01 21:53 | mention spike | 5 | 4.57 | 4 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19timw6erdu1v/) |
| MRVL | 2026-12-01 21:53 | mention spike | 7 | 22.57 | 6 | 0 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| JEM | 2026-12-02 00:40 | mention spike | 8 | 1.57 | 6 | 0 | wallstreetbets 7, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yaz9ny/) |
| SLS | 2026-12-02 00:40 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| IREN | 2026-12-02 00:40 | mention spike | 7 | 12.14 | 5 | 0 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| CBRS | 2026-12-01 17:14 | mention spike | 3 | 5.43 | 3 | 1 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yb5mn0/) |
| AVGO | 2026-12-02 00:40 | mention spike | 3 | 5.71 | 2 | 0 | wallstreetbets 2, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yak6yn/) |
| MSFT | 2026-12-02 00:40 | mention spike | 3 | 12.14 | 3 | 0 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tiwac7gr7tx/) |
| RBRK | 2026-12-02 00:40 | mention spike | 0 |  | 0 | 0 |  | NYSE |  |  |
| INTC | 2026-12-02 00:40 | mention spike | 1 | 9.29 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thu19e1hwwz/) |
| AMZN | 2026-12-02 01:39 | mention spike | 10 | 15.43 | 9 | 0 | wallstreetbets 10 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybaiv9/comment/19tjavrd5pxmr/) |
| PLTR | 2026-12-02 00:40 | mention spike | 0 |  | 0 | 0 |  | Nasdaq |  |  |
| USO | 2026-12-02 00:40 | mention spike | 0 |  | 0 | 0 |  | NYSE Arca |  |  |
| RDDT | 2026-12-02 00:46 | mention spike | 1 | 11.0 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ybd9bh/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
