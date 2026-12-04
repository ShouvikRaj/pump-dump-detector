# Stage 2 market snapshots

Updated 2026-12-04T00:41:45Z. Each Stage 1 candidate's market data as of the moment it was flagged (price, volume vs
its 20-day average, float, short interest, SEC dilution filings), plus two matched controls nobody was talking
about. Full rows: `snapshots.csv`; definitions: docs/stage2.md on `main`. Statistical context, not advice.

556 candidates and 1101 controls so far. Archetypes: other 532, low_float_runner 18, unknown 5, otc_penny 1.

| Ticker | Flagged (UTC) | Archetype | Venue | Price | Since close | 5 days | Rel. volume | Float | Short % float | Dilution filings 90d | Problems |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MSTR | 2026-12-04 00:41 | other | listed | 72.1 | +1.6% | -11.3% | 4.1x | 401.8M | 6.8% | 5 |  |
| LAES | 2026-12-04 00:41 | other | listed | 3.5 | -0.9% | +229.9% | 9.9x | 215.0M | 4.5% | 0 |  |
| IONQ | 2026-12-04 00:41 | other | listed | 34.36 | -0.8% | +47.2% | 3.3x | 429.5M | 12.3% | 3 |  |
| ECC | 2026-12-04 00:41 | other | listed | 2.74 | +0.0% | +8.7% | 0.4x |  |  | 0 |  |
| CRM | 2026-12-03 00:53 | other | listed | 172.2 | -10.5% | -0.5% | 2.0x | 797.6M | 2.8% | 0 |  |
| ASML | 2026-12-03 00:53 | other | listed | 1,304 | -0.6% | -1.8% | 0.7x | 21.28B | 0.0% | 0 |  |
| ALAB | 2026-12-03 00:46 | other | listed | 205.7 | -0.9% | +8.5% | 1.7x | 157.3M | 5.7% | 0 |  |
| AMZN | 2026-12-02 01:39 | other | listed | 263.1 | +1.7% | +4.8% | 0.9x |  |  | 2 | yahoo summary: crumb HTTP 429: Too Many Requests |
| RDDT | 2026-12-02 00:46 | other | listed | 97.43 | -1.4% | +11.3% | 0.5x | 141.4M | 15.2% | 0 |  |
| USO | 2026-12-02 00:40 | other | listed | 143.4 | -0.1% | +7.6% | 0.7x |  |  | 0 |  |
| SLS | 2026-12-02 00:40 | other | listed | 16.73 | +0.5% | +25.4% | 0.8x | 203.1M | 28.1% | 2 |  |
| RBRK | 2026-12-02 00:40 | other | listed | 99.03 | -1.8% | -11.3% | 4.8x | 163.7M | 7.7% | 0 |  |
| PLTR | 2026-12-02 00:40 | other | listed | 181.5 | +0.5% | +13.3% | 1.1x | 2.11B | 2.5% | 0 |  |
| MSFT | 2026-12-02 00:40 | other | listed | 476.4 | +0.2% | -3.5% | 1.2x | 7.42B | 0.9% | 2 |  |
| JEM | 2026-12-02 00:40 | other | listed | 14.37 | +2.4% | +482.2% | 848.9x | 0.1M | 0.9% | 5 |  |
| IREN | 2026-12-02 00:40 | other | listed | 15.67 | -0.7% | +7.8% | 1.1x | 408.1M | 28.2% | 0 |  |
| INTC | 2026-12-02 00:40 | other | listed | 61.51 | -1.6% | +4.8% | 0.7x | 4.87B | 3.5% | 0 |  |
| AVGO | 2026-12-02 00:40 | other | listed | 339.4 | -0.7% | +9.0% | 0.8x | 4.72B | 1.2% | 1 |  |
| MRVL | 2026-12-01 21:53 | other | listed | 149 | -3.0% | +6.2% | 1.4x | 873.9M | 3.7% | 0 |  |
| CRDO | 2026-12-01 21:53 | other | listed | 108.1 | -7.6% | -4.4% | 1.8x | 170.9M | 5.2% | 0 |  |
| CBRS | 2026-12-01 17:14 | other | listed | 123.4 | +24.0% | +20.4% | 0.8x | 152.3M | 16.1% | 0 |  |
| BE | 2026-12-01 13:41 | other | listed | 205.5 | +6.8% | +35.1% | 1.4x | 290.3M | 7.2% | 0 |  |
| SPCX | 2026-12-01 00:44 | other | listed | 136.8 | -0.8% | +7.9% | 0.9x | 4.34B | 3.2% | 0 |  |
| PANW | 2026-12-01 00:44 | other | listed | 395.8 | -2.0% | +17.7% | 1.5x | 815.5M | 2.5% | 0 |  |
| MSTR | 2026-12-01 00:44 | other | listed | 82.51 | +3.7% | +2.2% | 2.4x | 401.8M | 6.8% | 5 |  |
| HOOD | 2026-12-01 00:44 | other | listed | 72.06 | +4.0% | +11.5% | 0.9x | 786.2M | 4.7% | 0 |  |
| GOOGL | 2026-12-01 00:44 | other | listed | 294.5 | -0.2% | +11.3% | 1.7x | 10.95B | 0.7% | 4 |  |
| GOOG | 2026-12-01 00:44 | other | listed | 291.1 | -0.2% | +10.5% | 1.7x | 10.95B | 0.5% | 4 |  |
| LAES | 2026-11-30 18:54 | other | listed | 1.731 | +26.4% | +22.3% | 3.1x | 215.0M | 4.5% | 0 |  |
| TSLA | 2026-11-30 15:22 | other | listed | 407.3 | +1.8% | +6.8% | 0.7x | 2.82B | 2.3% | 0 |  |
