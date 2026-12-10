# Stage 2 market snapshots

Updated 2026-12-10T00:40:00Z. Each Stage 1 candidate's market data as of the moment it was flagged (price, volume vs
its 20-day average, float, short interest, SEC dilution filings), plus two matched controls nobody was talking
about. Full rows: `snapshots.csv`; definitions: docs/stage2.md on `main`. Statistical context, not advice.

577 candidates and 1143 controls so far. Archetypes: other 553, low_float_runner 18, unknown 5, otc_penny 1.

| Ticker | Flagged (UTC) | Archetype | Venue | Price | Since close | 5 days | Rel. volume | Float | Short % float | Dilution filings 90d | Problems |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GME | 2026-12-10 00:39 | other | listed | 25.27 | -0.2% | -1.4% | 1.6x | 460.8M | 9.4% | 0 |  |
| STRC | 2026-12-08 00:47 | other | listed | 90.81 | +0.3% | -7.6% | 1.4x | 401.8M | 1.2% | 5 |  |
| NYT | 2026-12-08 00:47 | other | listed | 72.74 | +0.0% | +1.5% | 0.8x | 132.0M | 14.0% | 0 |  |
| LULU | 2026-12-08 00:47 | other | listed | 96.98 | +0.1% | -4.1% | 1.5x | 101.7M | 12.9% | 0 |  |
| IBKR | 2026-12-08 00:47 | other | listed | 75.8 | +0.1% | -4.2% | 0.8x | 439.3M | 3.6% | 0 |  |
| ECC | 2026-12-06 00:54 | other | listed | 2.72 | +0.0% | +7.1% | 0.4x |  |  | 0 |  |
| DJT | 2026-12-06 00:45 | other | listed | 3.849 | -2.3% | -0.5% | 0.9x | 161.3M | 17.0% | 2 |  |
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
