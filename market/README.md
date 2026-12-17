# Stage 2 market snapshots

Updated 2026-12-17T00:45:17Z. Each Stage 1 candidate's market data as of the moment it was flagged (price, volume vs
its 20-day average, float, short interest, SEC dilution filings), plus two matched controls nobody was talking
about. Full rows: `snapshots.csv`; definitions: docs/stage2.md on `main`. Statistical context, not advice.

603 candidates and 1195 controls so far. Archetypes: other 577, low_float_runner 20, unknown 5, otc_penny 1.

| Ticker | Flagged (UTC) | Archetype | Venue | Price | Since close | 5 days | Rel. volume | Float | Short % float | Dilution filings 90d | Problems |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NYT | 2026-12-17 00:44 | other | listed | 74.5 | +0.1% | +0.1% | 1.0x | 132.0M | 14.7% | 0 |  |
| BZAI | 2026-12-17 00:44 | other | listed | 0.2808 | -5.4% | +128.4% | 4.8x | 100.2M | 15.7% | 4 |  |
| INTC | 2026-12-16 00:51 | other | listed | 51.02 | -0.6% | -7.3% | 0.8x | 4.87B | 3.7% | 0 |  |
| EWY | 2026-12-16 00:51 | other | listed | 117.1 | -1.9% | -18.6% | 1.4x |  |  |  |  |
| BYND | 2026-12-16 00:51 | other | listed | 10.47 | -2.1% | +50.6% | 2.1x | 18.1M | 37.2% | 0 |  |
| ANT | 2026-12-16 00:51 | other | listed | 130.4 | +0.9% | +10.6% | 0.7x | 196.1M | 56.1% | 6 |  |
| GLD | 2026-12-15 01:07 | other | listed | 337.4 | -1.0% | -1.8% | 0.6x |  |  | 0 |  |
| ASTS | 2026-12-15 01:07 | other | listed | 23.35 | -2.3% | -14.4% | 0.7x | 273.6M | 28.7% | 2 |  |
| ORCL | 2026-12-14 21:43 | other | listed | 102.2 | +3.6% | +4.0% | 1.9x | 1.89B | 2.7% | 5 |  |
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
