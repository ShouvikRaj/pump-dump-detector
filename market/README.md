# Stage 2 market snapshots

Updated 2026-12-05T01:02:09Z. Each Stage 1 candidate's market data as of the moment it was flagged (price, volume vs
its 20-day average, float, short interest, SEC dilution filings), plus two matched controls nobody was talking
about. Full rows: `snapshots.csv`; definitions: docs/stage2.md on `main`. Statistical context, not advice.

570 candidates and 1129 controls so far. Archetypes: other 546, low_float_runner 18, unknown 5, otc_penny 1.

| Ticker | Flagged (UTC) | Archetype | Venue | Price | Since close | 5 days | Rel. volume | Float | Short % float | Dilution filings 90d | Problems |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ASTS | 2026-12-05 01:01 | other | listed | 27.22 | -10.4% | +16.8% | 0.6x | 273.6M | 26.1% | 2 |  |
| VOO | 2026-12-05 00:55 | other | listed | 666 | -0.5% | -0.1% | 0.6x |  |  |  |  |
| SOXS | 2026-12-05 00:55 | other | listed | 48.92 | +5.4% | -12.3% | 1.1x |  |  |  |  |
| SMCI | 2026-12-05 00:55 | other | listed | 23.89 | -2.6% | +3.2% | 0.6x | 560.0M | 14.9% | 0 |  |
| SCHD | 2026-12-05 00:55 | other | listed | 35.73 | +0.0% | +0.1% | 0.9x |  |  |  |  |
| RETO | 2026-12-05 00:55 | other | listed | 0.2354 | -42.3% | -92.6% | 15.1x | 0.2M | 45.4% | 3 |  |
| NVDA | 2026-12-05 00:55 | other | listed | 133.9 | -3.5% | -7.8% | 0.9x | 23.14B | 1.3% | 0 |  |
| META | 2026-12-05 00:55 | other | listed | 618 | -1.2% | -0.5% | 0.9x | 2.21B | 2.7% | 9 |  |
| IBIT | 2026-12-05 00:55 | other | listed | 25.13 | -8.8% | -18.6% | 2.2x |  |  | 0 |  |
| GLD | 2026-12-05 00:55 | other | listed | 347.1 | +0.0% | +3.7% | 1.2x |  |  | 0 |  |
| AVGO | 2026-12-05 00:55 | other | listed | 312.5 | -1.5% | +1.5% | 0.8x | 4.72B | 1.2% | 1 |  |
| AMD | 2026-12-05 00:55 | other | listed | 441.4 | -2.2% | +6.3% | 0.8x | 1.63B | 3.0% | 1 |  |
| VTI | 2026-12-04 23:12 | other | listed | 359 | -0.2% | +0.1% | 0.8x |  |  |  |  |
| ORCL | 2026-12-04 20:23 | other | listed | 97.39 | -9.6% | +3.7% | 0.8x | 1.89B | 2.8% | 5 |  |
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
