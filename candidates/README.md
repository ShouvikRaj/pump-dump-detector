# Stage 1 candidates

Updated 2026-12-02T13:10:06Z by run `46888233537`. A candidate is a ticker whose Reddit mentions (or hype-language
posts) in the last 24 hours jumped above its prior 7-day mean + 2 sd, with at least
10 mentions from 5 different authors. It stays listed until it goes
24 hours without a new flag. These are statistical flags, not accusations or advice.

| Ticker | Flagged since (UTC) | Why | Mentions 24h | Baseline/day | Authors | Hype posts | Subreddits | Exchange | StockTwits | Example |
|---|---|---|---|---|---|---|---|---|---|---|
| AVGO | 2026-12-02 00:40 | mention spike | 14 | 5.0 | 10 | 0 | wallstreetbets 13, smallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/smallstreetbets/comments/1yak6yn/) |
| CBRS | 2026-12-01 17:14 | mention spike | 26 | 1.71 | 13 | 0 | wallstreetbets 26 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaae1x/) |
| CRDO | 2026-12-01 21:53 | mention spike | 28 | 0.86 | 21 | 0 | wallstreetbets 28 | Nasdaq | #3 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thsvv8zmy91/) |
| IREN | 2026-12-02 00:40 | mention spike | 26 | 9.14 | 6 | 0 | wallstreetbets 26 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19tieidfr7e1u/) |
| JEM | 2026-12-02 00:40 | mention spike | 12 | 0.29 | 7 | 0 | pennystocks 8, wallstreetbets 4 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yae7w2/) |
| MRVL | 2026-12-01 21:53 | mention spike | 121 | 5.86 | 81 | 0 | wallstreetbets 121 | Nasdaq | #2 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaadn2/) |
| SLS | 2026-12-02 00:40 | mention spike | 15 | 4.0 | 11 | 1 | wallstreetbets 15 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thj3v4i99eo/) |
| MSFT | 2026-12-02 00:40 | mention spike | 21 | 10.57 | 19 | 0 | wallstreetbets 21 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thlsluty9k2/) |
| RBRK | 2026-12-02 00:40 | mention spike | 10 | 2.0 | 7 | 1 | wallstreetbets 10 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thif0rmshk5/) |
| INTC | 2026-12-02 00:40 | mention spike | 13 | 8.0 | 11 | 0 | wallstreetbets 13 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thu19e1hwwz/) |
| AMZN | 2026-12-02 01:39 | mention spike | 17 | 13.86 | 14 | 0 | wallstreetbets 17 | Nasdaq | #9 | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaa6r6/) |
| PLTR | 2026-12-02 00:40 | mention spike | 6 | 4.43 | 6 | 0 | wallstreetbets 6 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thjozjqpx41/) |
| USO | 2026-12-02 00:40 | mention spike | 8 | 1.71 | 7 | 0 | wallstreetbets 8 | NYSE Arca |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th3nkl3fo10/) |
| RDDT | 2026-12-02 00:46 | mention spike | 5 | 11.0 | 4 | 0 | wallstreetbets 5 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thfybdlohy9/) |
| HOOD | 2026-12-01 00:44 | mention spike | 7 | 8.14 | 6 | 0 | wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaba7y/) |
| BE | 2026-12-01 13:41 | mention spike | 7 | 2.29 | 2 | 0 | wallstreetbets 7 | NYSE |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19th1q4sw2d0l/) |
| GOOG | 2026-12-01 00:44 | mention spike | 22 | 32.57 | 18 | 0 | wallstreetbets 22 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19thuvsapvnj6/) |
| GOOGL | 2026-12-01 00:44 | mention spike | 39 | 27.86 | 19 | 0 | wallstreetbets 39 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1yaf0te/comment/19tiec3wyz8ww/) |
| PANW | 2026-12-01 00:44 | mention spike | 1 | 3.86 | 1 | 0 | wallstreetbets 1 | Nasdaq |  | [link](https://www.reddit.com/r/wallstreetbets/comments/1ya0hls/comment/19tgww727d5y8/) |
| LAES | 2026-11-30 18:54 | mention spike | 14 | 4.86 | 8 | 0 | pennystocks 7, wallstreetbets 7 | Nasdaq |  | [link](https://www.reddit.com/r/pennystocks/comments/1y9ugva/comment/19thvlwq16fkz/) |

Full history: `episodes.csv` (one row per first flag, with the numbers known at that moment).
