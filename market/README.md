# Stage 2 market snapshots

Updated 2026-12-12T01:35:43Z. Each Stage 1 candidate's market data as of the moment it was flagged (price, volume vs
its 20-day average, float, short interest, SEC dilution filings), plus two matched controls nobody was talking
about. Full rows: `snapshots.csv`; definitions: docs/stage2.md on `main`. Statistical context, not advice.

594 candidates and 1177 controls so far. Archetypes: other 568, low_float_runner 20, unknown 5, otc_penny 1.

| Ticker | Flagged (UTC) | Archetype | Venue | Price | Since close | 5 days | Rel. volume | Float | Short % float | Dilution filings 90d | Problems |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PFG | 2026-12-12 01:34 | other | listed | 94.42 | -3.8% | -10.4% | 1.9x | 211.1M | 4.5% | 0 |  |
| NFLX | 2026-12-12 01:34 | other | listed | 62.17 | +3.6% | +0.4% | 1.0x | 4.08B | 2.3% | 0 |  |
| NBIS | 2026-12-12 01:34 | other | listed | 85.14 | -5.6% | -21.4% | 0.7x | 249.9M | 22.3% | 0 |  |
| GOOGL | 2026-12-12 01:34 | other | listed | 270.2 | -0.6% | -6.8% | 1.0x | 10.95B | 0.8% | 4 |  |
| AMZN | 2026-12-12 01:34 | other | listed | 253.2 | +1.3% | -3.4% | 0.8x | 9.84B | 1.0% | 0 |  |
| IREN | 2026-12-12 01:12 | other | listed | 12.26 | -10.8% | -15.7% | 0.7x | 408.1M | 31.6% | 0 |  |
| CRWV | 2026-12-12 01:12 | other | listed | 41.28 | -6.0% | -19.6% | 0.6x | 339.6M | 28.7% | 4 |  |
| TLT | 2026-12-12 01:04 | other | listed | 81.82 | +0.3% | +2.1% | 1.3x |  |  |  |  |
| GOOG | 2026-12-12 01:04 | other | listed | 266.2 | -0.8% | -6.7% | 1.0x | 10.95B | 0.6% | 4 |  |
| DELL | 2026-12-11 17:14 | other | listed | 308.8 | -6.4% | -12.3% | 0.6x | 286.5M | 4.3% | 0 |  |
| TQQQ | 2026-12-11 03:05 | other | listed | 43.79 | -1.3% | -17.3% | 1.4x |  |  |  |  |
| SGOV | 2026-12-11 00:50 | other | listed | 100.5 | +0.0% | +0.1% | 1.0x |  |  |  |  |
| MOBX | 2026-12-11 00:50 | low float runner | listed | 2.14 | +1.9% | +72.1% | 5.4x | 1.6M | 20.3% | 17 |  |
| IBKR | 2026-12-11 00:50 | other | listed | 76.82 | -0.7% | +0.2% | 1.2x | 439.3M | 3.8% | 0 |  |
| BYND | 2026-12-11 00:50 | low float runner | listed | 7.992 | -2.2% | +25.8% | 2.3x | 18.1M | 37.2% | 0 |  |
| AVGO | 2026-12-11 00:50 | other | listed | 319.2 | -1.1% | -6.2% | 1.8x | 4.72B | 1.3% | 1 |  |
| AMC | 2026-12-11 00:50 | other | listed | 3.63 | -4.0% | +23.5% | 1.7x | 831.1M | 4.4% | 0 |  |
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
