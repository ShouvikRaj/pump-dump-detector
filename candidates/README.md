# Stage 1 candidates

Updated 2026-12-02T19:03:06Z by run `46946297327`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CRDO | 2026-12-01 21:53 | mention spike | 31 | 0.86 | 23 | 0 | wallstreetbets 31 | Nasdaq | #11 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19timw6erdu1v/) |
| MRVL | 2026-12-01 21:53 | mention spike | 114 | 7.29 | 75 | 0 | wallstreetbets 114 | Nasdaq | #8 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| JEM | 2026-12-02 00:40 | mention spike | 9 | 1.43 | 7 | 0 | wallstreetbets 8, pennystocks 1 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yaz9ny/) |
| SLS | 2026-12-02 00:40 | mention spike | 1 | 5.86 | 1 | 0 | wallstreetbets 1 | Nasdaq | #29 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thj3v4i99eo/) |
| IREN | 2026-12-02 00:40 | mention spike | 8 | 12.43 | 6 | 0 | wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| CBRS | 2026-12-01 17:14 | mention spike | 3 | 5.43 | 3 | 1 | wallstreetbets 3 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yb5mn0/) |
| AVGO | 2026-12-02 00:40 | mention spike | 10 | 5.43 | 8 | 0 | wallstreetbets 9, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yak6yn/) |
| MSFT | 2026-12-02 00:40 | mention spike | 5 | 12.57 | 5 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tiwac7gr7tx/) |
| RBRK | 2026-12-02 00:40 | mention spike | 2 | 3.14 | 2 | 1 | wallstreetbets 2 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thif0rmshk5/) |
| INTC | 2026-12-02 00:40 | mention spike | 2 | 9.14 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thu19e1hwwz/) |
| AMZN | 2026-12-02 01:39 | mention spike | 11 | 15.57 | 10 | 0 | wallstreetbets 11 | Nasdaq | #30 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tiw0zdlwxur/) |
| PLTR | 2026-12-02 00:40 | mention spike | 1 | 4.86 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thjozjqpx41/) |
| USO | 2026-12-02 00:40 | mention spike | 0 |  | 0 | 0 |  | NYSE Arca |  |  |
| RDDT | 2026-12-02 00:46 | mention spike | 1 | 11.14 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thfybdlohy9/) |
| HOOD | 2026-12-01 00:44 | mention spike | 1 | 8.71 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaba7y/comment/19the2im0ggki/) |
| BE | 2026-12-01 13:41 | mention spike | 1 | 3.29 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tilkm8xfc69/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
