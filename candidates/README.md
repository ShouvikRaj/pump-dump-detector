# Stage 1 candidates

Updated 2026-12-02T17:39:05Z by run `46933803679`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CRDO | 2026-12-01 21:53 | mention spike | 31 | 0.86 | 23 | 0 | wallstreetbets 31 | Nasdaq | #10 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19timw6erdu1v/) |
| JEM | 2026-12-02 00:40 | mention spike | 11 | 1.14 | 9 | 0 | wallstreetbets 8, pennystocks 3 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yaz9ny/) |
| MRVL | 2026-12-01 21:53 | mention spike | 115 | 7.14 | 76 | 0 | wallstreetbets 115 | Nasdaq | #15 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| SLS | 2026-12-02 00:40 | mention spike | 1 | 6.0 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thj3v4i99eo/) |
| IREN | 2026-12-02 00:40 | mention spike | 8 | 12.43 | 6 | 0 | wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| CBRS | 2026-12-01 17:14 | mention spike | 5 | 5.0 | 5 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaae1x/) |
| AVGO | 2026-12-02 00:40 | mention spike | 10 | 5.57 | 8 | 0 | wallstreetbets 9, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yak6yn/) |
| MSFT | 2026-12-02 00:40 | mention spike | 5 | 12.86 | 5 | 0 | wallstreetbets 5 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tiwac7gr7tx/) |
| RBRK | 2026-12-02 00:40 | mention spike | 2 | 3.14 | 2 | 1 | wallstreetbets 2 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thif0rmshk5/) |
| INTC | 2026-12-02 00:40 | mention spike | 2 | 9.57 | 2 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thu19e1hwwz/) |
| AMZN | 2026-12-02 01:39 | mention spike | 12 | 15.57 | 11 | 0 | wallstreetbets 12 | Nasdaq | #24 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaa6r6/) |
| PLTR | 2026-12-02 00:40 | mention spike | 1 | 5.0 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thjozjqpx41/) |
| USO | 2026-12-02 00:40 | mention spike | 0 |  | 0 | 0 |  | NYSE Arca |  |  |
| RDDT | 2026-12-02 00:46 | mention spike | 1 | 11.57 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thfybdlohy9/) |
| HOOD | 2026-12-01 00:44 | mention spike | 2 | 8.71 | 1 | 0 | wallstreetbets 2 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaba7y/) |
| BE | 2026-12-01 13:41 | mention spike | 1 | 3.29 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tilkm8xfc69/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
