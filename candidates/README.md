# Stage 1 candidates

Updated 2026-12-02T14:59:06Z by run `46908106140`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CRDO | 2026-12-01 21:53 | mention spike | 31 | 0.86 | 23 | 0 | wallstreetbets 31 | Nasdaq | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19timw6erdu1v/) |
| JEM | 2026-12-02 00:40 | mention spike | 17 | 0.29 | 12 | 0 | pennystocks 9, wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yaz9ny/) |
| MRVL | 2026-12-01 21:53 | mention spike | 121 | 6.29 | 80 | 0 | wallstreetbets 121 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| SLS | 2026-12-02 00:40 | mention spike | 12 | 4.43 | 9 | 1 | wallstreetbets 12 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thj3v4i99eo/) |
| IREN | 2026-12-02 00:40 | mention spike | 21 | 10.14 | 8 | 0 | wallstreetbets 21 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| CBRS | 2026-12-01 17:14 | mention spike | 15 | 3.43 | 9 | 0 | wallstreetbets 15 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaae1x/) |
| AVGO | 2026-12-02 00:40 | mention spike | 12 | 5.29 | 9 | 0 | wallstreetbets 11, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yak6yn/) |
| MSFT | 2026-12-02 00:40 | mention spike | 16 | 11.29 | 15 | 0 | wallstreetbets 16 | Nasdaq | #15 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thlsluty9k2/) |
| RBRK | 2026-12-02 00:40 | mention spike | 2 | 3.14 | 2 | 1 | wallstreetbets 2 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thif0rmshk5/) |
| INTC | 2026-12-02 00:40 | mention spike | 11 | 8.29 | 9 | 0 | wallstreetbets 11 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thu19e1hwwz/) |
| AMZN | 2026-12-02 01:39 | mention spike | 8 | 15.57 | 7 | 0 | wallstreetbets 8 | Nasdaq | #7 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaa6r6/) |
| PLTR | 2026-12-02 00:40 | mention spike | 4 | 4.71 | 4 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thjozjqpx41/) |
| USO | 2026-12-02 00:40 | mention spike | 5 | 2.14 | 4 | 0 | wallstreetbets 5 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th3nkl3fo10/) |
| RDDT | 2026-12-02 00:46 | mention spike | 1 | 11.57 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thfybdlohy9/) |
| HOOD | 2026-12-01 00:44 | mention spike | 4 | 8.57 | 3 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaba7y/) |
| BE | 2026-12-01 13:41 | mention spike | 3 | 3.0 | 2 | 0 | wallstreetbets 3 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tilkm8xfc69/) |
| GOOG | 2026-12-01 00:44 | mention spike | 15 | 33.57 | 14 | 0 | wallstreetbets 15 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thuvsapvnj6/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 29 | 29.43 | 15 | 0 | wallstreetbets 29 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tim3hxl1f8l/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
