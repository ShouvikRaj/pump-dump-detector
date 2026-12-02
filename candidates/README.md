# Stage 1 candidates

Updated 2026-12-02T15:13:07Z by run `46910801173`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| CRDO | 2026-12-01 21:53 | mention spike | 31 | 0.86 | 23 | 0 | wallstreetbets 31 | Nasdaq | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19timw6erdu1v/) |
| JEM | 2026-12-02 00:40 | mention spike | 16 | 0.43 | 12 | 0 | pennystocks 8, wallstreetbets 8 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1yaz9ny/) |
| MRVL | 2026-12-01 21:53 | mention spike | 120 | 6.43 | 80 | 0 | wallstreetbets 120 | Nasdaq | #1 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| SLS | 2026-12-02 00:40 | mention spike | 11 | 4.57 | 9 | 1 | wallstreetbets 11 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thj3v4i99eo/) |
| IREN | 2026-12-02 00:40 | mention spike | 18 | 10.57 | 8 | 0 | wallstreetbets 18 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yazgrh/) |
| CBRS | 2026-12-01 17:14 | mention spike | 14 | 3.57 | 9 | 0 | wallstreetbets 14 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaae1x/) |
| AVGO | 2026-12-02 00:40 | mention spike | 12 | 5.29 | 9 | 0 | wallstreetbets 11, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yak6yn/) |
| MSFT | 2026-12-02 00:40 | mention spike | 15 | 11.29 | 14 | 0 | wallstreetbets 15 | Nasdaq | #18 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thlsluty9k2/) |
| RBRK | 2026-12-02 00:40 | mention spike | 2 | 3.14 | 2 | 1 | wallstreetbets 2 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thif0rmshk5/) |
| INTC | 2026-12-02 00:40 | mention spike | 11 | 8.29 | 9 | 0 | wallstreetbets 11 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thu19e1hwwz/) |
| AMZN | 2026-12-02 01:39 | mention spike | 8 | 15.57 | 7 | 0 | wallstreetbets 8 | Nasdaq | #12 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaa6r6/) |
| PLTR | 2026-12-02 00:40 | mention spike | 4 | 4.71 | 4 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thjozjqpx41/) |
| USO | 2026-12-02 00:40 | mention spike | 4 | 2.29 | 3 | 0 | wallstreetbets 4 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th3nkl3fo10/) |
| RDDT | 2026-12-02 00:46 | mention spike | 1 | 11.57 | 1 | 0 | wallstreetbets 1 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thfybdlohy9/) |
| HOOD | 2026-12-01 00:44 | mention spike | 4 | 8.57 | 3 | 0 | wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaba7y/) |
| BE | 2026-12-01 13:41 | mention spike | 3 | 3.0 | 2 | 0 | wallstreetbets 3 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yavrja/comment/19tilkm8xfc69/) |
| GOOG | 2026-12-01 00:44 | mention spike | 13 | 33.86 | 12 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thuvsapvnj6/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
