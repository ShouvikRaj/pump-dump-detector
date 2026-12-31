# Stage 3 tracking

Updated 2026-12-31T22:52:29Z. Each candidate and control is followed for 20 trading sessions after its flag (`track/daily.csv`, `track/filings.csv`); this table is rebuilt from those rows each run (`track/outcomes.csv`). Returns are against the price at the flag. Definitions: docs/stage3.md in the code branch.

| Flagged (UTC) | Ticker | Role | Archetype | Status | Sessions | Max high, 5 sessions | Drop from that peak, 10 after | Close after 5 | Close after 20 | 8-Ks by 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-17 13:36 | MRSH | control | other | active | 10 | +3% |  | +2% |  | 0 |
| 2026-12-17 13:36 | TT | control | other | active | 10 | +2% |  | +2% |  | 2 |
| 2026-12-17 13:36 | MRNA | candidate | other | active | 10 | +5% |  | -6% |  | 0 |
| 2026-12-17 10:56 | EVRL | control | other | active | 10 | +8% |  | -15% |  | 1 |
| 2026-12-17 10:56 | BIOT | control | other | active | 10 | +8% |  | -2% |  | 2 |
| 2026-12-17 10:56 | OLB | candidate | other | active | 10 | +17% |  | -55% |  | 1 |
| 2026-12-17 00:55 | LOW | control | other | active | 10 | +2% |  | +2% |  | 0 |
| 2026-12-17 00:55 | GILD | control | other | active | 10 | +5% |  | +4% |  | 0 |
| 2026-12-17 00:55 | SCCO | control | other | active | 10 | +7% |  | +6% |  | 0 |
| 2026-12-17 00:55 | LOW | control | other | active | 10 | +2% |  | +2% |  | 0 |
| 2026-12-17 00:55 | JPM | candidate | other | active | 10 | +6% |  | +5% |  | 0 |
| 2026-12-17 00:55 | MRVL | candidate | other | active | 10 | +11% |  | +3% |  | 0 |
| 2026-12-17 00:44 | FURY | control | other | active | 10 | +7% |  | +2% |  | 1 |
| 2026-12-17 00:44 | CPHI | control | other | active | 10 | +100% |  | +54% |  | 1 |
| 2026-12-17 00:44 | PB | control | other | active | 10 | +2% |  | +1% |  | 0 |
| 2026-12-17 00:44 | BJ | control | other | active | 10 | +3% |  | +0% |  | 0 |
| 2026-12-17 00:44 | BZAI | candidate | other | active | 10 | +15% |  | -24% |  | 1 |
| 2026-12-17 00:44 | NYT | candidate | other | active | 10 | +6% |  | +5% |  | 0 |
| 2026-12-16 00:51 | MRK | control | other | active | 11 | +3% |  | +0% |  | 0 |
| 2026-12-16 00:51 | GIBO | control | other | active | 11 | +1% | -34% | -19% |  | 0 |
| 2026-12-16 00:51 | REFI | control | other | active | 11 | +4% |  | +3% |  | 0 |
| 2026-12-16 00:51 | CLPT | control | other | active | 11 | +5% |  | -5% |  | 0 |
| 2026-12-16 00:51 | SO | control | other | active | 11 | +2% |  | +1% |  | 0 |
| 2026-12-16 00:51 | PDD | control | other | active | 11 | +3% |  | +3% |  | 1 |
| 2026-12-16 00:51 | BHP | control | other | active | 11 | +7% |  | +6% |  | 0 |
| 2026-12-16 00:51 | UL | control | other | active | 11 | -0% |  | -1% |  | 2 |
| 2026-12-16 00:51 | ANT | candidate | other | active | 11 | +20% |  | +6% |  | 0 |
| 2026-12-16 00:51 | BYND | candidate | other | active | 11 | +0% | -51% | -34% |  | 1 |
| 2026-12-16 00:51 | EWY | candidate | other | active | 11 | +10% |  | +6% |  | 0 |
| 2026-12-16 00:51 | INTC | candidate | other | active | 11 | +16% |  | +11% |  | 0 |
| 2026-12-15 01:07 | REXR | control | other | active | 12 | +1% | -5% | +0% |  | 0 |
| 2026-12-15 01:07 | RYN | control | other | active | 12 | +0% | -6% | -6% |  | 0 |
| 2026-12-15 01:07 | RACE | control | other | active | 12 | +3% |  | +3% |  | 1 |
| 2026-12-15 01:07 | WM | control | other | active | 12 | +1% | -4% | -2% |  | 0 |
| 2026-12-15 01:07 | ASTS | candidate | other | active | 12 | +52% |  | +41% |  | 1 |
| 2026-12-15 01:07 | GLD | candidate | other | active | 12 | +1% | -6% | -2% |  | 0 |
| 2026-12-14 21:43 | APH | control | other | active | 12 | +10% |  | +8% |  | 0 |
| 2026-12-14 21:43 | CVX | control | other | active | 12 | +4% |  | +4% |  | 0 |
| 2026-12-14 21:43 | ORCL | candidate | other | active | 12 | +23% |  | +18% |  | 0 |
| 2026-12-12 01:34 | AJG | control | other | active | 13 | +3% |  | +2% |  | 0 |
| 2026-12-12 01:34 | DCO | control | other | active | 13 | +6% |  | +4% |  | 0 |
| 2026-12-12 01:34 | HRI | control | other | active | 13 | +2% |  | +1% |  | 0 |
| 2026-12-12 01:34 | LPLA | control | other | active | 13 | +2% | -9% | -1% |  | 0 |
| 2026-12-12 01:34 | GMAB | control | other | active | 13 | -2% | -6% | -7% |  | 4 |
| 2026-12-12 01:34 | ELS | control | other | active | 13 | +1% | -4% | -2% |  | 0 |
| 2026-12-12 01:34 | VZ | control | other | active | 13 | +4% |  | +4% |  | 0 |
| 2026-12-12 01:34 | UL | control | other | active | 13 | +1% | -4% | -3% |  | 1 |
| 2026-12-12 01:34 | LEN | control | other | active | 13 | +1% | -21% | -16% |  | 1 |
| 2026-12-12 01:34 | ENTG | control | other | active | 13 | +15% |  | +13% |  | 0 |
| 2026-12-12 01:34 | AMZN | candidate | other | active | 13 | +5% |  | +4% |  | 0 |
| 2026-12-12 01:34 | GOOGL | candidate | other | active | 13 | +5% |  | +5% |  | 0 |
| 2026-12-12 01:34 | NBIS | candidate | other | active | 13 | +25% |  | +25% |  | 0 |
| 2026-12-12 01:34 | NFLX | candidate | other | active | 13 | +0% | -7% | -1% |  | 0 |
| 2026-12-12 01:34 | PFG | candidate | other | active | 13 | +3% | -6% | +1% |  | 1 |
| 2026-12-12 01:12 | ENLT | control | other | active | 13 | +14% |  | +13% |  | 8 |
| 2026-12-12 01:12 | PBA | control | other | active | 13 | +2% |  | +1% |  | 1 |
| 2026-12-12 01:12 | PDI | control | other | active | 13 | -0% | -3% | -1% |  | 0 |
| 2026-12-12 01:12 | BBWI | control | other | active | 13 | +2% | -18% | -6% |  | 0 |
| 2026-12-12 01:12 | CRWV | candidate | other | active | 13 | +35% |  | +34% |  | 1 |
| 2026-12-12 01:12 | IREN | candidate | other | active | 13 | +16% |  | +16% |  | 0 |
| 2026-12-12 01:04 | CRS | control | other | active | 13 | +4% | -5% | +0% |  | 0 |
| 2026-12-12 01:04 | AON | control | other | active | 13 | +1% | -4% | -0% |  | 0 |
| 2026-12-12 01:04 | RELX | control | other | active | 13 | +1% | -4% | -1% |  | 0 |
| 2026-12-12 01:04 | PNFP | control | other | active | 13 | +2% | -6% | -0% |  | 0 |
| 2026-12-12 01:04 | GOOG | candidate | other | active | 13 | +5% |  | +5% |  | 0 |
| 2026-12-12 01:04 | TLT | candidate | other | active | 13 | +1% | -4% | -2% |  | 0 |
| 2026-12-11 17:14 | AMT | control | other | active | 14 | +4% | -2% | +3% |  | 0 |
| 2026-12-11 17:14 | TEL | control | other | active | 14 | +3% |  | +3% |  | 0 |
| 2026-12-11 17:14 | DELL | candidate | other | active | 14 | +14% |  | +13% |  | 0 |
| 2026-12-11 03:05 | MTX | control | other | active | 14 | +6% | -7% | +1% |  | 0 |
| 2026-12-11 03:05 | AVLN | control | other | active | 14 | +22% | -11% | +16% |  | 0 |
| 2026-12-11 03:05 | TQQQ | candidate | other | active | 14 | +18% |  | +18% |  | 0 |
| 2026-12-11 00:50 | UGP | control | other | active | 14 | +5% |  | +5% |  | 0 |
| 2026-12-11 00:50 | RUM | control | low_float_runner | active | 14 | +24% |  | +16% |  | 1 |
| 2026-12-11 00:50 | LOW | control | other | active | 14 | +3% | -9% | -6% |  | 1 |
| 2026-12-11 00:50 | PTC | control | other | active | 14 | +0% | -1% | +0% |  | 1 |
| 2026-12-11 00:50 | PAMT | control | low_float_runner | active | 14 | +2% | -16% | -4% |  | 0 |
| 2026-12-11 00:50 | USAU | control | low_float_runner | active | 14 | +4% | -19% | -8% |  | 0 |
| 2026-12-11 00:50 | FER | control | other | active | 14 | +4% | -3% | +1% |  | 1 |
| 2026-12-11 00:50 | D | control | other | active | 14 | -0% | -5% | -2% |  | 0 |
| 2026-12-11 00:50 | XCUR | control | low_float_runner | active | 14 | +4% | -9% | -1% |  | 0 |
| 2026-12-11 00:50 | HIND | control | low_float_runner | active | 14 | +56% |  | +20% |  | 0 |
| 2026-12-11 00:50 | AGM | control | other | active | 14 | +3% |  | +3% |  | 1 |
| 2026-12-11 00:50 | TTAN | control | other | active | 14 | -0% | -13% | -8% |  | 0 |
| 2026-12-11 00:50 | AMC | candidate | other | active | 14 | +8% | -14% | +1% |  | 0 |
| 2026-12-11 00:50 | AVGO | candidate | other | active | 14 | +22% |  | +22% |  | 0 |
| 2026-12-11 00:50 | BYND | candidate | low_float_runner | active | 14 | +34% | -51% | -1% |  | 1 |
| 2026-12-11 00:50 | IBKR | candidate | other | active | 14 | +5% |  | +4% |  | 0 |
| 2026-12-11 00:50 | MOBX | candidate | low_float_runner | active | 14 | -11% | -48% | -50% |  | 1 |
| 2026-12-11 00:50 | SGOV | candidate | other | active | 14 | +0% |  | +0% |  | 0 |
| 2026-12-10 00:39 | MBGL | control | other | active | 15 | -1% | -4% | -2% |  | 0 |
| 2026-12-10 00:39 | STAG | control | other | active | 15 | +2% | -4% | -1% |  | 0 |
| 2026-12-10 00:39 | GME | candidate | other | active | 15 | +1% | -22% | -17% |  | 2 |
| 2026-12-08 00:47 | LNT | control | other | active | 17 | -0% | -7% | -5% |  | 1 |
| 2026-12-08 00:47 | NDAQ | control | other | active | 17 | +4% | -8% | -3% |  | 1 |
| 2026-12-08 00:47 | EMA | control | other | active | 17 | -0% | -5% | -1% |  | 0 |
| 2026-12-08 00:47 | PKX | control | other | active | 17 | +3% | -9% | -3% |  | 1 |
| 2026-12-08 00:47 | CBSH | control | other | active | 17 | +1% | -9% | -6% |  | 0 |
| 2026-12-08 00:47 | HNGE | control | other | active | 17 | +4% | -8% | -1% |  | 0 |
| 2026-12-08 00:47 | SYRE | control | other | active | 17 | +5% | -5% | +0% |  | 0 |
| 2026-12-08 00:47 | TTC | control | other | active | 17 | +0% | -16% | -6% |  | 1 |
| 2026-12-08 00:47 | IBKR | candidate | other | active | 17 | +7% | -8% | +3% |  | 0 |
| 2026-12-08 00:47 | LULU | candidate | other | active | 17 | +4% | -13% | -4% |  | 1 |
| 2026-12-08 00:47 | NYT | candidate | other | active | 17 | +3% | -5% | +2% |  | 0 |
| 2026-12-08 00:47 | STRC | candidate | other | active | 17 | +4% | -7% | +3% |  | 3 |
| 2026-12-06 00:54 | LSAK | control | other | active | 18 | +19% | -8% | +13% |  | 1 |
| 2026-12-06 00:54 | AGNT | control | other | active | 18 | +4% | -19% | -5% |  | 0 |
| 2026-12-06 00:54 | ECC | candidate | other | active | 18 | -0% | -14% | -8% |  | 1 |
| 2026-12-06 00:45 | ANGX | control | other | active | 18 | +6% | -18% | -2% |  | 0 |
| 2026-12-06 00:45 | CTKB | control | other | active | 18 | +1% | -15% | -6% |  | 0 |
| 2026-12-06 00:45 | DJT | candidate | other | active | 18 | +0% | -31% | -17% |  | 2 |
| 2026-12-05 01:01 | BAX | control | other | active | 18 | +3% | -7% | -3% |  | 0 |
| 2026-12-05 01:01 | BWA | control | other | active | 18 | -0% | -9% | -4% |  | 0 |
| 2026-12-05 01:01 | ASTS | candidate | other | active | 18 | +5% | -24% | -12% |  | 1 |
| 2026-12-05 00:55 | GD | control | other | active | 18 | +1% | -8% | -1% |  | 0 |
| 2026-12-05 00:55 | TLN | control | other | active | 18 | +2% | -7% | -3% |  | 0 |
| 2026-12-05 00:55 | CAH | control | other | active | 18 | +1% | -5% | -1% |  | 0 |
| 2026-12-05 00:55 | AVY | control | other | active | 18 | +1% | -10% | -3% |  | 0 |
| 2026-12-05 00:55 | MSI | control | other | active | 18 | +0% | -6% | -3% |  | 0 |
| 2026-12-05 00:55 | LIN | control | other | active | 18 | +1% | -9% | -5% |  | 0 |
| 2026-12-05 00:55 | MFC | control | other | active | 18 | -0% | -9% | -8% |  | 0 |
| 2026-12-05 00:55 | CHT | control | other | active | 18 | +5% | -1% | +5% |  | 1 |
| 2026-12-05 00:55 | ADP | control | other | active | 18 | +2% | -10% | -3% |  | 0 |
| 2026-12-05 00:55 | MEDP | control | other | active | 18 | +0% | -7% | -6% |  | 0 |
| 2026-12-05 00:55 | HWKN | control | other | active | 18 | -0% | -12% | -6% |  | 0 |
| 2026-12-05 00:55 | AEIS | control | other | active | 18 | -4% | -6% | -5% |  | 0 |
| 2026-12-05 00:55 | BAER | control | other | active | 18 | +13% | -34% | +8% |  | 0 |
| 2026-12-05 00:55 | EHTH | control | other | active | 18 | -1% | -30% | -18% |  | 0 |
| 2026-12-05 00:55 | PB | control | other | active | 18 | -0% | -11% | -7% |  | 0 |
| 2026-12-05 00:55 | NTR | control | other | active | 18 | +1% | -9% | -6% |  | 0 |
| 2026-12-05 00:55 | TSCO | control | other | active | 18 | -1% | -9% | -5% |  | 0 |
| 2026-12-05 00:55 | CSGP | control | other | active | 18 | +6% | -17% | -2% |  | 0 |
| 2026-12-05 00:55 | WHK | control | other | active | 18 | +3% | -6% | -0% |  | 1 |
| 2026-12-05 00:55 | CRBG | control | other | active | 18 | +0% | -15% | -13% |  | 0 |
| 2026-12-05 00:55 | DJCO | control | other | active | 18 | +1% | -12% | -4% |  | 0 |
| 2026-12-05 00:55 | CASY | control | other | active | 18 | +6% | -3% | +3% |  | 3 |
| 2026-12-05 00:55 | AMD | candidate | other | active | 18 | +1% | -10% | -5% |  | 1 |
| 2026-12-05 00:55 | AVGO | candidate | other | active | 18 | +13% | -1% | +12% |  | 1 |
| 2026-12-05 00:55 | GLD | candidate | other | active | 18 | +2% | -7% | -2% |  | 0 |
| 2026-12-05 00:55 | IBIT | candidate | other | active | 18 | +15% | -17% | +5% |  | 0 |
| 2026-12-05 00:55 | META | candidate | other | active | 18 | +11% | -4% | +11% |  | 1 |
| 2026-12-05 00:55 | NVDA | candidate | other | active | 18 | +0% | -12% | -5% |  | 1 |
| 2026-12-05 00:55 | RETO | candidate | other | active | 18 | -3% | -54% | -29% |  | 1 |
| 2026-12-05 00:55 | SCHD | candidate | other | active | 18 | +1% | -9% | -5% |  | 0 |
| 2026-12-05 00:55 | SMCI | candidate | other | active | 18 | +1% | -13% | -10% |  | 0 |
| 2026-12-05 00:55 | SOXS | candidate | other | active | 18 | +13% | -42% | -1% |  | 0 |
| 2026-12-05 00:55 | VOO | candidate | other | active | 18 | +0% | -5% | -3% |  | 0 |
| 2026-12-04 23:12 | EAT | control | other | active | 18 | +1% | -13% | -3% |  | 0 |
| 2026-12-04 23:12 | GRMN | control | other | active | 18 | +2% | -10% | -5% |  | 0 |
| 2026-12-04 23:12 | VTI | candidate | other | active | 18 | +0% | -5% | -3% |  | 0 |
| 2026-12-04 20:23 | SHEL | control | other | active | 19 | +2% | -11% | -0% |  | 0 |
| 2026-12-04 20:23 | MRK | control | other | active | 19 | +2% | -9% | -4% |  | 1 |
| 2026-12-04 20:23 | ORCL | candidate | other | active | 19 | +7% | -8% | -1% |  | 1 |
| 2026-12-04 00:41 | VTEX | control | other | active | 19 | +5% | -10% | +1% |  | 0 |
| 2026-12-04 00:41 | SGML | control | other | active | 19 | +1% | -27% | -18% |  | 2 |
| 2026-12-04 00:41 | EXEL | control | other | active | 19 | +1% | -7% | -2% |  | 0 |
| 2026-12-04 00:41 | BEN | control | other | active | 19 | +0% | -14% | -7% |  | 0 |
| 2026-12-04 00:41 | PONY | control | other | active | 19 | +1% | -18% | -11% |  | 1 |
| 2026-12-04 00:41 | WB | control | other | active | 19 | +0% | -3% | -0% |  | 0 |
| 2026-12-04 00:41 | VYLR | control | other | active | 19 | +2% | -9% | -4% |  | 1 |
| 2026-12-04 00:41 | ROIV | control | other | active | 19 | -0% | -14% | -9% |  | 1 |
| 2026-12-04 00:41 | ECC | candidate | other | active | 19 | +0% | -15% | -5% |  | 1 |
| 2026-12-04 00:41 | IONQ | candidate | other | active | 19 | +5% | -23% | -13% |  | 0 |
| 2026-12-04 00:41 | LAES | candidate | other | active | 19 | +14% | -33% | -3% |  | 5 |
| 2026-12-04 00:41 | MSTR | candidate | other | active | 19 | -1% | -27% | -11% |  | 3 |
| 2026-12-03 00:53 | MPWR | control | other | done | 20 | +8% | -13% | +0% | +2% | 1 |
| 2026-12-03 00:53 | UI | control | other | done | 20 | +6% | -6% | +4% | +17% | 1 |
| 2026-12-03 00:53 | MRSH | control | other | done | 20 | +3% | -8% | -1% | -1% | 0 |
| 2026-12-03 00:53 | NET | control | other | done | 20 | +18% | -21% | +6% | +25% | 1 |
| 2026-12-03 00:53 | ASML | candidate | other | done | 20 | +6% | -10% | +0% | +4% | 0 |
| 2026-12-03 00:53 | CRM | candidate | other | done | 20 | +10% | -19% | +2% | -11% | 0 |
| 2026-12-03 00:46 | DLR | control | other | done | 20 | +1% | -7% | -0% | -2% | 1 |
| 2026-12-03 00:46 | TROW | control | other | done | 20 | +1% | -15% | -3% | -12% | 0 |
| 2026-12-03 00:46 | ALAB | candidate | other | done | 20 | +8% | -22% | -7% | -6% | 0 |
| 2026-12-02 01:39 | IESC | control | other | done | 20 | +4% | -19% | -10% | -16% | 0 |
| 2026-12-02 01:39 | ALGN | control | other | done | 20 | +0% | -13% | -3% | -10% | 0 |
| 2026-12-02 01:39 | AMZN | candidate | other | done | 20 | +1% | -8% | -1% | +3% | 1 |
| 2026-12-02 00:46 | RVTY | control | other | done | 20 | +4% | -9% | +2% | +3% | 0 |
| 2026-12-02 00:46 | TSN | control | other | done | 20 | +5% | -5% | +4% | +3% | 0 |
| 2026-12-02 00:46 | RDDT | candidate | other | done | 20 | +4% | -13% | -1% | +10% | 0 |
| 2026-12-02 00:40 | POOL | control | other | done | 20 | +5% | -13% | -0% | -8% | 0 |
| 2026-12-02 00:40 | APD | control | other | done | 20 | +3% | -14% | -1% | -7% | 2 |
| 2026-12-02 00:40 | LOAR | control | other | done | 20 | +8% | -7% | +4% | +13% | 0 |
| 2026-12-02 00:40 | WIX | control | other | done | 20 | +1% | -15% | -5% | -16% | 0 |
| 2026-12-02 00:40 | NCLH | control | other | done | 20 | +3% | -11% | -4% | -5% | 0 |
| 2026-12-02 00:40 | FHN | control | other | done | 20 | +0% | -12% | -5% | -9% | 0 |
| 2026-12-02 00:40 | SOHU | control | other | done | 20 | +3% | -5% | +1% | +6% | 0 |
| 2026-12-02 00:40 | RPT | control | other | done | 20 | +1% | -12% | -5% | -7% | 0 |
| 2026-12-02 00:40 | PRAX | control | other | done | 20 | +5% | -21% | -5% | -15% | 0 |
| 2026-12-02 00:40 | CI | control | other | done | 20 | +4% | -13% | -0% | -1% | 2 |
| 2026-12-02 00:40 | MRK | control | other | done | 20 | +5% | -9% | +2% | -3% | 1 |
| 2026-12-02 00:40 | PG | control | other | done | 20 | +4% | -5% | +3% | +1% | 0 |
| 2026-12-02 00:40 | CHKP | control | other | done | 20 | +13% | -12% | +10% | +19% | 1 |
| 2026-12-02 00:40 | AKAM | control | other | done | 20 | +20% | -8% | +19% | +31% | 0 |
| 2026-12-02 00:40 | HOMB | control | other | done | 20 | +1% | -13% | -3% | -11% | 0 |
| 2026-12-02 00:40 | FSLY | control | other | done | 20 | +18% | -18% | +17% | +22% | 0 |
| 2026-12-02 00:40 | CASH | control | other | done | 20 | +2% | -14% | -4% | -14% | 0 |
| 2026-12-02 00:40 | DAC | control | other | done | 20 | +7% | -10% | +7% | +8% | 0 |
| 2026-12-02 00:40 | AVGO | candidate | other | done | 20 | +2% | -13% | -8% | +16% | 1 |
| 2026-12-02 00:40 | INTC | candidate | other | done | 20 | +4% | -20% | -10% | -8% | 0 |
| 2026-12-02 00:40 | IREN | candidate | other | done | 20 | +10% | -36% | -15% | -17% | 0 |
| 2026-12-02 00:40 | JEM | candidate | other | done | 20 | +122% | -99% | -96% | -99% | 4 |
| 2026-12-02 00:40 | MSFT | candidate | other | done | 20 | +0% | -12% | +0% | -3% | 1 |
| 2026-12-02 00:40 | PLTR | candidate | other | done | 20 | +3% | -7% | +2% | +17% | 0 |
| 2026-12-02 00:40 | RBRK | candidate | other | done | 20 | +24% | -20% | +21% | +66% | 0 |
| 2026-12-02 00:40 | SLS | candidate | other | done | 20 | +11% | -46% | -0% | -43% | 0 |
| 2026-12-02 00:40 | USO | candidate | other | done | 20 | +2% | -13% | -4% | -9% | 0 |
| 2026-12-01 21:53 | LNT | control | other | done | 20 | +3% | -8% | -0% | -3% | 0 |
| 2026-12-01 21:53 | L | control | other | done | 20 | +1% | -8% | +0% | -3% | 0 |
| 2026-12-01 21:53 | CI | control | other | done | 20 | +4% | -13% | -0% | -1% | 2 |
| 2026-12-01 21:53 | BNS | control | other | done | 20 | +1% | -9% | -1% | -4% | 1 |
| 2026-12-01 21:53 | CRDO | candidate | other | done | 20 | +9% | -29% | -16% | -18% | 0 |
| 2026-12-01 21:53 | MRVL | candidate | other | done | 20 | +11% | -16% | -2% | +6% | 1 |
| 2026-12-01 17:14 | SN | control | other | done | 20 | +13% | -12% | +11% | +3% | 0 |
| 2026-12-01 17:14 | ODFL | control | other | done | 20 | +3% | -15% | -4% | -6% | 1 |
| 2026-12-01 17:14 | CBRS | candidate | other | done | 20 | +6% | -28% | -20% | -4% | 0 |
| 2026-12-01 13:41 | GRMN | control | other | done | 20 | +2% | -10% | -2% | -2% | 0 |
| 2026-12-01 13:41 | KEYS | control | other | done | 20 | +5% | -10% | -2% | +2% | 0 |
| 2026-12-01 13:41 | BE | candidate | other | done | 20 | +14% | -27% | -5% | +1% | 0 |
| 2026-12-01 00:44 | MKTX | control | other | active | 16 | +0% | -0% | +0% |  | 0 |
| 2026-12-01 00:44 | CMI | control | other | done | 20 | +6% | -9% | -1% | +4% | 0 |
| 2026-12-01 00:44 | FSV | control | other | done | 20 | +3% | -8% | -0% | -3% | 1 |
| 2026-12-01 00:44 | SBAC | control | other | done | 20 | +4% | -4% | +2% | +6% | 1 |
| 2026-12-01 00:44 | VLTO | control | other | done | 20 | +2% | -8% | +0% | -1% | 0 |
| 2026-12-01 00:44 | GFI | control | other | done | 20 | +6% | -8% | +5% | +1% | 3 |
| 2026-12-01 00:44 | RVTY | control | other | done | 20 | +3% | -9% | +2% | +3% | 0 |
| 2026-12-01 00:44 | DG | control | other | done | 20 | +2% | -6% | +1% | +4% | 1 |
| 2026-12-01 00:44 | MA | control | other | done | 20 | +3% | -7% | +2% | +3% | 0 |
| 2026-12-01 00:44 | WELL | control | other | done | 20 | +5% | -4% | +4% | +7% | 1 |
| 2026-12-01 00:44 | TJX | control | other | done | 20 | +2% | -6% | -2% | +1% | 0 |
| 2026-12-01 00:44 | MTB | control | other | done | 20 | -0% | -14% | -5% | -11% | 1 |
| 2026-12-01 00:44 | GOOG | candidate | other | done | 20 | +2% | -13% | -2% | -3% | 0 |
| 2026-12-01 00:44 | GOOGL | candidate | other | done | 20 | +2% | -13% | -2% | -3% | 0 |
| 2026-12-01 00:44 | HOOD | candidate | other | done | 20 | +5% | -16% | -4% | +0% | 0 |
| 2026-12-01 00:44 | MSTR | candidate | other | done | 20 | +6% | -35% | -21% | -24% | 2 |
| 2026-12-01 00:44 | PANW | candidate | other | done | 20 | +20% | -12% | +15% | +28% | 1 |
| 2026-12-01 00:44 | SPCX | candidate | other | done | 20 | +3% | -10% | -6% | +13% | 2 |
| 2026-11-30 18:54 | CERS | control | other | done | 20 | +14% | -6% | +12% | +15% | 1 |
| 2026-11-30 18:54 | DSX | control | other | done | 20 | +5% | -10% | +2% | +16% | 3 |
| 2026-11-30 18:54 | LAES | candidate | other | done | 20 | +148% | -38% | +95% | +27% | 5 |
| 2026-11-30 15:22 | NOC | control | other | done | 20 | +7% | -13% | +5% | +4% | 1 |
| 2026-11-30 15:22 | ALX | control | other | done | 20 | +1% | -6% | -1% | +4% | 0 |
| 2026-11-30 15:22 | TSLA | candidate | other | done | 20 | +6% | -20% | +1% | -5% | 2 |
| 2026-11-28 00:38 | ISRG | control | other | done | 20 | +0% | -9% | -2% | +1% | 0 |
| 2026-11-28 00:38 | SYK | control | other | done | 20 | +0% | -13% | -5% | -10% | 0 |
| 2026-11-28 00:38 | SAP | candidate | other | done | 20 | -1% | -7% | -4% | -4% | 0 |
| 2026-11-26 00:54 | MMM | control | other | done | 20 | +2% | -9% | +1% | -1% | 0 |
| 2026-11-26 00:54 | HON | control | other | done | 20 | +6% | -11% | +5% | +4% | 1 |
| 2026-11-26 00:54 | MEDP | control | other | done | 20 | +5% | -7% | +3% | +7% | 0 |
| 2026-11-26 00:54 | WWD | control | other | done | 20 | +9% | -6% | +8% | +10% | 0 |
| 2026-11-26 00:54 | WAB | control | other | done | 20 | +6% | -10% | +5% | +1% | 0 |
| 2026-11-26 00:54 | STLD | control | other | done | 20 | +6% | -11% | +4% | +3% | 0 |
| 2026-11-26 00:54 | AAPL | candidate | other | done | 20 | +1% | -6% | -2% | -3% | 0 |
| 2026-11-26 00:54 | META | candidate | other | done | 20 | +7% | -5% | +2% | +20% | 1 |
| 2026-11-26 00:54 | VTI | candidate | other | done | 20 | +3% | -7% | +3% | +3% | 0 |
| 2026-11-26 00:44 | REVB | control | low_float_runner | done | 20 | +5% | -18% | -7% | +1% | 0 |
| 2026-11-26 00:44 | INTS | control | low_float_runner | done | 20 | +9% | -13% | -1% | +7% | 0 |
| 2026-11-26 00:44 | SEPN | control | other | done | 20 | +17% | -12% | +13% | +22% | 0 |
| 2026-11-26 00:44 | OCFC | control | other | done | 20 | +1% | -11% | -5% | -10% | 0 |
| 2026-11-26 00:44 | EXE | control | other | done | 20 | +2% | -10% | -1% | -1% | 0 |
| 2026-11-26 00:44 | PACS | control | other | done | 20 | +4% | -3% | +4% | +15% | 0 |
| 2026-11-26 00:44 | NRSN | candidate | low_float_runner | done | 20 | +12% | -63% | -42% | -61% | 2 |
| 2026-11-26 00:44 | SOXL | candidate | other | done | 20 | +46% | -38% | +42% | +16% | 0 |
| 2026-11-26 00:44 | SOXS | candidate | other | done | 20 | +5% | -39% | -35% | -38% | 0 |
| 2026-11-25 21:55 | ATRC | control | other | done | 20 | -3% | -8% | -8% | +4% | 0 |
| 2026-11-25 21:55 | BILL | control | other | done | 20 | +1% | -1% | +1% | +0% | 0 |
| 2026-11-25 21:55 | SGOV | candidate | other | done | 20 | +0% | -0% | -0% | -0% | 0 |
| 2026-11-25 00:43 | BMR | control | other | done | 20 | +39% | -26% | +35% | -10% | 0 |
| 2026-11-25 00:43 | OBAI | control | other | done | 20 | +0% | -74% | -34% | -83% | 0 |
| 2026-11-25 00:43 | BENF | candidate | other | done | 20 | +49% | -60% | -9% | -7% | 0 |
| 2026-11-24 21:15 | ETN | control | other | done | 20 | +12% | -14% | +10% | +5% | 0 |
| 2026-11-24 21:15 | HCA | control | other | done | 20 | +5% | -11% | -5% | +6% | 0 |
| 2026-11-24 21:15 | DELL | candidate | other | done | 20 | +25% | -19% | +23% | +25% | 0 |
| 2026-11-24 00:45 | MNKD | control | other | done | 20 | +5% | -5% | +3% | +7% | 0 |
| 2026-11-24 00:45 | FINV | control | other | done | 20 | +14% | -14% | +12% | +15% | 1 |
| 2026-11-24 00:45 | EQT | control | other | done | 20 | +10% | -13% | +8% | -0% | 0 |
| 2026-11-24 00:45 | TRP | control | other | done | 20 | +6% | -3% | +6% | +10% | 1 |
| 2026-11-24 00:45 | LAB | control | other | active | 10 | +9% |  | +0% |  | 2 |
| 2026-11-24 00:45 | HTLM | control | other | done | 20 | +12% | -18% | -8% | +22% | 0 |
| 2026-11-24 00:45 | ENLV | control | low_float_runner | done | 20 | +42% | -80% | +29% | -63% | 3 |
| 2026-11-24 00:45 | ADGM | control | low_float_runner | done | 20 | -2% | -43% | -15% | -26% | 2 |
| 2026-11-24 00:45 | TTC | control | other | done | 20 | +3% | -9% | +2% | -12% | 1 |
| 2026-11-24 00:45 | FUTU | control | other | done | 20 | +5% | -7% | +4% | +2% | 1 |
| 2026-11-24 00:45 | DYAI | control | other | done | 20 | +0% | -28% | -16% | -4% | 0 |
| 2026-11-24 00:45 | VHUB | control | other | done | 20 | +36% | -44% | -0% | -36% | 2 |
| 2026-11-24 00:45 | DJT | candidate | other | done | 20 | +24% | -43% | +19% | -39% | 4 |
| 2026-11-24 00:45 | HPE | candidate | other | done | 20 | +5% | -12% | +5% | +9% | 0 |
| 2026-11-24 00:45 | IVVD | candidate | other | done | 20 | +34% | -34% | +30% | +8% | 0 |
| 2026-11-24 00:45 | MSS | candidate | low_float_runner | done | 20 | +11% | -41% | -23% | -34% | 2 |
| 2026-11-24 00:45 | NYT | candidate | other | done | 20 | +7% | -6% | +2% | +14% | 0 |
| 2026-11-24 00:45 | SOAR | candidate | other | done | 20 | +7% | -19% | +4% | +5% | 0 |
| 2026-11-23 00:51 | JHX | control | other | done | 20 | +11% | -15% | +8% | -8% | 1 |
| 2026-11-23 00:51 | RF | control | other | done | 20 | +5% | -14% | +3% | -10% | 0 |
| 2026-11-23 00:51 | SMCI | candidate | other | done | 20 | +19% | -21% | +7% | +19% | 0 |
| 2026-11-22 00:48 | RYAAY | control | other | done | 20 | +7% | -5% | +3% | +8% | 3 |
| 2026-11-22 00:48 | HONA | control | other | done | 20 | +13% | -7% | +10% | +14% | 0 |
| 2026-11-22 00:48 | DT | control | other | done | 20 | +9% | -5% | +5% | +16% | 1 |
| 2026-11-22 00:48 | TRMB | control | other | done | 20 | +10% | -6% | +8% | +11% | 0 |
| 2026-11-22 00:48 | MSTR | candidate | other | done | 20 | +15% | -33% | +0% | -27% | 3 |
| 2026-11-22 00:48 | NYT | candidate | other | done | 20 | +6% | -6% | +4% | +12% | 0 |
| 2026-11-21 03:02 | ESLT | control | other | done | 20 | +7% | -0% | +7% | +31% | 0 |
| 2026-11-21 03:02 | GHC | control | other | done | 20 | +2% | -8% | +1% | -10% | 0 |
| 2026-11-21 03:02 | ASML | candidate | other | done | 20 | +10% | -13% | +2% | +9% | 0 |
| 2026-11-21 00:55 | SCCO | control | other | done | 20 | +8% | -5% | +7% | +5% | 0 |
| 2026-11-21 00:55 | GILD | control | other | done | 20 | +8% | -5% | +5% | -7% | 0 |
| 2026-11-21 00:55 | WWD | control | other | done | 20 | +9% | -8% | +8% | +13% | 0 |
| 2026-11-21 00:55 | SPOT | control | other | done | 20 | +9% | -3% | +8% | +6% | 0 |
| 2026-11-21 00:55 | CRWD | candidate | other | done | 20 | +8% | -6% | +8% | +18% | 2 |
| 2026-11-21 00:55 | VOO | candidate | other | done | 20 | +5% | -5% | +5% | +5% | 0 |
| 2026-11-21 00:46 | KMB | control | other | done | 20 | +4% | -6% | +2% | -3% | 0 |
| 2026-11-21 00:46 | NDAQ | control | other | done | 20 | +7% | -0% | +6% | +9% | 0 |
| 2026-11-21 00:46 | OGEN | control | other | done | 20 | +2% | -38% | -31% | -24% | 2 |
| 2026-11-21 00:46 | EDVA | control | other | done | 20 | +19% | -28% | +11% | +0% | 1 |
| 2026-11-21 00:46 | SNDK | candidate | other | done | 20 | +22% | -32% | +11% | +13% | 0 |
| 2026-11-21 00:46 | VWAV | candidate | other | done | 20 | +19% | -96% | -87% | -95% | 4 |
| 2026-11-20 18:35 | WLFC | control | other | done | 20 | +5% | -11% | -3% | -10% | 0 |
| 2026-11-20 18:35 | FEIM | control | other | done | 20 | +10% | -17% | +7% | +88% | 0 |
| 2026-11-20 18:35 | TLT | candidate | other | done | 20 | +2% | -4% | -0% | -1% | 0 |
| 2026-11-20 17:56 | WMB | control | other | done | 20 | +4% | -0% | +3% | +11% | 0 |
| 2026-11-20 17:56 | COP | control | other | done | 20 | +1% | -8% | -0% | -5% | 0 |
| 2026-11-20 17:56 | ORCL | candidate | other | done | 20 | +16% | -22% | +5% | +18% | 1 |
| 2026-11-20 14:10 | PLPC | control | other | done | 20 | +10% | -15% | +4% | +5% | 0 |
| 2026-11-20 14:10 | DE | control | other | done | 20 | +7% | -6% | +5% | -0% | 2 |
| 2026-11-20 14:10 | NGVT | control | other | done | 20 | +5% | -8% | +5% | -2% | 0 |
| 2026-11-20 14:10 | H | control | other | done | 20 | +2% | -1% | +2% | -0% | 0 |
| 2026-11-20 14:10 | AMD | candidate | other | done | 20 | +2% | -22% | -9% | +10% | 1 |
| 2026-11-20 14:10 | SGOV | candidate | other | done | 20 | +0% | -0% | +0% | -0% | 0 |
| 2026-11-20 03:06 | ADSK | control | other | done | 20 | +8% | -11% | +3% | -8% | 1 |
| 2026-11-20 03:06 | ICE | control | other | done | 20 | +5% | -2% | +5% | +4% | 0 |
| 2026-11-20 03:06 | CAI | control | other | done | 20 | +6% | -14% | -3% | -12% | 0 |
| 2026-11-20 03:06 | GLIBA | control | other | done | 20 | +4% | -7% | +3% | -16% | 0 |
| 2026-11-20 03:06 | INTU | candidate | other | done | 20 | +7% | -12% | -3% | -1% | 0 |
| 2026-11-20 03:06 | ROPE | candidate | other | done | 20 | +3% | -2% | +3% | +1% | 0 |
| 2026-11-20 00:51 | TX | control | other | done | 20 | +9% | -1% | +8% | +8% | 0 |
| 2026-11-20 00:51 | FMS | control | other | done | 20 | +6% | -8% | +4% | +4% | 0 |
| 2026-11-20 00:51 | PACB | control | other | done | 20 | +4% | -18% | -10% | -13% | 0 |
| 2026-11-20 00:51 | CDXS | control | other | done | 20 | +5% | -15% | +0% | +11% | 0 |
| 2026-11-20 00:51 | GME | candidate | other | done | 20 | +2% | -11% | -3% | -21% | 1 |
| 2026-11-20 00:51 | OPEX | candidate | other | done | 20 | +11% | -60% | -35% | -51% | 0 |
| 2026-11-19 03:02 | GILD | control | other | done | 20 | +6% | -5% | +5% | -9% | 0 |
| 2026-11-19 03:02 | RY | control | other | done | 20 | +0% | -5% | -1% | -7% | 3 |
| 2026-11-19 03:02 | CRWD | candidate | other | done | 20 | +2% | -24% | -17% | -4% | 2 |
| 2026-11-19 01:56 | JLL | control | other | done | 20 | +3% | -5% | +3% | -5% | 0 |
| 2026-11-19 01:56 | SITM | control | other | done | 20 | +5% | -24% | -10% | +24% | 0 |
| 2026-11-19 01:56 | MU | candidate | other | done | 20 | +6% | -28% | -16% | +20% | 0 |
| 2026-11-19 00:49 | BPOP | control | other | done | 20 | +0% | -8% | -4% | -15% | 0 |
| 2026-11-19 00:49 | WINA | control | other | done | 20 | +0% | -14% | -4% | -10% | 0 |
| 2026-11-19 00:49 | AGCO | control | other | done | 20 | +0% | -10% | +0% | -12% | 1 |
| 2026-11-19 00:49 | KNX | control | other | done | 20 | +1% | -6% | -0% | -7% | 0 |
| 2026-11-19 00:49 | NNI | control | other | done | 20 | -0% | -6% | -2% | -13% | 0 |
| 2026-11-19 00:49 | WRLD | control | other | done | 20 | +0% | -15% | -8% | -12% | 0 |
| 2026-11-19 00:49 | AMZN | candidate | other | done | 20 | +1% | -14% | -10% | -5% | 0 |
| 2026-11-19 00:49 | LULU | candidate | other | done | 20 | +0% | -9% | -2% | -16% | 0 |
| 2026-11-19 00:49 | SPCX | candidate | other | done | 20 | +2% | -23% | -12% | +5% | 0 |
| 2026-11-19 00:42 | CI | control | other | done | 20 | -0% | -7% | -5% | -11% | 0 |
| 2026-11-19 00:42 | CTAS | control | other | done | 20 | +3% | -6% | +3% | +2% | 0 |
| 2026-11-19 00:42 | ODFL | control | other | done | 20 | +1% | -7% | -0% | -4% | 1 |
| 2026-11-19 00:42 | EXPE | control | other | done | 20 | +1% | -7% | -2% | -5% | 0 |
| 2026-11-19 00:42 | ANT | candidate | unknown | no_price | 0 |  |  |  |  |  |
| 2026-11-19 00:42 | GLD | candidate | other | done | 20 | -1% | -8% | -5% | -1% | 0 |
| 2026-11-19 00:42 | TTWO | candidate | other | done | 20 | +2% | -2% | +2% | -8% | 1 |
| 2026-11-18 21:40 | RY | control | other | done | 20 | +1% | -5% | -0% | -6% | 3 |
| 2026-11-18 21:40 | RTX | control | other | done | 20 | +0% | -4% | -1% | -0% | 0 |
| 2026-11-18 21:40 | PANW | candidate | other | done | 20 | -1% | -9% | -5% | +24% | 0 |
| 2026-11-18 17:15 | RY | control | other | done | 20 | +2% | -7% | -1% | -7% | 0 |
| 2026-11-18 17:15 | RTX | control | other | done | 20 | +1% | -5% | -0% | +0% | 0 |
| 2026-11-18 17:15 | UNH | candidate | other | done | 20 | +9% | -18% | -4% | -5% | 0 |
| 2026-11-17 23:46 | COCO | control | other | done | 20 | +9% | -18% | -7% | -9% | 1 |
| 2026-11-17 23:46 | OSW | control | other | done | 20 | +3% | -6% | +1% | -2% | 0 |
| 2026-11-17 23:46 | AAOI | candidate | other | done | 20 | +5% | -25% | -8% | -20% | 0 |
| 2026-11-17 21:20 | CCZ | control | other | done | 20 | +0% | -2% | +0% | +1% | 0 |
| 2026-11-17 21:20 | COP | control | other | done | 20 | -0% | -6% | -4% | -12% | 0 |
| 2026-11-17 21:20 | HSBC | candidate | other | done | 20 | -1% | -8% | -6% | -15% | 13 |
| 2026-11-17 18:16 | TD | control | other | done | 20 | +1% | -7% | -3% | -11% | 0 |
| 2026-11-17 18:16 | CHEF | control | other | done | 20 | +3% | -7% | +2% | +9% | 0 |
| 2026-11-17 18:16 | SOXX | candidate | other | done | 20 | +7% | -20% | +1% | -8% | 0 |
| 2026-11-17 16:08 | CAR | control | other | done | 20 | +5% | -7% | +1% | +8% | 0 |
| 2026-11-17 16:08 | AUGO | control | other | done | 20 | +4% | -21% | -8% | -6% | 2 |
| 2026-11-17 16:08 | SPCX | candidate | other | done | 20 | +5% | -23% | -5% | +6% | 0 |
| 2026-11-17 14:06 | OFS | control | low_float_runner | done | 20 | +4% | -14% | -5% | -12% | 0 |
| 2026-11-17 14:06 | NUCL | control | low_float_runner | done | 20 | +3% | -35% | -23% | -37% | 0 |
| 2026-11-17 14:06 | SPAI | candidate | low_float_runner | done | 20 | +13% | -39% | -22% | -27% | 0 |
| 2026-11-17 12:33 | MAX | control | other | done | 20 | +0% | -16% | -10% | -11% | 0 |
| 2026-11-17 12:33 | CLOV | control | other | done | 20 | +1% | -29% | -22% | -23% | 0 |
| 2026-11-17 12:33 | SLS | candidate | other | done | 20 | +211% | -52% | +66% | +42% | 1 |
| 2026-11-17 10:45 | APC | control | other | done | 20 | +1% | -18% | -6% | +7% | 0 |
| 2026-11-17 10:45 | GO | control | other | done | 20 | +2% | -18% | -8% | -9% | 0 |
| 2026-11-17 10:45 | SHAZ | candidate | other | done | 20 | +27% | -41% | +0% | +24% | 1 |
| 2026-11-17 10:05 | NXPI | control | other | done | 20 | +3% | -13% | +1% | -5% | 4 |
| 2026-11-17 10:05 | PAYC | control | other | done | 20 | -1% | -7% | -5% | -6% | 0 |
| 2026-11-17 10:05 | PWR | control | other | done | 20 | +6% | -13% | +5% | +0% | 0 |
| 2026-11-17 10:05 | RACE | control | other | done | 20 | +2% | -5% | -1% | -3% | 2 |
| 2026-11-17 10:05 | JPM | candidate | other | done | 20 | +0% | -8% | -6% | -14% | 1 |
| 2026-11-17 10:05 | SNDK | candidate | other | done | 20 | +6% | -37% | -12% | -17% | 2 |
| 2026-11-17 06:59 | TPG | control | other | done | 20 | +1% | -7% | -2% | -9% | 1 |
| 2026-11-17 06:59 | ARX | control | other | done | 20 | +0% | -0% | +0% | +1% | 0 |
| 2026-11-17 06:59 | ROPE | candidate | other | done | 20 | -0% | -5% | -3% | -6% | 0 |
| 2026-11-17 03:38 | HII | control | other | done | 20 | +2% | -8% | -4% | -1% | 0 |
| 2026-11-17 03:38 | NUTX | control | other | done | 20 | +6% | -14% | +0% | -12% | 1 |
| 2026-11-17 03:38 | RSP | candidate | other | done | 20 | +0% | -6% | -3% | -5% | 0 |
| 2026-11-17 03:28 | FFIN | control | other | done | 20 | +0% | -6% | -3% | -16% | 0 |
| 2026-11-17 03:28 | MMED | control | other | done | 20 | -0% | -14% | -10% | +11% | 1 |
| 2026-11-17 03:28 | ASTS | candidate | other | done | 20 | +2% | -23% | -10% | -20% | 2 |
| 2026-11-17 01:13 | VVV | control | other | done | 20 | +11% | -2% | +10% | +7% | 1 |
| 2026-11-17 01:13 | CLMB | control | other | done | 20 | +2% | -9% | -1% | +2% | 0 |
| 2026-11-17 01:13 | TQQQ | candidate | other | done | 20 | +6% | -30% | -8% | -19% | 0 |
| 2026-11-17 00:48 | ULH | control | other | done | 20 | +6% | -16% | -6% | -19% | 0 |
| 2026-11-17 00:48 | COO | control | other | done | 20 | +0% | -6% | -3% | -6% | 0 |
| 2026-11-17 00:48 | INTC | candidate | other | done | 20 | +12% | -18% | +12% | -4% | 0 |
| 2026-11-17 00:31 | ETN | control | other | done | 20 | +3% | -13% | +0% | -9% | 0 |
| 2026-11-17 00:31 | LII | control | other | done | 20 | +6% | -6% | +2% | +5% | 0 |
| 2026-11-17 00:31 | VOO | candidate | other | done | 20 | -0% | -7% | -2% | -7% | 0 |
| 2026-11-16 23:04 | PM | control | other | done | 20 | +2% | -10% | -7% | -8% | 0 |
| 2026-11-16 23:04 | RY | control | other | done | 20 | -1% | -8% | -6% | -11% | 0 |
| 2026-11-16 23:04 | PLTR | candidate | other | done | 20 | +4% | -15% | -1% | +11% | 0 |
| 2026-11-16 22:11 | ELVA | control | other | done | 20 | +1% | -25% | -11% | -16% | 1 |
| 2026-11-16 22:11 | ENTX | control | other | done | 20 | +17% | -17% | +14% | +14% | 1 |
| 2026-11-16 22:11 | RCAT | candidate | other | done | 20 | +0% | -43% | -30% | -32% | 0 |
| 2026-11-16 20:09 | BNC | control | other | done | 20 | +5% | -29% | -15% | -37% | 0 |
| 2026-11-16 20:09 | TLSI | control | other | done | 20 | +19% | -19% | +4% | -1% | 0 |
| 2026-11-16 20:09 | LXEO | candidate | other | done | 20 | +32% | -36% | -9% | -4% | 0 |
| 2026-11-16 18:57 | AGI | control | other | done | 20 | +2% | -16% | -12% | -3% | 3 |
| 2026-11-16 18:57 | CAI | control | other | done | 20 | +5% | -25% | -18% | -25% | 0 |
| 2026-11-16 18:57 | IREN | candidate | other | done | 20 | +4% | -34% | -28% | -30% | 0 |
| 2026-11-16 16:34 | ANT | candidate | unknown | no_price | 0 |  |  |  |  |  |
| 2026-11-16 15:08 | BKR | control | other | done | 20 | +2% | -9% | -7% | -7% | 1 |
| 2026-11-16 15:08 | SYY | control | other | done | 20 | +3% | -3% | +1% | +0% | 2 |
| 2026-11-16 15:08 | HOOD | candidate | other | done | 20 | +1% | -19% | -17% | -10% | 0 |
| 2026-11-16 07:17 | JBHT | control | other | done | 20 | +0% | -8% | -6% | -8% | 0 |
| 2026-11-16 07:17 | PRU | control | other | done | 20 | +1% | -6% | -5% | -14% | 2 |
| 2026-11-16 07:17 | WMT | candidate | other | done | 20 | +2% | -4% | +0% | -4% | 2 |
| 2026-11-15 23:05 | MKL | control | other | done | 20 | +1% | -3% | -2% | -7% | 1 |
| 2026-11-15 23:05 | FIX | control | other | done | 20 | +8% | -14% | -5% | -1% | 1 |
| 2026-11-15 23:05 | ASML | candidate | other | done | 20 | -2% | -15% | -14% | -14% | 0 |
| 2026-11-15 21:05 | GIB | control | other | done | 20 | +1% | -5% | -3% | +3% | 0 |
| 2026-11-15 21:05 | NVT | control | other | done | 20 | +2% | -16% | -10% | -3% | 0 |
| 2026-11-15 21:05 | COIN | candidate | other | done | 20 | -2% | -23% | -19% | -25% | 0 |
| 2026-11-15 07:52 | MANH | control | other | done | 20 | +1% | -6% | -6% | -7% | 0 |
| 2026-11-15 07:52 | MATX | control | other | done | 20 | +4% | -14% | -4% | -7% | 1 |
| 2026-11-15 07:52 | TSM | candidate | other | done | 20 | -2% | -17% | -19% | -18% | 2 |
| 2026-11-14 23:53 | PDFS | control | other | done | 20 | +2% | -20% | -18% | -9% | 0 |
| 2026-11-14 23:53 | PTA | control | other | done | 20 | +0% | -3% | -2% | -3% | 0 |
| 2026-11-14 23:53 | DXYZ | candidate | other | done | 20 | +6% | -19% | -10% | -8% | 0 |
| 2026-11-14 03:08 | WST | control | other | done | 20 | +1% | -14% | -6% | -12% | 0 |
| 2026-11-14 03:08 | WAB | control | other | done | 20 | -0% | -10% | -10% | -6% | 1 |
| 2026-11-14 03:08 | LHX | candidate | other | done | 20 | +3% | -7% | -5% | +2% | 1 |
| 2026-11-14 02:06 | DLR | control | other | done | 20 | -1% | -11% | -11% | -12% | 0 |
| 2026-11-14 02:06 | WMS | control | other | done | 20 | -0% | -12% | -12% | -8% | 0 |
| 2026-11-14 02:06 | WMT | candidate | other | done | 20 | +2% | -4% | +0% | -4% | 2 |
| 2026-11-14 01:03 | CCZ | control | other | done | 20 | +0% | -2% | +0% | -2% | 0 |
| 2026-11-14 01:03 | APH | control | other | done | 20 | +2% | -14% | -10% | -6% | 1 |
| 2026-11-14 01:03 | HSBC | candidate | other | done | 20 | +1% | -12% | -10% | -13% | 14 |
| 2026-11-14 00:36 | ALG | control | other | done | 20 | +0% | -10% | -10% | +5% | 0 |
| 2026-11-14 00:36 | NGG | control | other | done | 20 | +1% | -6% | -5% | -5% | 5 |
| 2026-11-14 00:36 | DHS | candidate | other | done | 20 | +0% | -6% | -5% | -7% | 0 |
| 2026-11-13 23:41 | VTMX | control | other | done | 20 | +1% | -10% | -8% | -6% | 1 |
| 2026-11-13 23:41 | LAUR | control | other | done | 20 | +2% | -11% | -8% | -5% | 0 |
| 2026-11-13 23:41 | NWS | candidate | other | done | 20 | +1% | -9% | -7% | -2% | 10 |
| 2026-11-13 22:10 | OMDA | control | other | done | 20 | +4% | -24% | -17% | -25% | 1 |
| 2026-11-13 22:10 | MCHB | control | other | done | 20 | +2% | -7% | -3% | -11% | 1 |
| 2026-11-13 22:10 | ATC | candidate | other | done | 20 | -7% | -14% | -20% | -27% | 0 |
| 2026-11-13 19:02 | BURL | control | other | done | 20 | +4% | -10% | +1% | -9% | 1 |
| 2026-11-13 19:02 | VSEC | control | other | done | 20 | +3% | -11% | -0% | +1% | 0 |
| 2026-11-13 19:02 | IWM | candidate | other | done | 20 | +1% | -8% | -5% | -5% | 0 |
| 2026-11-13 16:24 | ROLR | control | low_float_runner | done | 20 | +8% | -39% | -24% | -35% | 1 |
| 2026-11-13 16:24 | KLXE | control | other | done | 20 | +13% | -35% | -3% | -28% | 1 |
| 2026-11-13 16:24 | XLAB | candidate | other | done | 20 | +49% | -58% | -28% | +0% | 0 |
| 2026-11-13 15:04 | RMD | control | other | done | 20 | +2% | -6% | -2% | -2% | 1 |
| 2026-11-13 15:04 | VRSN | control | other | done | 20 | +1% | -6% | -3% | +3% | 0 |
| 2026-11-13 15:04 | TSLA | candidate | other | done | 20 | +3% | -15% | -4% | -11% | 0 |
| 2026-11-13 14:07 | WIA | control | other | done | 20 | -0% | -2% | -2% | -2% | 0 |
| 2026-11-13 14:07 | MFIC | control | other | done | 20 | +1% | -4% | -3% | -5% | 0 |
| 2026-11-13 14:07 | SMU | candidate | other | done | 20 | -1% | -64% | -40% | -71% | 0 |
| 2026-11-13 13:30 | ACXP | control | low_float_runner | done | 20 | +3% | -15% | -4% | -13% | 2 |
| 2026-11-13 13:30 | LGPS | control | other | done | 20 | +6% | -16% | -8% | -8% | 0 |
| 2026-11-13 13:30 | AIMD | candidate | other | done | 20 | +60% | -45% | +22% | -30% | 3 |
| 2026-11-13 13:15 | CB | control | other | done | 20 | +3% | -4% | -0% | -4% | 0 |
| 2026-11-13 13:15 | BKNG | control | other | done | 20 | +1% | -12% | -9% | -4% | 1 |
| 2026-11-13 13:15 | ARM | candidate | other | done | 20 | -0% | -28% | -12% | -22% | 1 |
| 2026-11-13 10:58 | SCCO | control | other | done | 20 | +0% | -22% | -15% | -14% | 0 |
| 2026-11-13 10:58 | TD | control | other | done | 20 | +0% | -9% | -7% | -12% | 0 |
| 2026-11-13 10:58 | CRWD | candidate | other | done | 20 | +9% | -24% | +3% | -2% | 2 |
| 2026-11-13 06:20 | BDX | control | other | done | 20 | +2% | -4% | -1% | -3% | 0 |
| 2026-11-13 06:20 | PFG | control | other | done | 20 | +1% | -9% | -5% | -21% | 0 |
| 2026-11-13 06:20 | MSTR | candidate | other | done | 20 | -1% | -38% | -24% | -47% | 2 |
| 2026-11-13 01:09 | AHCO | control | other | done | 20 | +2% | -16% | -8% | -7% | 0 |
| 2026-11-13 01:09 | ADEA | control | other | done | 20 | -0% | -24% | -13% | -3% | 0 |
| 2026-11-13 01:09 | SLS | candidate | other | done | 20 | +158% | -52% | +54% | +72% | 2 |
| 2026-11-13 00:27 | TD | control | other | done | 20 | +0% | -9% | -7% | -12% | 0 |
| 2026-11-13 00:27 | MS | control | other | done | 20 | +1% | -15% | -8% | -14% | 1 |
| 2026-11-13 00:27 | TTE | control | other | done | 20 | +1% | -8% | -4% | -9% | 0 |
| 2026-11-13 00:27 | C | control | other | done | 20 | +1% | -12% | -8% | -14% | 0 |
| 2026-11-13 00:27 | IBM | candidate | other | done | 20 | +1% | -10% | -9% | +12% | 1 |
| 2026-11-13 00:27 | NFLX | candidate | other | done | 20 | +2% | -12% | -7% | -2% | 0 |
| 2026-11-12 21:20 | MRK | control | other | done | 20 | +2% | -12% | -10% | -5% | 1 |
| 2026-11-12 21:20 | PG | control | other | done | 20 | +3% | -4% | -0% | +3% | 0 |
| 2026-11-12 21:20 | CSCO | candidate | other | done | 20 | -4% | -11% | -9% | +13% | 0 |
| 2026-11-12 20:54 | CACI | control | other | done | 20 | +2% | -10% | -5% | +12% | 0 |
| 2026-11-12 20:54 | AMP | control | other | done | 20 | +2% | -8% | -2% | -8% | 0 |
| 2026-11-12 20:54 | MSFT | candidate | other | done | 20 | +1% | -10% | -3% | -15% | 0 |
| 2026-11-12 20:43 | TDG | control | other | done | 20 | +3% | -11% | -2% | +5% | 0 |
| 2026-11-12 20:43 | FIX | control | other | done | 20 | +4% | -13% | +1% | -5% | 1 |
| 2026-11-12 20:43 | ASML | candidate | other | done | 20 | +3% | -19% | -7% | -16% | 0 |
| 2026-11-12 18:42 | DJCO | control | other | done | 20 | +3% | -25% | -12% | -24% | 0 |
| 2026-11-12 18:42 | NSC | control | other | done | 20 | +1% | -8% | -3% | -3% | 0 |
| 2026-11-12 18:42 | AMAT | candidate | other | done | 20 | +1% | -27% | -10% | -24% | 1 |
| 2026-11-12 18:15 | LIN | control | other | done | 20 | +1% | -6% | -3% | -3% | 1 |
| 2026-11-12 18:15 | WM | control | other | done | 20 | +2% | -5% | -1% | -0% | 0 |
| 2026-11-12 18:15 | GLD | candidate | other | done | 20 | +1% | -12% | -4% | -5% | 0 |
| 2026-11-12 17:47 | ELAN | control | other | done | 20 | +2% | -7% | -0% | +5% | 0 |
| 2026-11-12 17:47 | KT | control | other | done | 20 | +2% | -17% | -7% | -9% | 0 |
| 2026-11-12 17:47 | SMCI | candidate | other | done | 20 | +8% | -28% | -10% | -17% | 0 |
| 2026-11-12 17:34 | PMN | control | low_float_runner | done | 20 | +4% | -21% | -14% | -6% | 1 |
| 2026-11-12 17:34 | IMUX | control | low_float_runner | done | 20 | +2% | -14% | -5% | -89% | 1 |
| 2026-11-12 17:34 | TRT | candidate | low_float_runner | done | 20 | +4% | -37% | -18% | -24% | 0 |
| 2026-11-12 17:04 | AUID | control | other | done | 20 | +3% | -34% | -11% | +129% | 0 |
| 2026-11-12 17:04 | AIDX | control | other | done | 20 | +6% | -29% | -10% | -16% | 1 |
| 2026-11-12 17:04 | PARA | candidate | other | done | 20 | +41% | -87% | -44% | -81% | 0 |
| 2026-11-12 16:56 | PCOR | control | other | done | 20 | +1% | -9% | -2% | -1% | 1 |
| 2026-11-12 16:56 | BBIO | control | other | done | 20 | +1% | -8% | -3% | +11% | 1 |
| 2026-11-12 16:56 | CBRS | candidate | other | done | 20 | +19% | -33% | -7% | -1% | 1 |
| 2026-11-12 16:04 | CVM | control | low_float_runner | done | 20 | +71% | -46% | +10% | -9% | 1 |
| 2026-11-12 16:04 | NPT | control | low_float_runner | done | 20 | +10% | -13% | +10% | +11% | 0 |
| 2026-11-12 16:04 | PLCE | candidate | other | done | 20 | +28% | -86% | -48% | -80% | 3 |
| 2026-11-12 14:43 | REPL | control | other | done | 20 | +3% | -16% | -8% | +13% | 0 |
| 2026-11-12 14:43 | MUJ | control | other | done | 20 | +1% | -6% | -4% | -8% | 0 |
| 2026-11-12 14:43 | LUNR | candidate | other | done | 20 | +5% | -45% | -28% | -29% | 0 |
| 2026-11-12 05:40 | NNDM | control | other | done | 20 | +0% | -22% | -14% | -26% | 2 |
| 2026-11-12 05:40 | TII | control | other | done | 20 | +5% | -39% | -23% | -29% | 1 |
| 2026-11-12 05:40 | SLI | candidate | other | done | 20 | +1% | -36% | -21% | -32% | 2 |
| 2026-11-12 05:14 | RNR | control | other | done | 20 | +1% | -6% | -2% | -9% | 2 |
| 2026-11-12 05:14 | TLN | control | other | done | 20 | +4% | -17% | -4% | -5% | 1 |
| 2026-11-12 05:14 | AMD | candidate | other | done | 20 | +3% | -38% | -8% | -29% | 2 |
| 2026-11-12 03:27 | LXEH | control | low_float_runner | done | 20 | +10% | -17% | +10% | -15% | 0 |
| 2026-11-12 03:27 | JUNS | control | low_float_runner | done | 20 | +9% | -49% | -29% | -44% | 0 |
| 2026-11-12 03:27 | NXXT | candidate | low_float_runner | done | 20 | -2% | -66% | -51% | -44% | 1 |
| 2026-11-12 01:54 | UBSI | control | other | done | 20 | +0% | -5% | -2% | -12% | 0 |
| 2026-11-12 01:54 | GJS | control | other | done | 20 | +2% | -2% | +2% | -0% | 0 |
| 2026-11-12 01:54 | GME | candidate | other | done | 20 | +7% | -6% | +6% | +1% | 0 |
| 2026-11-12 01:02 | CAVA | control | other | done | 20 | +0% | -18% | -12% | +1% | 0 |
| 2026-11-12 01:02 | EXEL | control | other | done | 20 | +1% | -9% | -2% | -2% | 0 |
| 2026-11-12 01:02 | NBTB | control | other | done | 20 | +0% | -6% | -2% | -12% | 0 |
| 2026-11-12 01:02 | HYMC | control | other | done | 20 | -3% | -35% | -18% | -9% | 0 |
| 2026-11-12 01:02 | NYT | candidate | other | done | 20 | +4% | -9% | -0% | +3% | 0 |
| 2026-11-12 01:02 | OUST | candidate | other | done | 20 | +2% | -42% | -22% | -26% | 0 |
| 2026-11-11 15:26 | ISRG | control | other | done | 20 | +1% | -12% | -4% | -8% | 0 |
| 2026-11-11 15:26 | LAD | control | other | done | 20 | +5% | -10% | -3% | -6% | 0 |
| 2026-11-11 15:26 | MSFT | candidate | other | done | 20 | +3% | -11% | -3% | -12% | 0 |
| 2026-11-11 12:32 | BR | control | other | done | 20 | +2% | -8% | -2% | +2% | 0 |
| 2026-11-11 12:32 | PCAR | control | other | done | 20 | +4% | -7% | -0% | +6% | 0 |
| 2026-11-11 12:32 | NBIS | candidate | other | done | 20 | +4% | -53% | -31% | -35% | 2 |
| 2026-11-11 07:39 | MIAC | control | other | done | 20 | +0% | -0% | -0% | +0% | 0 |
| 2026-11-11 07:39 | FTRE | control | other | done | 20 | +1% | -15% | -8% | -3% | 0 |
| 2026-11-11 07:39 | NVDL | candidate | other | done | 20 | +8% | -53% | -17% | -46% | 0 |
| 2026-11-10 21:21 | FLYW | control | other | done | 20 | +1% | -8% | -5% | +4% | 0 |
| 2026-11-10 21:21 | BGC | control | other | done | 20 | +3% | -4% | +0% | +6% | 1 |
| 2026-11-10 21:21 | RGTI | candidate | other | done | 20 | +13% | -47% | -26% | -2% | 0 |
| 2026-11-10 20:00 | RYAN | control | other | done | 20 | +2% | -6% | +1% | +6% | 0 |
| 2026-11-10 20:00 | ROL | control | other | done | 20 | +3% | -7% | +2% | -1% | 0 |
| 2026-11-10 20:00 | CRWV | candidate | other | done | 20 | +31% | -40% | +5% | -5% | 1 |
| 2026-11-10 19:20 | ED | control | other | done | 20 | +3% | -5% | +2% | +1% | 2 |
| 2026-11-10 19:20 | DRI | control | other | done | 20 | +2% | -4% | +1% | +5% | 0 |
| 2026-11-10 19:20 | MSTR | candidate | other | done | 20 | +5% | -39% | -14% | -47% | 2 |
| 2026-11-10 17:08 | HLT | control | other | done | 20 | +1% | -7% | -0% | +0% | 0 |
| 2026-11-10 17:08 | CI | control | other | done | 20 | +1% | -12% | -0% | -11% | 0 |
| 2026-11-10 17:08 | GLD | candidate | other | done | 20 | +1% | -14% | -4% | -7% | 0 |
| 2026-11-10 16:24 | DOV | control | other | done | 20 | +1% | -10% | -3% | -2% | 0 |
| 2026-11-10 16:24 | XPO | control | other | done | 20 | +4% | -13% | +2% | +7% | 0 |
| 2026-11-10 16:24 | TTWO | candidate | other | done | 20 | +8% | -16% | -3% | +8% | 1 |
| 2026-11-10 15:44 | PH | control | other | done | 20 | +3% | -12% | -2% | -1% | 0 |
| 2026-11-10 15:44 | AMGN | control | other | done | 20 | +2% | -8% | -0% | +4% | 0 |
| 2026-11-10 15:44 | GEV | candidate | other | done | 20 | +9% | -20% | -1% | -5% | 0 |
| 2026-11-10 14:52 | ANT | candidate | unknown | no_price | 0 |  |  |  |  |  |
| 2026-11-09 23:23 | CSAI | control | low_float_runner | done | 20 | -10% | -77% | -35% | -81% | 1 |
| 2026-11-09 23:23 | RUBI | control | low_float_runner | done | 20 | -27% | -58% | -58% | -96% | 2 |
| 2026-11-09 23:23 | MSS | candidate | other | done | 20 | +5% | -36% | -21% | +12% | 1 |
| 2026-11-09 22:33 | COLB | control | other | done | 20 | +0% | -8% | -2% | -12% | 1 |
| 2026-11-09 22:33 | FHN | control | other | done | 20 | +1% | -9% | -1% | -10% | 0 |
| 2026-11-09 22:33 | ASTS | candidate | other | done | 20 | -1% | -39% | -23% | -27% | 3 |
| 2026-11-09 22:18 | TDG | control | other | done | 20 | +4% | -12% | -1% | -0% | 1 |
| 2026-11-09 22:18 | MPWR | control | other | done | 20 | +9% | -28% | -5% | -6% | 0 |
| 2026-11-09 22:18 | EZGO | control | low_float_runner | done | 20 | -4% | -27% | -16% | +231% | 0 |
| 2026-11-09 22:18 | GNPX | control | low_float_runner | done | 20 | +16% | -40% | -8% | -9% | 0 |
| 2026-11-09 22:18 | ASML | candidate | other | done | 20 | +3% | -21% | -8% | -13% | 0 |
| 2026-11-09 22:18 | IVF | candidate | low_float_runner | done | 20 | +21% | -42% | +4% | -45% | 1 |
| 2026-11-09 21:25 | PAY | control | other | done | 20 | +2% | -12% | +0% | +1% | 0 |
| 2026-11-09 21:25 | ASB | control | other | done | 20 | +1% | -7% | -1% | -11% | 0 |
| 2026-11-09 21:25 | XYZ | control | other | done | 20 | +1% | -22% | -6% | -12% | 0 |
| 2026-11-09 21:25 | FTS | control | other | done | 20 | +1% | -4% | +1% | +0% | 0 |
| 2026-11-09 21:25 | HIMS | candidate | other | done | 20 | +0% | -35% | -17% | -37% | 0 |
| 2026-11-09 21:25 | RKLB | candidate | other | done | 20 | +24% | -38% | +4% | +4% | 0 |
| 2026-11-09 21:11 | WPP | control | other | done | 20 | +1% | -10% | -1% | -0% | 0 |
| 2026-11-09 21:11 | MAT | control | other | done | 20 | +4% | -16% | -2% | -5% | 0 |
| 2026-11-09 21:11 | TTD | candidate | other | done | 20 | -13% | -19% | -21% | -19% | 0 |
| 2026-11-09 20:48 | AUBN | control | other | done | 20 | +2% | -12% | -1% | +4% | 1 |
| 2026-11-09 20:48 | RGS | control | other | done | 20 | +1% | -28% | -5% | -19% | 1 |
| 2026-11-09 20:48 | LBTYK | control | other | done | 20 | +10% | -10% | +9% | +12% | 1 |
| 2026-11-09 20:48 | CCU | control | other | done | 20 | +2% | -11% | -0% | -9% | 0 |
| 2026-11-09 20:48 | OMH | candidate | other | done | 20 | +169% | -97% | -86% | -93% | 1 |
| 2026-11-09 20:48 | ONDS | candidate | other | done | 20 | +2% | -39% | -14% | -32% | 2 |
| 2026-11-09 15:56 | AIT | control | other | done | 20 | +3% | -10% | +1% | -1% | 0 |
| 2026-11-09 15:56 | PVLA | control | other | done | 20 | +2% | -22% | -14% | -11% | 1 |
| 2026-11-09 15:56 | AVGO | candidate | other | done | 20 | +16% | -25% | +9% | -3% | 0 |
| 2026-11-09 15:04 | GXO | control | other | done | 20 | +1% | -10% | -4% | +3% | 1 |
| 2026-11-09 15:04 | BETA | control | other | done | 20 | +5% | -44% | -15% | -37% | 0 |
| 2026-11-09 15:04 | NNN | candidate | other | done | 20 | +2% | -5% | -0% | -2% | 0 |
| 2026-11-09 13:52 | MFC | control | other | done | 20 | +2% | -9% | +1% | -4% | 1 |
| 2026-11-09 13:52 | BUD | control | other | done | 20 | +3% | -9% | +1% | -5% | 0 |
| 2026-11-09 13:52 | CVS | candidate | other | done | 20 | +7% | -14% | +5% | -1% | 0 |
| 2026-11-09 11:01 | FLR | control | other | done | 20 | +11% | -17% | +5% | +9% | 0 |
| 2026-11-09 11:01 | FR | control | other | done | 20 | +3% | -5% | +3% | +3% | 0 |
| 2026-11-09 11:01 | NYT | candidate | other | done | 20 | +7% | -8% | +6% | +6% | 0 |
| 2026-11-09 00:16 | LCII | control | other | done | 20 | +4% | -6% | +0% | +5% | 4 |
| 2026-11-09 00:16 | PEN | control | other | done | 20 | +1% | -1% | +1% | +1% | 0 |
| 2026-11-09 00:16 | NVDA | candidate | other | done | 20 | -5% | -31% | -14% | -31% | 2 |
| 2026-11-07 11:05 | CPB | control | other | done | 20 | -0% | -6% | -2% | +3% | 1 |
| 2026-11-07 11:05 | RF | control | other | done | 20 | +3% | -9% | +2% | -7% | 0 |
| 2026-11-07 11:05 | GME | candidate | other | done | 20 | +6% | -5% | +3% | +3% | 0 |
| 2026-11-07 03:40 | EXE | control | other | done | 20 | +5% | -10% | +5% | -1% | 0 |
| 2026-11-07 03:40 | KDP | control | other | done | 20 | +5% | -11% | -1% | -5% | 1 |
| 2026-11-07 03:40 | RKLB | candidate | other | done | 20 | +27% | -38% | +15% | +2% | 1 |
| 2026-11-07 02:18 | TMCI | control | other | done | 20 | +32% | -31% | +28% | +4% | 0 |
| 2026-11-07 02:18 | RCKT | control | other | done | 20 | +8% | -25% | -4% | +2% | 1 |
| 2026-11-07 02:18 | SPCE | candidate | other | done | 20 | +7% | -68% | -33% | -56% | 2 |
| 2026-11-06 20:47 | TALO | control | other | done | 20 | +8% | -10% | +7% | -3% | 0 |
| 2026-11-06 20:47 | LBTYA | control | other | done | 20 | +9% | -9% | +8% | +7% | 1 |
| 2026-11-06 20:47 | LUNR | candidate | other | done | 20 | +40% | -45% | +25% | +0% | 1 |
| 2026-11-06 18:22 | CNTB | control | other | done | 20 | +12% | -31% | -7% | -6% | 1 |
| 2026-11-06 18:22 | TRX | control | other | done | 20 | +9% | -34% | -4% | -16% | 0 |
| 2026-11-06 18:22 | VIVK | candidate | other | done | 20 | +88% | -80% | -55% | -84% | 2 |
| 2026-11-06 18:13 | BSVN | control | other | done | 20 | +3% | -7% | +1% | -6% | 0 |
| 2026-11-06 18:13 | MGA | control | other | done | 20 | +1% | -8% | -1% | +3% | 1 |
| 2026-11-06 18:13 | ORCL | candidate | other | done | 20 | +15% | -24% | +12% | -14% | 0 |
| 2026-11-06 18:01 | ZLAB | control | other | done | 20 | +14% | -31% | +3% | -7% | 0 |
| 2026-11-06 18:01 | PFS | control | other | done | 20 | +3% | -9% | +0% | -9% | 0 |
| 2026-11-06 18:01 | GRND | candidate | other | done | 20 | +8% | -10% | +7% | +13% | 0 |
| 2026-11-06 16:54 | NXPI | control | other | done | 20 | +10% | -17% | +7% | +8% | 2 |
| 2026-11-06 16:54 | SPG | control | other | done | 20 | +4% | -6% | +3% | +2% | 0 |
| 2026-11-06 16:54 | WDC | candidate | other | done | 20 | +22% | -23% | +19% | +20% | 1 |
| 2026-11-06 15:46 | JBSS | control | other | done | 20 | +6% | -4% | +3% | +9% | 1 |
| 2026-11-06 15:46 | LBRX | control | other | done | 20 | +16% | -16% | +8% | +11% | 0 |
| 2026-11-06 15:46 | INOD | candidate | other | done | 20 | +14% | -32% | +2% | -12% | 0 |
| 2026-11-06 14:52 | EGO | control | other | done | 20 | +10% | -35% | -8% | -9% | 0 |
| 2026-11-06 14:52 | ALGM | control | other | done | 20 | +15% | -23% | +12% | +8% | 0 |
| 2026-11-06 14:52 | DKNG | candidate | other | done | 20 | +16% | -22% | +12% | +3% | 0 |
| 2026-11-06 09:05 | CCAP | control | other | done | 20 | +10% | -6% | +7% | +2% | 2 |
| 2026-11-06 09:05 | DCH | control | other | done | 20 | +8% | -23% | +3% | -7% | 1 |
| 2026-11-06 09:05 | KORU | candidate | other | done | 20 | +25% | -51% | +13% | +6% | 0 |
| 2026-11-06 07:56 | KBR | control | other | done | 20 | +4% | -21% | -7% | -1% | 3 |
| 2026-11-06 07:56 | WHD | control | other | done | 20 | +14% | -10% | +12% | +14% | 0 |
| 2026-11-06 07:56 | ESTA | control | other | done | 20 | +11% | -9% | +7% | +9% | 0 |
| 2026-11-06 07:56 | WFG | control | other | done | 20 | +1% | -11% | -5% | -1% | 0 |
| 2026-11-06 07:56 | ASTS | candidate | other | done | 20 | +24% | -41% | +12% | -9% | 5 |
| 2026-11-06 07:56 | TQQQ | candidate | other | done | 20 | +21% | -36% | +17% | -3% | 0 |
| 2026-11-06 04:28 | GP | control | other | done | 20 | +137% | -45% | +98% | +147% | 1 |
| 2026-11-06 04:28 | AIRE | control | other | done | 20 | +9% | -25% | -3% | +25% | 2 |
| 2026-11-06 04:28 | LABT | candidate | other | done | 20 | -4% | -61% | -30% | -69% | 2 |
| 2026-11-06 03:36 | KRC | control | other | done | 20 | +2% | -7% | -1% | -6% | 0 |
| 2026-11-06 03:36 | AROC | control | other | done | 20 | +10% | -14% | +2% | +7% | 1 |
| 2026-11-06 03:36 | UVXY | candidate | other | done | 20 | +0% | -29% | -25% | -14% | 0 |
| 2026-11-06 02:44 | TDG | control | other | done | 20 | +6% | -12% | +1% | +2% | 1 |
| 2026-11-06 02:44 | CSL | control | other | done | 20 | +6% | -6% | +4% | +11% | 0 |
| 2026-11-06 02:44 | QQQ | candidate | other | done | 20 | +7% | -13% | +6% | +0% | 0 |
| 2026-11-06 00:59 | FRHC | control | other | done | 20 | +4% | -28% | -11% | -27% | 0 |
| 2026-11-06 00:59 | THO | control | other | done | 20 | +1% | -10% | -6% | -10% | 0 |
| 2026-11-06 00:59 | WST | control | other | done | 20 | +8% | -11% | +7% | -5% | 0 |
| 2026-11-06 00:59 | CVCO | control | other | done | 20 | +6% | -10% | -0% | +9% | 0 |
| 2026-11-06 00:59 | EWY | candidate | other | done | 20 | +13% | -19% | +9% | +11% | 0 |
| 2026-11-06 00:59 | SPY | candidate | other | done | 20 | +4% | -10% | +3% | -1% | 0 |
| 2026-11-05 23:26 | DTE | control | other | done | 20 | +4% | -4% | +3% | +2% | 2 |
| 2026-11-05 23:26 | DVA | control | other | done | 20 | -1% | -21% | -11% | -15% | 0 |
| 2026-11-05 23:26 | SGOV | candidate | other | done | 20 | +0% | +0% | +0% | +0% | 0 |
| 2026-11-05 23:10 | TEL | control | other | done | 20 | +9% | -11% | +6% | +5% | 0 |
| 2026-11-05 23:10 | AZN | control | other | done | 20 | +2% | -8% | -1% | +1% | 4 |
| 2026-11-05 23:10 | VTI | candidate | other | done | 20 | +5% | -10% | +4% | +0% | 0 |
| 2026-11-05 22:33 | BX | control | other | done | 20 | +5% | -12% | -0% | +2% | 0 |
| 2026-11-05 22:33 | SNOW | control | other | done | 20 | +16% | -19% | +12% | +10% | 0 |
| 2026-11-05 22:33 | HBM | control | other | done | 20 | +12% | -31% | +5% | -4% | 2 |
| 2026-11-05 22:33 | HRB | control | other | done | 20 | -2% | -15% | -8% | -11% | 2 |
| 2026-11-05 22:33 | ABNB | candidate | other | done | 20 | +6% | -15% | -3% | -3% | 0 |
| 2026-11-05 22:33 | IONQ | candidate | other | done | 20 | +33% | -44% | +13% | +14% | 1 |
| 2026-11-05 22:19 | ROP | control | other | done | 20 | -1% | -6% | -3% | +0% | 0 |
| 2026-11-05 22:19 | NEU | control | other | done | 20 | +2% | -2% | +1% | +2% | 0 |
| 2026-11-05 22:19 | VOO | candidate | other | done | 20 | +4% | -10% | +4% | -0% | 0 |
| 2026-11-05 22:06 | ANT | candidate | unknown | no_price | 0 |  |  |  |  |  |
| 2026-11-05 21:12 | MCO | control | other | done | 20 | +1% | -10% | -2% | -5% | 1 |
| 2026-11-05 21:12 | NOC | control | other | done | 20 | +7% | -5% | +5% | +12% | 0 |
| 2026-11-05 21:12 | SNDK | candidate | other | done | 20 | +25% | -47% | +16% | +1% | 1 |
| 2026-11-05 20:49 | MCFT | control | other | done | 20 | +11% | -13% | +2% | +4% | 1 |
| 2026-11-05 20:49 | CPRI | control | other | done | 20 | +3% | -16% | -1% | -15% | 1 |
| 2026-11-05 20:49 | ROPE | candidate | other | done | 20 | +2% | -5% | +2% | +0% | 0 |
| 2026-11-05 19:19 | TGLS | control | other | done | 20 | +8% | -6% | +7% | +27% | 1 |
| 2026-11-05 19:19 | OPCH | control | other | done | 20 | +1% | -1% | +0% | -0% | 0 |
| 2026-11-05 19:19 | SQQQ | candidate | other | done | 20 | +3% | -20% | -16% | -14% | 0 |
| 2026-11-05 17:29 | BWLP | control | other | done | 20 | +5% | -10% | +0% | +7% | 2 |
| 2026-11-05 17:29 | AMTM | control | other | done | 20 | +10% | -13% | +7% | +18% | 0 |
| 2026-11-05 17:29 | APLD | candidate | other | done | 20 | +33% | -42% | +28% | +15% | 1 |
| 2026-11-05 16:25 | ADI | control | other | done | 20 | +9% | -27% | +8% | -4% | 0 |
| 2026-11-05 16:25 | ADP | control | other | done | 20 | +1% | -5% | -0% | +3% | 1 |
| 2026-11-05 16:25 | OPFI | control | other | done | 20 | +7% | -15% | -1% | -2% | 1 |
| 2026-11-05 16:25 | NPKI | control | other | done | 20 | +6% | -14% | +6% | +2% | 0 |
| 2026-11-05 16:25 | CRWD | candidate | other | done | 20 | +8% | -18% | +4% | +23% | 0 |
| 2026-11-05 16:25 | DNUT | candidate | other | done | 20 | +9% | -36% | -18% | -30% | 1 |
| 2026-11-05 15:05 | SMTC | control | other | done | 20 | +33% | -40% | +29% | +16% | 0 |
| 2026-11-05 15:05 | RH | control | other | done | 20 | +6% | -26% | -3% | -29% | 0 |
| 2026-11-05 15:05 | NVDA | candidate | other | done | 20 | +4% | -26% | -8% | -20% | 2 |
| 2026-11-05 13:17 | XNCR | control | other | done | 20 | +14% | -18% | +12% | +15% | 0 |
| 2026-11-05 13:17 | CLDX | control | other | done | 20 | +6% | -16% | +1% | +2% | 1 |
| 2026-11-05 13:17 | OKLO | candidate | other | done | 20 | +29% | -29% | +20% | +6% | 1 |
| 2026-11-05 09:54 | CCK | control | other | done | 20 | +1% | -8% | -2% | -1% | 0 |
| 2026-11-05 09:54 | AGO | control | other | done | 20 | +3% | -3% | +2% | -2% | 2 |
| 2026-11-05 09:54 | WMT | candidate | other | done | 20 | +2% | -7% | -3% | -3% | 1 |
| 2026-11-05 08:22 | OVV | control | other | done | 20 | +5% | -8% | +3% | +1% | 0 |
| 2026-11-05 08:22 | CMS | control | other | done | 20 | +2% | -6% | -2% | -0% | 1 |
| 2026-11-05 08:22 | IBKR | candidate | other | done | 20 | +7% | -16% | +6% | -1% | 0 |
| 2026-11-05 07:30 | BAP | control | other | done | 20 | +4% | -11% | +3% | -2% | 2 |
| 2026-11-05 07:30 | VRSN | control | other | done | 20 | +2% | -8% | -1% | +3% | 0 |
| 2026-11-05 07:30 | TTWO | candidate | other | done | 20 | +13% | -16% | +10% | +9% | 1 |
| 2026-11-05 04:50 | URGN | control | other | done | 20 | -1% | -18% | -9% | +4% | 0 |
| 2026-11-05 04:50 | RCKY | control | other | done | 20 | +1% | -10% | -3% | -7% | 0 |
| 2026-11-05 04:50 | SOXS | candidate | other | done | 20 | +34% | -49% | -26% | -36% | 0 |
| 2026-11-05 03:15 | CCNE | control | other | done | 20 | +3% | -11% | -3% | -12% | 1 |
| 2026-11-05 03:15 | KALU | control | other | done | 20 | +3% | -22% | +3% | -7% | 0 |
| 2026-11-05 03:15 | SOXL | candidate | other | done | 20 | +9% | -65% | +3% | -26% | 0 |
| 2026-11-05 01:08 | APPF | control | other | done | 20 | +2% | -16% | -5% | -11% | 0 |
| 2026-11-05 01:08 | FNV | control | other | done | 20 | +10% | -16% | +3% | +8% | 2 |
| 2026-11-05 01:08 | SOXX | candidate | other | done | 20 | +7% | -25% | +5% | -1% | 0 |
| 2026-11-05 00:45 | UI | control | other | done | 20 | +25% | -18% | +21% | +34% | 1 |
| 2026-11-05 00:45 | ARGX | control | other | done | 20 | +5% | -6% | +5% | +28% | 2 |
| 2026-11-05 00:45 | GEV | candidate | other | done | 20 | +2% | -20% | -2% | +2% | 0 |
| 2026-11-04 22:27 | PCVX | control | other | done | 20 | +5% | -20% | +4% | -20% | 0 |
| 2026-11-04 22:27 | SPNT | control | other | done | 20 | +6% | -8% | +5% | +2% | 1 |
| 2026-11-04 22:27 | BROS | candidate | other | done | 20 | +5% | -12% | -3% | +1% | 1 |
| 2026-11-04 21:19 | KEYS | control | other | done | 20 | +10% | -19% | +8% | +7% | 0 |
| 2026-11-04 21:19 | ROK | control | other | done | 20 | -7% | -13% | -8% | -8% | 1 |
| 2026-11-04 21:19 | MET | control | other | done | 20 | +4% | -9% | +0% | -3% | 3 |
| 2026-11-04 21:19 | LNG | control | other | done | 20 | +4% | -4% | +4% | +11% | 2 |
| 2026-11-04 21:19 | APP | candidate | other | done | 20 | +31% | -16% | +28% | +27% | 0 |
| 2026-11-04 21:19 | COHR | candidate | other | done | 20 | +24% | -29% | +19% | +36% | 0 |
| 2026-11-04 21:07 | RLJ | control | other | done | 20 | +5% | -8% | +4% | +2% | 1 |
| 2026-11-04 21:07 | BCX | control | other | done | 20 | +3% | -15% | +1% | -5% | 0 |
| 2026-11-04 21:07 | UUUU | candidate | other | done | 20 | +1% | -33% | -5% | -13% | 2 |
| 2026-11-04 20:01 | NEM | control | other | done | 20 | +9% | -26% | +3% | -7% | 0 |
| 2026-11-04 20:01 | PSX | control | other | done | 20 | +6% | -11% | -2% | -1% | 0 |
| 2026-11-04 20:01 | ARM | candidate | other | done | 20 | +10% | -22% | -5% | -9% | 2 |
| 2026-11-04 19:48 | ELV | control | other | done | 20 | +3% | -15% | -1% | -12% | 1 |
| 2026-11-04 19:48 | PH | control | other | done | 20 | +6% | -8% | +5% | +4% | 1 |
| 2026-11-04 19:48 | MU | candidate | other | done | 20 | +6% | -24% | -10% | -10% | 1 |
| 2026-11-04 19:21 | RY | control | other | done | 20 | +1% | -12% | -3% | -10% | 2 |
| 2026-11-04 19:21 | PSX | control | other | done | 20 | +6% | -11% | -2% | -1% | 0 |
| 2026-11-04 19:21 | MCD | candidate | other | done | 20 | +2% | -6% | +1% | -0% | 0 |
| 2026-11-04 18:32 | RVTY | control | other | done | 20 | +4% | -12% | -1% | -3% | 1 |
| 2026-11-04 18:32 | EXEL | control | other | done | 20 | +2% | -11% | -3% | -7% | 0 |
| 2026-11-04 18:32 | TDW | control | other | done | 20 | +6% | -12% | +1% | +10% | 2 |
| 2026-11-04 18:32 | PFBC | control | other | done | 20 | +2% | -8% | -4% | -11% | 0 |
| 2026-11-04 18:32 | NBIS | candidate | other | done | 20 | +8% | -34% | -5% | -28% | 2 |
| 2026-11-04 18:32 | USO | candidate | other | done | 20 | +6% | -13% | -3% | -0% | 0 |
| 2026-11-04 18:08 | EMA | control | other | done | 20 | +2% | -5% | -0% | +2% | 1 |
| 2026-11-04 18:08 | WES | control | other | done | 20 | +4% | -11% | -3% | +2% | 1 |
| 2026-11-04 18:08 | DRS | control | other | done | 20 | +9% | -17% | +2% | -1% | 0 |
| 2026-11-04 18:08 | SHC | control | other | done | 20 | +2% | -6% | -2% | +1% | 0 |
| 2026-11-04 18:08 | AZN | control | other | done | 20 | +2% | -10% | -1% | -1% | 4 |
| 2026-11-04 18:08 | LOW | control | other | done | 20 | +3% | -10% | +2% | +4% | 0 |
| 2026-11-04 18:08 | CRWV | candidate | other | done | 20 | +8% | -23% | -0% | +7% | 1 |
| 2026-11-04 18:08 | IREN | candidate | other | done | 20 | +8% | -37% | -10% | -26% | 1 |
| 2026-11-04 18:08 | QCOM | candidate | other | done | 20 | +5% | -15% | +3% | -1% | 2 |
| 2026-11-04 15:47 | IPAR | control | other | done | 20 | +11% | -6% | +9% | +12% | 1 |
| 2026-11-04 15:47 | MCY | control | other | done | 20 | +4% | -16% | -10% | -14% | 0 |
| 2026-11-04 15:47 | SRE | control | other | done | 20 | +3% | -8% | -4% | -2% | 2 |
| 2026-11-04 15:47 | BR | control | other | done | 20 | +1% | -7% | -0% | -6% | 2 |
| 2026-11-04 15:47 | DUOL | candidate | other | done | 20 | +5% | -13% | -7% | -10% | 0 |
| 2026-11-04 15:47 | VST | candidate | other | done | 20 | +13% | -15% | +10% | +12% | 4 |
| 2026-11-04 15:35 | NEE | control | other | done | 20 | +3% | -8% | -1% | +0% | 1 |
| 2026-11-04 15:35 | CCZ | control | other | done | 20 | +0% | -2% | -2% | +1% | 0 |
| 2026-11-04 15:35 | UBER | candidate | other | done | 20 | +1% | -8% | -2% | -8% | 0 |
| 2026-11-04 14:40 | ALMS | control | other | done | 20 | +1% | -35% | -4% | -27% | 1 |
| 2026-11-04 14:40 | AMBP | control | other | done | 20 | +3% | -11% | +0% | -3% | 0 |
| 2026-11-04 14:40 | DJT | candidate | other | done | 20 | +5% | -32% | -19% | -12% | 1 |
| 2026-11-04 14:27 | ESLT | control | other | done | 20 | -2% | -12% | -2% | -5% | 2 |
| 2026-11-04 14:27 | MSGK | control | other | done | 20 | +5% | -10% | +1% | +3% | 1 |
| 2026-11-04 14:27 | TSLA | candidate | other | done | 20 | +3% | -14% | -0% | +12% | 0 |
| 2026-11-04 13:44 | UK | control | low_float_runner | done | 20 | +3% | -34% | -8% | -49% | 1 |
| 2026-11-04 13:44 | IPW | control | low_float_runner | done | 20 | +15% | -37% | +1% | -10% | 1 |
| 2026-11-04 13:44 | PBF | control | other | done | 20 | -1% | -20% | -15% | -22% | 0 |
| 2026-11-04 13:44 | PIPR | control | other | done | 20 | +8% | -13% | +1% | -5% | 0 |
| 2026-11-04 13:44 | PARA | candidate | low_float_runner | done | 20 | -68% | -84% | -93% | -98% | 1 |
| 2026-11-04 13:44 | TLT | candidate | other | done | 20 | +1% | -4% | -1% | -2% | 0 |
| 2026-11-04 13:20 | JCI | control | other | done | 20 | +1% | -12% | -4% | -2% | 0 |
| 2026-11-04 13:20 | PSX | control | other | done | 20 | -0% | -11% | -8% | -7% | 0 |
| 2026-11-04 13:20 | MRNA | candidate | other | done | 20 | +20% | -32% | +7% | +8% | 3 |
| 2026-11-04 12:50 | NHP | control | other | done | 20 | +5% | -12% | +2% | +0% | 4 |
| 2026-11-04 12:50 | NKTR | control | other | done | 20 | +4% | -12% | +0% | -8% | 2 |
| 2026-11-04 12:50 | DXYZ | candidate | other | done | 20 | +4% | -18% | -1% | -3% | 0 |
| 2026-11-04 07:16 | NTAP | control | other | done | 20 | -0% | -13% | -9% | -14% | 0 |
| 2026-11-04 07:16 | CHRW | control | other | done | 20 | +4% | -10% | -3% | +8% | 1 |
| 2026-11-04 07:16 | FSLR | candidate | other | done | 20 | +13% | -30% | -5% | -20% | 0 |
| 2026-11-04 05:49 | ACLS | control | other | done | 20 | +13% | -19% | +10% | +8% | 1 |
| 2026-11-04 05:49 | EPAM | control | other | done | 20 | +24% | -11% | +20% | +21% | 2 |
| 2026-11-04 05:49 | SPCX | candidate | other | done | 20 | +4% | -15% | +3% | +1% | 1 |
| 2026-11-04 01:25 | PRK | control | other | done | 20 | +5% | -9% | +2% | -3% | 0 |
| 2026-11-04 01:25 | AAMI | control | other | done | 20 | +12% | -19% | +11% | +0% | 0 |
| 2026-11-04 01:25 | SGOV | candidate | other | done | 20 | +0% | -0% | +0% | -0% | 0 |
| 2026-11-03 23:11 | WB | control | other | done | 20 | +5% | -20% | +1% | -21% | 1 |
| 2026-11-03 23:11 | CSQR | control | other | done | 20 | +28% | -24% | +23% | +16% | 1 |
| 2026-11-03 23:11 | NVTS | candidate | other | done | 20 | +7% | -38% | +3% | -10% | 0 |
| 2026-11-03 22:03 | ASBP | control | low_float_runner | done | 20 | +20% | -19% | +17% | +13% | 0 |
| 2026-11-03 22:03 | KARD | control | other | done | 20 | +16% | -31% | +6% | -11% | 2 |
| 2026-11-03 22:03 | DAMD | candidate | other | done | 20 | +58% | -60% | -13% | -10% | 0 |
| 2026-11-03 21:29 | DRI | control | other | done | 20 | +7% | -4% | +4% | +12% | 0 |
| 2026-11-03 21:29 | HONA | control | other | done | 20 | +7% | -11% | +6% | +6% | 1 |
| 2026-11-03 21:29 | MLCO | control | other | done | 20 | +15% | -15% | +8% | -2% | 1 |
| 2026-11-03 21:29 | NUVB | control | other | done | 20 | +3% | -23% | -10% | +5% | 1 |
| 2026-11-03 21:29 | COF | control | other | done | 20 | +3% | -15% | -6% | -12% | 2 |
| 2026-11-03 21:29 | AZN | control | other | done | 20 | +5% | -10% | +2% | +1% | 4 |
| 2026-11-03 21:29 | ALAB | candidate | other | done | 20 | +1% | -24% | -7% | -10% | 1 |
| 2026-11-03 21:29 | AMC | candidate | other | done | 20 | +15% | -27% | +5% | -9% | 1 |
| 2026-11-03 21:29 | ANET | candidate | other | done | 20 | +5% | -14% | +1% | +9% | 0 |
| 2026-11-03 18:57 | WPM | control | other | done | 20 | +23% | -25% | +22% | +10% | 2 |
| 2026-11-03 18:57 | ED | control | other | done | 20 | +5% | -5% | +1% | +0% | 2 |
| 2026-11-03 18:57 | DDOG | candidate | other | done | 20 | +1% | -27% | -18% | -16% | 1 |
| 2026-11-03 17:35 | APPF | control | other | done | 20 | +7% | -16% | +2% | -9% | 0 |
| 2026-11-03 17:35 | PEN | control | other | done | 20 | +1% | -2% | +0% | +0% | 0 |
| 2026-11-03 17:35 | TSM | candidate | other | done | 20 | +1% | -14% | -4% | -7% | 4 |
| 2026-11-03 15:08 | PATK | control | other | done | 20 | +6% | -10% | +1% | +5% | 0 |
| 2026-11-03 15:08 | TRMK | control | other | done | 20 | +4% | -6% | +0% | -3% | 1 |
| 2026-11-03 15:08 | AEHR | candidate | other | done | 20 | +6% | -29% | -4% | -13% | 0 |
| 2026-11-03 14:58 | ZGN | control | other | done | 20 | +7% | -13% | +3% | -2% | 0 |
| 2026-11-03 14:58 | LAZ | control | other | done | 20 | +7% | -10% | +2% | -2% | 1 |
| 2026-11-03 14:58 | OKLO | candidate | other | done | 20 | +15% | -29% | +12% | -4% | 0 |
| 2026-11-03 08:03 | BIPC | control | other | expired | 14 | +5% |  | +4% |  | 3 |
| 2026-11-03 08:03 | PRMB | control | other | done | 20 | +17% | -11% | +17% | +11% | 2 |
| 2026-11-03 08:03 | IREN | candidate | other | done | 20 | +10% | -38% | -5% | -30% | 1 |
| 2026-11-03 07:23 | ATAT | control | other | done | 20 | +7% | -5% | +5% | +20% | 1 |
| 2026-11-03 07:23 | AAUC | control | other | done | 20 | +23% | -26% | +21% | +6% | 3 |
| 2026-11-03 07:23 | APLD | candidate | other | done | 20 | +10% | -27% | +2% | -7% | 1 |
| 2026-11-03 00:57 | IMAX | control | other | done | 20 | +8% | -15% | -2% | -7% | 1 |
| 2026-11-03 00:57 | AIR | control | other | done | 20 | +12% | -14% | +10% | +7% | 0 |
| 2026-11-03 00:57 | AAOI | candidate | other | done | 20 | +5% | -36% | -18% | -31% | 3 |
| 2026-11-02 21:58 | GKOS | control | other | done | 20 | +7% | -14% | +0% | +11% | 1 |
| 2026-11-02 21:58 | KEYS | control | other | done | 20 | +6% | -17% | -2% | +2% | 0 |
| 2026-11-02 21:58 | AMD | candidate | other | done | 20 | +10% | -19% | +8% | -1% | 2 |
| 2026-11-02 21:45 | BLCO | control | other | done | 20 | +5% | -8% | +5% | +0% | 0 |
| 2026-11-02 21:45 | EGO | control | other | done | 20 | +17% | -35% | +16% | -8% | 0 |
| 2026-11-02 21:45 | ASTS | candidate | other | done | 20 | +7% | -36% | +0% | -20% | 3 |
| 2026-11-02 21:29 | VGZ | control | other | done | 20 | +15% | -22% | +14% | -4% | 2 |
| 2026-11-02 21:29 | TBLA | control | other | done | 20 | +1% | -45% | -37% | -38% | 2 |
| 2026-11-02 21:29 | HTZ | candidate | other | done | 20 | +18% | -45% | -17% | -41% | 1 |
| 2026-11-02 21:16 | ROP | control | other | done | 20 | +6% | -9% | -2% | +1% | 0 |
| 2026-11-02 21:16 | HLT | control | other | done | 20 | +5% | -6% | +3% | +2% | 0 |
| 2026-11-02 21:16 | LITE | candidate | other | done | 20 | +4% | -30% | -14% | -16% | 0 |
| 2026-11-02 21:05 | DHR | control | other | done | 20 | +5% | -6% | +3% | -1% | 0 |
| 2026-11-02 21:05 | SHEL | control | other | done | 20 | +0% | -8% | -6% | -7% | 1 |
| 2026-11-02 21:05 | MRVL | candidate | other | done | 20 | +3% | -25% | -10% | -11% | 1 |
| 2026-11-02 20:10 | IT | control | other | done | 20 | +1% | -22% | -19% | -22% | 1 |
| 2026-11-02 20:10 | SHW | control | other | done | 20 | +5% | -9% | -2% | +2% | 0 |
| 2026-11-02 20:10 | MRX | control | other | done | 20 | +8% | -10% | +1% | -3% | 1 |
| 2026-11-02 20:10 | EBAY | control | other | done | 20 | +5% | -8% | +0% | -10% | 0 |
| 2026-11-02 20:10 | AAPL | candidate | other | done | 20 | +5% | -5% | +1% | +4% | 2 |
| 2026-11-02 20:10 | WMT | candidate | other | done | 20 | +4% | -7% | -1% | +2% | 0 |
| 2026-11-02 19:43 | TT | control | other | done | 20 | +3% | -8% | -2% | +0% | 0 |
| 2026-11-02 19:43 | CVCO | control | other | done | 20 | +5% | -11% | -3% | +7% | 0 |
| 2026-11-02 19:43 | MU | candidate | other | done | 20 | +7% | -27% | -18% | -18% | 1 |
| 2026-11-02 18:46 | FE | control | other | done | 20 | +1% | -4% | -2% | -1% | 0 |
| 2026-11-02 18:46 | KEY | control | other | done | 20 | +3% | -10% | -3% | -5% | 1 |
| 2026-11-02 18:46 | SMCI | candidate | other | done | 20 | +7% | -26% | -8% | -24% | 1 |
| 2026-11-02 17:39 | RNW | control | other | done | 20 | +1% | -1% | +1% | +1% | 1 |
| 2026-11-02 17:39 | XXI | control | other | done | 20 | +12% | -29% | +0% | -23% | 1 |
| 2026-11-02 17:39 | SOUN | candidate | other | done | 20 | +3% | -34% | -4% | -34% | 2 |
| 2026-11-02 15:08 | ACGL | control | other | done | 20 | +6% | -7% | +0% | +2% | 1 |
| 2026-11-02 15:08 | NDAQ | control | other | done | 20 | +3% | -7% | -1% | +2% | 0 |
| 2026-11-02 15:08 | RKLB | candidate | other | done | 20 | +2% | -21% | -2% | +0% | 1 |
| 2026-11-02 13:09 | MKSI | control | other | done | 20 | +3% | -19% | -7% | -4% | 1 |
| 2026-11-02 13:09 | IT | control | other | done | 20 | +4% | -22% | -17% | -20% | 1 |
| 2026-11-02 13:09 | PLTR | candidate | other | done | 20 | +1% | -19% | -14% | -10% | 1 |
| 2026-11-02 07:17 | FPF | control | other | done | 20 | +2% | -4% | +1% | +1% | 0 |
| 2026-11-02 07:17 | VNO | control | other | done | 20 | +6% | -10% | +4% | +1% | 1 |
| 2026-11-02 07:17 | ATC | candidate | other | done | 20 | +4% | -28% | -6% | -29% | 0 |
| 2026-11-01 19:38 | AR | control | other | done | 20 | -0% | -15% | -14% | -11% | 0 |
| 2026-11-01 19:38 | TGTX | control | other | done | 20 | +3% | -14% | -3% | +11% | 1 |
| 2026-11-01 19:38 | NNN | candidate | other | done | 20 | +3% | -6% | +0% | +1% | 1 |
| 2026-10-31 21:03 | ROC | control | low_float_runner | done | 20 | +10% | -16% | -4% | +8% | 2 |
| 2026-10-31 21:03 | CLPR | control | low_float_runner | done | 20 | +8% | -14% | +1% | -7% | 2 |
| 2026-10-31 21:03 | MSOS | candidate | other | done | 20 | +21% | -26% | +7% | -13% | 0 |
| 2026-10-31 02:57 | CIA | control | other | done | 20 | +17% | -27% | +14% | -10% | 1 |
| 2026-10-31 02:57 | TDUP | control | other | done | 20 | +10% | -46% | -38% | -23% | 1 |
| 2026-10-31 02:57 | INO | candidate | other | done | 20 | +5% | -51% | -41% | -19% | 4 |
| 2026-10-31 00:58 | DHR | control | other | done | 20 | +2% | -6% | -1% | -2% | 0 |
| 2026-10-31 00:58 | NTRA | control | other | done | 20 | +1% | -31% | -25% | -23% | 1 |
| 2026-10-31 00:58 | GLD | candidate | other | done | 20 | +6% | -12% | +5% | -7% | 0 |
| 2026-10-31 00:51 | FIZZ | control | other | done | 20 | +9% | -7% | +5% | +5% | 0 |
| 2026-10-31 00:51 | DOX | control | other | done | 20 | +3% | -38% | -33% | -31% | 1 |
| 2026-10-31 00:51 | AAOI | candidate | other | done | 20 | +3% | -37% | -28% | -39% | 3 |
| 2026-10-31 00:21 | BNY | control | other | done | 20 | +5% | -7% | +0% | +1% | 0 |
| 2026-10-31 00:21 | CM | control | other | done | 20 | +4% | -13% | -1% | -11% | 2 |
| 2026-10-31 00:21 | QCOM | candidate | other | done | 20 | +5% | -15% | +0% | +3% | 1 |
| 2026-10-30 22:07 | AUGO | control | other | done | 20 | +18% | -28% | +18% | +2% | 4 |
| 2026-10-30 22:07 | INSP | control | other | done | 20 | +2% | -15% | -6% | -21% | 1 |
| 2026-10-30 22:07 | TLT | candidate | other | done | 20 | +1% | -4% | +0% | -0% | 0 |
| 2026-10-30 19:57 | RBA | control | other | done | 20 | +7% | -5% | +6% | +9% | 1 |
| 2026-10-30 19:57 | SOBO | control | other | done | 20 | +1% | -14% | -12% | -6% | 3 |
| 2026-10-30 19:57 | SOXL | candidate | other | done | 20 | +17% | -52% | -43% | -49% | 0 |
| 2026-10-30 19:04 | RS | control | other | done | 20 | +5% | -9% | -4% | -2% | 0 |
| 2026-10-30 19:04 | AGX | control | other | done | 20 | +5% | -29% | -24% | -14% | 0 |
| 2026-10-30 19:04 | SOXX | candidate | other | done | 20 | +5% | -19% | -14% | -13% | 0 |
| 2026-10-30 18:26 | TBBB | control | other | done | 20 | +18% | -2% | +15% | +20% | 1 |
| 2026-10-30 18:26 | AD | control | other | done | 20 | +5% | -25% | -4% | -13% | 1 |
| 2026-10-30 18:26 | TQQQ | candidate | other | done | 20 | +7% | -24% | -17% | -19% | 0 |
| 2026-10-30 17:43 | MAIN | control | other | done | 20 | +5% | -6% | +2% | +5% | 2 |
| 2026-10-30 17:43 | OMCL | control | other | done | 20 | +8% | -18% | +3% | -4% | 0 |
| 2026-10-30 17:43 | INTL | candidate | other | done | 20 | +2% | -6% | -2% | -4% | 0 |
| 2026-10-30 17:00 | STT | control | other | done | 20 | +4% | -8% | -2% | -3% | 0 |
| 2026-10-30 17:00 | STLD | control | other | done | 20 | +4% | -15% | -11% | -11% | 1 |
| 2026-10-30 17:00 | RIO | control | other | done | 20 | +5% | -13% | +1% | -7% | 1 |
| 2026-10-30 17:00 | MET | control | other | done | 20 | +6% | -9% | -0% | +1% | 2 |
| 2026-10-30 17:00 | RACE | control | other | done | 20 | +10% | -8% | +7% | +5% | 4 |
| 2026-10-30 17:00 | VMI | control | other | done | 20 | +4% | -10% | -6% | -1% | 0 |
| 2026-10-30 17:00 | APP | candidate | other | done | 20 | +56% | -4% | +52% | +71% | 1 |
| 2026-10-30 17:00 | SBUX | candidate | other | done | 20 | +8% | -8% | +3% | +6% | 0 |
| 2026-10-30 17:00 | SPY | candidate | other | done | 20 | +2% | -6% | -3% | -4% | 0 |
| 2026-10-30 16:45 | CVSA | control | other | done | 20 | +6% | -18% | -9% | -7% | 0 |
| 2026-10-30 16:45 | HIG | control | other | done | 20 | +6% | -5% | +3% | +5% | 0 |
| 2026-10-30 16:45 | DXPE | control | other | done | 20 | +6% | -27% | -23% | -11% | 1 |
| 2026-10-30 16:45 | IBP | control | other | done | 20 | +13% | -13% | +6% | +15% | 2 |
| 2026-10-30 16:45 | RSP | candidate | other | done | 20 | +3% | -6% | -1% | -0% | 0 |
| 2026-10-30 16:45 | WMT | candidate | other | done | 20 | +6% | -7% | +3% | +7% | 0 |
| 2026-10-30 15:55 | CBLL | control | other | done | 20 | +9% | -24% | -2% | +13% | 1 |
| 2026-10-30 15:55 | INDV | control | other | expired | 2 |  |  |  |  |  |
| 2026-10-30 15:55 | SOXS | candidate | other | done | 20 | +57% | -49% | +56% | +2% | 0 |
| 2026-10-30 15:15 | MSGR | control | other | done | 20 | +11% | -10% | +2% | +23% | 1 |
| 2026-10-30 15:15 | ALX | control | other | done | 20 | +6% | -9% | +0% | -2% | 0 |
| 2026-10-30 15:15 | USO | candidate | other | done | 20 | +1% | -19% | -13% | -19% | 1 |
| 2026-10-30 15:02 | NOVT | control | other | done | 20 | +4% | -25% | -9% | -20% | 1 |
| 2026-10-30 15:02 | FLXS | control | other | done | 20 | +4% | -9% | -2% | -9% | 0 |
| 2026-10-30 15:02 | SGOV | candidate | other | done | 20 | +0% | -0% | -0% | -0% | 0 |
| 2026-10-30 14:50 | FBNC | control | other | done | 20 | +6% | -10% | +1% | -2% | 0 |
| 2026-10-30 14:50 | HST | control | other | done | 20 | +3% | -7% | -3% | -1% | 1 |
| 2026-10-30 14:50 | SQQQ | candidate | other | done | 20 | +22% | -20% | +22% | +12% | 0 |
| 2026-10-30 14:19 | NOC | control | other | done | 20 | +2% | -11% | -7% | -0% | 0 |
| 2026-10-30 14:19 | ROK | control | other | done | 20 | +2% | -18% | -14% | -11% | 1 |
| 2026-10-30 14:19 | QQQ | candidate | other | done | 20 | +1% | -8% | -7% | -6% | 0 |
| 2026-10-30 14:07 | OMC | control | other | done | 20 | +9% | -5% | +7% | +13% | 0 |
| 2026-10-30 14:07 | FNV | control | other | done | 20 | +12% | -9% | +12% | +15% | 1 |
| 2026-10-30 14:07 | COIN | candidate | other | done | 20 | +7% | -28% | -4% | -25% | 0 |
| 2026-10-30 13:54 | TPL | control | other | done | 20 | +2% | -21% | -17% | -20% | 1 |
| 2026-10-30 13:54 | SNA | control | other | done | 20 | +4% | -5% | +2% | +1% | 0 |
| 2026-10-30 13:54 | TSM | candidate | other | done | 20 | +1% | -16% | -15% | -15% | 3 |
| 2026-10-30 13:42 | CNA | control | other | done | 20 | +0% | -5% | -2% | -1% | 1 |
| 2026-10-30 13:42 | NI | control | other | done | 20 | +2% | -5% | -1% | +1% | 1 |
| 2026-10-30 13:42 | SMCI | candidate | other | done | 20 | +2% | -26% | -17% | -27% | 1 |
| 2026-10-30 13:25 | SAIA | control | other | done | 20 | +7% | -10% | -2% | -4% | 1 |
| 2026-10-30 13:25 | TT | control | other | done | 20 | -1% | -8% | -9% | -5% | 0 |
| 2026-10-30 13:25 | AMD | candidate | other | done | 20 | +2% | -23% | -21% | -17% | 1 |
| 2026-10-30 11:53 | HEI | control | other | done | 20 | +8% | -6% | +2% | +7% | 0 |
| 2026-10-30 11:53 | QLYS | control | other | done | 20 | +4% | -30% | -12% | -9% | 1 |
| 2026-10-30 11:53 | NVDA | candidate | other | done | 20 | +2% | -29% | -12% | -27% | 1 |
| 2026-10-30 11:00 | PGR | control | other | done | 20 | +5% | -7% | +1% | +4% | 0 |
| 2026-10-30 11:00 | DHR | control | other | done | 20 | +0% | -6% | -5% | -4% | 0 |
| 2026-10-30 11:00 | ARM | candidate | other | done | 20 | +0% | -22% | -20% | -18% | 2 |
| 2026-10-30 10:30 | PMCB | control | other | done | 20 | +26% | -41% | +13% | -34% | 0 |
| 2026-10-30 10:30 | BRFH | control | other | done | 20 | +18% | -37% | -18% | +27% | 1 |
| 2026-10-30 10:30 | BURU | candidate | other | done | 20 | +15% | -69% | -64% | -62% | 0 |
| 2026-10-30 09:12 | IX | control | other | done | 20 | -0% | -13% | -4% | -7% | 4 |
| 2026-10-30 09:12 | FE | control | other | done | 20 | +1% | -4% | +0% | +1% | 0 |
| 2026-10-30 09:12 | NKE | candidate | other | done | 20 | +6% | -15% | +2% | -4% | 1 |
| 2026-10-30 08:33 | EHC | control | other | done | 20 | +9% | -9% | +7% | +6% | 1 |
| 2026-10-30 08:33 | BOOT | control | other | done | 20 | +14% | -12% | +6% | +7% | 0 |
| 2026-10-30 08:33 | PLTR | candidate | other | done | 20 | +0% | -21% | -20% | -11% | 1 |
| 2026-10-30 05:02 | PDLB | control | other | done | 20 | +1% | -6% | -4% | -5% | 0 |
| 2026-10-30 05:02 | HTH | control | other | done | 20 | +5% | -11% | -1% | -4% | 0 |
| 2026-10-30 05:02 | SCHD | candidate | other | done | 20 | +2% | -6% | -1% | -0% | 0 |
| 2026-10-30 04:49 | CMI | control | other | done | 20 | -0% | -16% | -13% | -16% | 1 |
| 2026-10-30 04:49 | ELV | control | other | done | 20 | +6% | -15% | +2% | -7% | 1 |
| 2026-10-30 04:49 | VOO | candidate | other | done | 20 | +1% | -6% | -4% | -5% | 0 |
| 2026-10-30 01:20 | MLCO | control | other | done | 20 | +27% | -15% | +20% | +18% | 1 |
| 2026-10-30 01:20 | XRAY | control | other | done | 20 | +12% | -25% | +5% | +2% | 1 |
| 2026-10-30 01:20 | DJT | candidate | other | done | 20 | +7% | -37% | -29% | -30% | 1 |
| 2026-10-30 00:42 | TMO | control | other | done | 20 | -0% | -7% | -5% | -4% | 1 |
| 2026-10-30 00:42 | ACN | control | other | done | 20 | +9% | -20% | +7% | -3% | 0 |
| 2026-10-30 00:42 | DELL | candidate | other | done | 20 | -0% | -29% | -28% | -28% | 0 |
| 2026-10-30 00:00 | STLD | control | other | done | 20 | +2% | -15% | -12% | -12% | 1 |
| 2026-10-30 00:00 | VTR | control | other | done | 20 | +8% | -4% | +6% | +5% | 1 |
| 2026-10-30 00:00 | MSTR | candidate | other | done | 20 | +9% | -38% | -3% | -39% | 2 |
| 2026-10-29 22:53 | PAG | control | other | done | 20 | +1% | -1% | -0% | +0% | 0 |
| 2026-10-29 22:53 | CB | control | other | done | 20 | +6% | -6% | +2% | +5% | 0 |
| 2026-10-29 22:53 | AAPL | candidate | other | done | 20 | +1% | -5% | -2% | +2% | 2 |
| 2026-10-29 22:12 | OUT | control | other | done | 20 | +1% | -14% | -2% | -1% | 1 |
| 2026-10-29 22:12 | KT | control | other | done | 20 | +10% | -11% | +7% | -2% | 2 |
| 2026-10-29 22:12 | ISTR | control | other | done | 20 | +4% | -6% | -0% | -2% | 0 |
| 2026-10-29 22:12 | CRI | control | other | done | 20 | +2% | -6% | -2% | +11% | 1 |
| 2026-10-29 22:12 | PINS | candidate | other | done | 20 | +20% | -18% | +10% | +13% | 0 |
| 2026-10-29 22:12 | ROPE | candidate | other | done | 20 | +2% | -5% | -0% | +0% | 0 |
| 2026-10-29 21:47 | EGO | control | other | done | 20 | +8% | -24% | +7% | -6% | 0 |
| 2026-10-29 21:47 | NE | control | other | done | 20 | +4% | -20% | -16% | -18% | 1 |
| 2026-10-29 21:47 | GME | candidate | other | done | 20 | +6% | -6% | +1% | +10% | 0 |
| 2026-10-29 21:35 | BLLN | control | other | done | 20 | +0% | -25% | -2% | -16% | 1 |
| 2026-10-29 21:35 | MKTX | control | other | done | 20 | +1% | -1% | +0% | +0% | 0 |
| 2026-10-29 21:35 | CROX | candidate | other | done | 20 | +8% | -8% | +2% | +8% | 0 |
| 2026-10-29 20:56 | PSIG | control | low_float_runner | done | 20 | +9% | -37% | +4% | -20% | 1 |
| 2026-10-29 20:56 | ADAG | control | other | done | 20 | +0% | -37% | -25% | -42% | 1 |
| 2026-10-29 20:56 | NRXP | candidate | other | done | 20 | +2% | -25% | -18% | -23% | 1 |
| 2026-10-29 20:27 | URI | control | other | done | 20 | +0% | -14% | -13% | -13% | 0 |
| 2026-10-29 20:27 | ESLT | control | other | done | 20 | -2% | -18% | -19% | -15% | 2 |
| 2026-10-29 20:27 | SNDK | candidate | other | done | 20 | -9% | -35% | -40% | -50% | 0 |
| 2026-10-29 19:09 | TM | control | other | done | 20 | +2% | +5% | +2% | +10% | 2 |
| 2026-10-29 19:09 | GPI | control | other | done | 20 | +8% | -9% | +5% | +1% | 1 |
| 2026-10-29 19:09 | IWM | candidate | other | done | 20 | +1% | -6% | +0% | -5% | 0 |
| 2026-10-29 17:49 | ACN | control | other | done | 20 | +9% | -15% | +7% | -2% | 0 |
| 2026-10-29 17:49 | CB | control | other | done | 20 | +4% | -4% | +4% | +6% | 0 |
| 2026-10-29 17:49 | SAP | candidate | other | done | 20 | +4% | -13% | +3% | -10% | 0 |
| 2026-10-29 14:09 | CASY | control | other | done | 20 | +2% | -6% | -1% | +3% | 0 |
| 2026-10-29 14:09 | TMO | control | other | done | 20 | +1% | -7% | +0% | -3% | 1 |
| 2026-10-29 14:09 | LLY | candidate | other | done | 20 | +5% | -8% | +2% | +1% | 0 |
| 2026-10-29 14:06 | DOV | control | other | done | 20 | +4% | -8% | +2% | -2% | 1 |
| 2026-10-29 14:06 | LGND | control | other | done | 20 | +1% | -8% | -2% | -4% | 0 |
| 2026-10-29 14:06 | TXT | control | other | done | 20 | +3% | -8% | -1% | -8% | 1 |
| 2026-10-29 14:06 | NXT | control | other | done | 20 | +40% | -33% | +30% | -16% | 0 |
| 2026-10-29 14:06 | AMZN | candidate | other | done | 20 | +10% | -7% | +8% | -1% | 1 |
| 2026-10-29 14:06 | RDDT | candidate | other | done | 20 | +1% | -32% | -22% | -30% | 1 |
| 2026-10-29 13:37 | PSNL | control | other | done | 20 | +0% | -3% | -1% | -12% | 1 |
| 2026-10-29 13:37 | PGC | control | other | done | 20 | +5% | -9% | +2% | -6% | 0 |
| 2026-10-29 13:37 | DXYZ | candidate | other | done | 20 | +2% | -18% | -1% | -13% | 0 |
| 2026-10-29 11:49 | CMC | control | other | done | 20 | +6% | -16% | +4% | -11% | 1 |
| 2026-10-29 11:49 | CINF | control | other | done | 20 | +6% | -3% | +6% | +7% | 1 |
| 2026-10-29 11:49 | INTC | candidate | other | done | 20 | +1% | -45% | -37% | -41% | 1 |
| 2026-10-29 10:54 | LXEH | control | low_float_runner | done | 20 | +1% | -19% | -6% | -8% | 0 |
| 2026-10-29 10:54 | JUNS | control | low_float_runner | done | 20 | +6% | -30% | +2% | -46% | 0 |
| 2026-10-29 10:54 | ELPW | candidate | low_float_runner | done | 20 | +4% | -69% | -10% | -78% | 3 |
| 2026-10-29 04:39 | EL | control | other | done | 20 | +4% | -9% | +2% | +0% | 2 |
| 2026-10-29 04:39 | PCAR | control | other | done | 20 | +0% | -4% | -0% | +1% | 0 |
| 2026-10-29 04:39 | TTWO | candidate | other | done | 20 | +9% | -5% | +6% | +16% | 1 |
| 2026-10-29 04:31 | CODI | control | other | done | 20 | +17% | -14% | +14% | +25% | 2 |
| 2026-10-29 04:31 | OCSL | control | other | done | 20 | +8% | -8% | +7% | +4% | 0 |
| 2026-10-29 04:31 | WEN | candidate | other | done | 20 | +9% | -1% | +9% | +26% | 2 |
| 2026-10-29 04:06 | FTS | control | other | done | 20 | +6% | -4% | +6% | +4% | 2 |
| 2026-10-29 04:06 | MT | control | other | done | 20 | +6% | -7% | +4% | -4% | 4 |
| 2026-10-29 04:06 | CVNA | candidate | other | done | 20 | +23% | -12% | +21% | +6% | 0 |
| 2026-10-29 00:52 | FLS | control | other | done | 20 | +14% | -7% | +11% | +13% | 0 |
| 2026-10-29 00:52 | PTC | control | other | done | 20 | +0% | -1% | +0% | +1% | 1 |
| 2026-10-29 00:52 | CBRS | candidate | other | done | 20 | +9% | -35% | -16% | -18% | 0 |
| 2026-10-28 23:40 | VMC | control | other | done | 20 | +13% | -9% | +12% | +10% | 2 |
| 2026-10-28 23:40 | BDX | control | other | done | 20 | +8% | -2% | +7% | +13% | 1 |
| 2026-10-28 23:40 | COHR | candidate | other | done | 20 | +1% | -35% | -20% | -19% | 1 |
| 2026-10-28 22:11 | CFFI | control | other | done | 20 | +5% | -12% | +2% | -4% | 1 |
| 2026-10-28 22:11 | E | control | other | done | 20 | +3% | -11% | -5% | -12% | 1 |
| 2026-10-28 22:11 | GGLL | candidate | other | done | 20 | +3% | -13% | -2% | -14% | 0 |
| 2026-10-28 21:57 | DHR | control | other | done | 20 | +1% | -6% | -0% | -4% | 0 |
| 2026-10-28 21:57 | KKR | control | other | done | 20 | +10% | -9% | +9% | +1% | 2 |
| 2026-10-28 21:57 | NOW | candidate | other | done | 20 | -1% | -20% | -12% | -25% | 0 |
| 2026-10-28 21:46 | PNRG | control | other | done | 20 | +1% | -21% | -16% | -1% | 0 |
| 2026-10-28 21:46 | NTRS | control | other | done | 20 | +4% | -5% | +4% | -2% | 1 |
| 2026-10-28 21:46 | GOOGL | candidate | other | done | 20 | +2% | -7% | -0% | -6% | 1 |
| 2026-10-28 21:20 | NDAQ | control | other | done | 20 | +4% | -6% | +4% | +1% | 0 |
| 2026-10-28 21:20 | NUE | control | other | done | 20 | +6% | -15% | -1% | -9% | 0 |
| 2026-10-28 21:20 | VRTX | control | other | done | 20 | +5% | -7% | +1% | +4% | 1 |
| 2026-10-28 21:20 | URI | control | other | done | 20 | +2% | -14% | -4% | -14% | 1 |
| 2026-10-28 21:20 | CB | control | other | done | 20 | +5% | -4% | +5% | +7% | 0 |
| 2026-10-28 21:20 | TM | control | other | done | 20 | +3% | +5% | +3% | +11% | 2 |
| 2026-10-28 21:20 | FTNT | candidate | other | done | 20 | +6% | -15% | -1% | +3% | 0 |
| 2026-10-28 21:20 | LITE | candidate | other | done | 20 | -4% | -48% | -38% | -53% | 2 |
| 2026-10-28 21:20 | MRVL | candidate | other | done | 20 | -1% | -41% | -30% | -42% | 2 |
| 2026-10-28 20:50 | RGLD | control | other | done | 20 | +1% | -5% | -0% | -2% | 1 |
| 2026-10-28 20:50 | CTAS | control | other | done | 20 | +7% | -5% | +6% | +5% | 1 |
| 2026-10-28 20:50 | GOOG | candidate | other | done | 20 | +1% | -6% | -2% | -7% | 1 |
| 2026-10-28 18:38 | MTRN | control | other | done | 20 | +1% | -29% | -6% | -23% | 1 |
| 2026-10-28 18:38 | AU | control | other | done | 20 | +2% | -10% | -5% | -11% | 3 |
| 2026-10-28 18:38 | ORCL | candidate | other | done | 20 | +4% | -26% | -12% | -23% | 1 |
| 2026-10-28 17:04 | ECVT | control | other | done | 20 | +3% | -5% | +0% | -3% | 2 |
| 2026-10-28 17:04 | ALM | control | other | done | 20 | +5% | -21% | -6% | -27% | 0 |
| 2026-10-28 17:04 | DJT | candidate | other | done | 20 | +7% | -41% | -0% | -39% | 1 |
| 2026-10-28 16:10 | EFOR | control | other | done | 20 | +3% | -15% | -12% | -16% | 1 |
| 2026-10-28 16:10 | PECO | control | other | done | 20 | +4% | +0% | +4% | +7% | 0 |
| 2026-10-28 16:10 | ENPH | candidate | other | done | 20 | +23% | -25% | +21% | -19% | 1 |
| 2026-10-28 13:05 | FLG | control | other | done | 20 | +8% | -5% | +4% | +3% | 0 |
| 2026-10-28 13:05 | FOIL | control | other | done | 20 | +5% | -32% | -11% | -28% | 1 |
| 2026-10-28 13:05 | SLS | candidate | other | done | 20 | -4% | -43% | -31% | +3% | 0 |
| 2026-10-28 11:39 | PSA | control | other | done | 20 | +7% | -2% | +7% | +6% | 3 |
| 2026-10-28 11:39 | CNI | control | other | done | 20 | +2% | -4% | +1% | -0% | 2 |
| 2026-10-28 11:39 | VRT | candidate | other | done | 20 | +5% | -33% | -3% | -28% | 0 |
| 2026-10-28 00:47 | DHR | control | other | done | 20 | +2% | -6% | -1% | -2% | 0 |
| 2026-10-28 00:47 | ITW | control | other | done | 20 | +5% | -4% | +4% | +3% | 0 |
| 2026-10-28 00:47 | GLD | candidate | other | done | 20 | +0% | -5% | -3% | -13% | 0 |
| 2026-10-27 20:57 | GSM | control | other | done | 20 | +0% | -38% | -5% | -43% | 1 |
| 2026-10-27 20:57 | TRON | control | other | done | 20 | +14% | -24% | -3% | -1% | 0 |
| 2026-10-27 20:57 | BBAI | candidate | other | done | 20 | +20% | -34% | +11% | -32% | 1 |
| 2026-10-27 19:51 | AJG | control | other | done | 20 | +9% | -3% | +8% | +6% | 1 |
| 2026-10-27 19:51 | SSNC | control | other | done | 20 | +2% | -7% | +1% | -4% | 1 |
| 2026-10-27 19:51 | SKHY | candidate | other | done | 20 | +13% | -26% | +1% | -15% | 5 |
| 2026-10-27 19:12 | BLK | control | other | done | 20 | +4% | -4% | +3% | +1% | 0 |
| 2026-10-27 19:12 | EQIX | control | other | done | 20 | +8% | -9% | +0% | +1% | 1 |
| 2026-10-27 19:12 | STX | candidate | other | done | 20 | +6% | -37% | -12% | -23% | 2 |
| 2026-10-27 17:53 | AUXX | control | other | done | 20 | +0% | -17% | -10% | -37% | 1 |
| 2026-10-27 17:53 | SVC | control | other | done | 20 | +4% | -23% | +0% | -11% | 1 |
| 2026-10-27 17:53 | BRAI | candidate | other | done | 20 | +38% | -67% | -36% | -53% | 1 |
| 2026-10-27 17:38 | GHC | control | other | done | 20 | +2% | -2% | +1% | +6% | 2 |
| 2026-10-27 17:38 | MCK | control | other | done | 20 | +4% | -3% | +2% | +8% | 1 |
| 2026-10-27 17:38 | ASML | candidate | other | done | 20 | +3% | -20% | -7% | -16% | 0 |
| 2026-10-27 17:13 | DYN | control | other | done | 20 | +5% | -7% | +3% | -2% | 1 |
| 2026-10-27 17:13 | MCHB | control | other | done | 20 | +0% | -5% | -1% | -6% | 1 |
| 2026-10-27 17:13 | USAR | candidate | other | done | 20 | +8% | -37% | -12% | -31% | 0 |
| 2026-10-27 14:48 | INSP | control | other | done | 20 | +2% | -16% | -5% | -23% | 1 |
| 2026-10-27 14:48 | TSAT | control | other | done | 20 | +4% | -28% | -21% | -16% | 2 |
| 2026-10-27 14:48 | INOD | candidate | other | done | 20 | +10% | -31% | -8% | -28% | 1 |
| 2026-10-27 13:39 | UI | control | other | done | 20 | +4% | -18% | -9% | +8% | 1 |
| 2026-10-27 13:39 | NUTX | control | other | done | 20 | +3% | -23% | -11% | -19% | 1 |
| 2026-10-27 13:39 | GOOGL | candidate | other | done | 20 | +2% | -15% | -13% | -12% | 2 |
| 2026-10-27 03:54 | LYV | control | other | done | 20 | +5% | -5% | +3% | +5% | 1 |
| 2026-10-27 03:54 | FMX | control | other | done | 20 | +2% | -2% | +2% | +1% | 1 |
| 2026-10-27 03:54 | HOOD | candidate | other | done | 20 | +3% | -22% | -10% | -28% | 2 |
| 2026-10-27 02:38 | ELV | control | other | done | 20 | +1% | -6% | -4% | -12% | 0 |
| 2026-10-27 02:38 | RL | control | other | done | 20 | +5% | -8% | +3% | -0% | 1 |
| 2026-10-27 02:38 | VOO | candidate | other | done | 20 | +1% | -5% | -2% | -6% | 0 |
| 2026-10-27 00:43 | PTCT | control | other | done | 20 | +7% | -9% | -0% | -3% | 2 |
| 2026-10-27 00:43 | ULS | control | other | done | 20 | +5% | -4% | +3% | +3% | 1 |
| 2026-10-27 00:43 | KEYS | control | other | done | 20 | +4% | -24% | -8% | -11% | 1 |
| 2026-10-27 00:43 | WDAY | control | other | done | 20 | -0% | -11% | -5% | -16% | 0 |
| 2026-10-27 00:43 | ADIG | control | other | done | 20 | +15% | -52% | +14% | -41% | 0 |
| 2026-10-27 00:43 | TCBK | control | other | done | 20 | +2% | -6% | +1% | -7% | 1 |
| 2026-10-27 00:43 | KAI | control | other | done | 20 | +8% | -2% | +7% | +5% | 1 |
| 2026-10-27 00:43 | RACE | control | other | done | 20 | +3% | -0% | +3% | +2% | 4 |
| 2026-10-27 00:43 | TME | control | other | done | 20 | +6% | -2% | +5% | +6% | 0 |
| 2026-10-27 00:43 | DKNG | control | other | done | 20 | +5% | -25% | +3% | -25% | 1 |
| 2026-10-27 00:43 | VIV | control | other | done | 20 | +1% | -7% | -3% | +1% | 2 |
| 2026-10-27 00:43 | TLK | control | other | done | 20 | -3% | -13% | -11% | -11% | 1 |
| 2026-10-27 00:43 | AMKR | candidate | other | done | 20 | +11% | -28% | -4% | -9% | 0 |
| 2026-10-27 00:43 | COIN | candidate | other | done | 20 | +2% | -21% | -14% | -32% | 1 |
| 2026-10-27 00:43 | DXYZ | candidate | other | done | 20 | +1% | -21% | -9% | -14% | 0 |
| 2026-10-27 00:43 | GOOG | candidate | other | done | 20 | +3% | -15% | -12% | -11% | 2 |
| 2026-10-27 00:43 | RIVN | candidate | other | done | 20 | +19% | -13% | +15% | -2% | 1 |
| 2026-10-27 00:43 | SOFI | candidate | other | done | 20 | +22% | -12% | +15% | -10% | 1 |
| 2026-10-27 00:09 | CMI | control | other | done | 20 | +3% | -18% | -4% | -19% | 1 |
| 2026-10-27 00:09 | CW | control | other | done | 20 | +4% | -13% | +1% | -3% | 1 |
| 2026-10-27 00:09 | MSFT | candidate | other | done | 20 | +2% | -7% | -5% | -8% | 4 |
| 2026-10-26 19:24 | JBHT | control | other | done | 20 | +3% | -7% | -2% | -3% | 0 |
| 2026-10-26 19:24 | FFIV | control | other | done | 20 | +2% | -35% | -27% | -34% | 1 |
| 2026-10-26 19:24 | CLS | candidate | other | done | 20 | +19% | -36% | +3% | -22% | 3 |
| 2026-10-26 14:04 | CLX | control | other | done | 20 | +4% | -3% | +1% | +20% | 2 |
| 2026-10-26 14:04 | TXT | control | other | done | 20 | +16% | -8% | +10% | +3% | 2 |
| 2026-10-26 14:04 | RDDT | candidate | other | done | 20 | +4% | -38% | -34% | -38% | 1 |
| 2026-10-26 13:24 | AHCO | control | other | done | 20 | +1% | -8% | -5% | +18% | 1 |
| 2026-10-26 13:24 | AVAH | control | other | done | 20 | +1% | -7% | -2% | -18% | 0 |
| 2026-10-26 13:24 | ANT | candidate | unknown | no_price | 0 |  |  |  |  |  |
| 2026-10-26 13:24 | STNE | candidate | other | done | 20 | +24% | -16% | +11% | +2% | 0 |
| 2026-10-26 11:48 | NWG | control | other | done | 20 | +3% | -13% | -9% | -13% | 7 |
| 2026-10-26 11:48 | INFY | control | other | done | 20 | +2% | -6% | +1% | -3% | 1 |
| 2026-10-26 11:48 | NU | candidate | other | done | 20 | +16% | -14% | +4% | +1% | 0 |
| 2026-10-26 09:22 | DB | control | other | done | 20 | +10% | -5% | +6% | -1% | 1 |
| 2026-10-26 09:22 | INFY | control | other | done | 20 | +2% | -6% | +1% | -3% | 1 |
| 2026-10-26 09:22 | PBR | candidate | other | done | 20 | +13% | -22% | +8% | -21% | 4 |
| 2026-10-26 08:42 | NEU | control | other | done | 20 | +2% | -22% | -10% | -20% | 2 |
| 2026-10-26 08:42 | GHC | control | other | done | 20 | +0% | -7% | -4% | +2% | 2 |
| 2026-10-26 08:42 | MELI | candidate | other | done | 20 | +7% | -15% | +1% | -16% | 1 |
| 2026-10-26 00:21 | IMCR | control | other | done | 20 | +6% | -14% | -2% | -15% | 1 |
| 2026-10-26 00:21 | AROW | control | other | done | 20 | +2% | -3% | -0% | -5% | 1 |
| 2026-10-26 00:21 | EWZ | candidate | other | done | 20 | -18% | -11% | -24% | -33% | 0 |
| 2026-10-23 20:37 | DHR | control | other | done | 20 | +3% | -6% | +1% | -4% | 0 |
| 2026-10-23 20:37 | WELL | control | other | done | 20 | +2% | -10% | -1% | +1% | 2 |
| 2026-10-23 20:37 | W | control | other | done | 20 | +7% | -9% | +3% | -15% | 1 |
| 2026-10-23 20:37 | DOV | control | other | done | 20 | +7% | -6% | +4% | -2% | 1 |
| 2026-10-23 20:37 | CRWD | candidate | other | done | 20 | +5% | -22% | -3% | -11% | 0 |
| 2026-10-23 20:37 | RDDT | candidate | other | done | 20 | -0% | -38% | -37% | -41% | 1 |
| 2026-10-23 18:21 | IMTX | control | other | done | 20 | +6% | -21% | -0% | -19% | 1 |
| 2026-10-23 18:21 | TGB | control | other | done | 20 | +7% | -17% | +4% | -26% | 3 |
| 2026-10-23 18:21 | LUNR | candidate | other | done | 20 | +15% | -32% | +11% | -7% | 0 |
| 2026-10-23 16:35 | GFF | control | other | done | 20 | +7% | -3% | +6% | +7% | 0 |
| 2026-10-23 16:35 | BFC | control | other | done | 20 | +4% | -4% | +2% | -3% | 0 |
| 2026-10-23 16:35 | USO | candidate | other | done | 20 | +1% | -16% | -0% | -18% | 1 |
| 2026-10-23 15:42 | COR | control | other | done | 20 | +1% | -5% | -1% | +2% | 2 |
| 2026-10-23 15:42 | NTAP | control | other | done | 20 | +7% | -27% | +1% | -22% | 0 |
| 2026-10-23 15:42 | BE | candidate | other | done | 20 | +21% | -33% | +16% | -12% | 0 |
| 2026-10-23 14:50 | NIQ | control | other | done | 20 | +4% | -10% | +3% | -15% | 0 |
| 2026-10-23 14:50 | WMG | control | other | done | 20 | +2% | -8% | -2% | +5% | 0 |
| 2026-10-23 14:50 | IREN | candidate | other | done | 20 | +12% | -41% | +2% | -44% | 0 |
| 2026-10-23 13:45 | GLPI | control | other | done | 20 | +1% | -5% | -1% | -5% | 1 |
| 2026-10-23 13:45 | HOMB | control | other | done | 20 | +1% | -3% | +0% | -5% | 1 |
| 2026-10-23 13:45 | ASTS | candidate | other | done | 20 | +19% | -39% | +15% | -32% | 0 |
| 2026-10-23 13:03 | NMM | control | other | done | 20 | +3% | -10% | +3% | -6% | 0 |
| 2026-10-23 13:03 | MAA | control | other | done | 20 | +1% | -5% | -2% | -6% | 2 |
| 2026-10-23 13:03 | SKHY | candidate | other | done | 20 | +21% | -26% | +18% | -13% | 8 |
| 2026-10-23 12:23 | VRSK | control | other | done | 20 | +0% | -9% | -6% | -1% | 2 |
| 2026-10-23 12:23 | EW | control | other | done | 20 | +6% | -8% | +5% | +15% | 1 |
| 2026-10-23 12:23 | CRDO | candidate | other | done | 20 | +14% | -37% | +7% | -24% | 0 |
| 2026-10-23 10:49 | MSI | control | other | done | 20 | +3% | -2% | +3% | +9% | 1 |
| 2026-10-23 10:49 | MUSA | control | other | done | 20 | +3% | -12% | +1% | -4% | 1 |
| 2026-10-23 10:49 | MU | candidate | other | done | 20 | +14% | -34% | +8% | -20% | 0 |
| 2026-10-23 06:51 | CLH | control | other | done | 20 | +1% | -15% | -3% | -11% | 1 |
| 2026-10-23 06:51 | AMP | control | other | done | 20 | +1% | -4% | +0% | -1% | 1 |
| 2026-10-23 06:51 | MSFT | candidate | other | done | 20 | +4% | -7% | +2% | -5% | 4 |
| 2026-10-23 05:06 | CAH | control | other | done | 20 | +1% | -5% | -1% | +7% | 1 |
| 2026-10-23 05:06 | NTRA | control | other | done | 20 | +9% | -30% | +9% | -28% | 0 |
| 2026-10-23 05:06 | AMD | candidate | other | done | 20 | +15% | -31% | +12% | -3% | 1 |
| 2026-10-23 03:07 | RS | control | other | done | 20 | +5% | -6% | +5% | -1% | 0 |
| 2026-10-23 03:07 | ADI | control | other | done | 20 | +13% | -18% | +13% | -2% | 0 |
| 2026-10-23 03:07 | SPY | candidate | other | done | 20 | +1% | -5% | +1% | -6% | 0 |
| 2026-10-23 02:14 | BELFA | control | other | done | 20 | +19% | -21% | +16% | +7% | 1 |
| 2026-10-23 02:14 | LNN | control | other | done | 20 | -2% | -8% | -5% | -12% | 1 |
| 2026-10-23 02:14 | NVDA | candidate | other | done | 20 | +4% | -25% | +1% | -31% | 0 |
| 2026-10-23 00:59 | MIRM | control | other | done | 20 | +6% | -6% | +4% | +15% | 2 |
| 2026-10-23 00:59 | ACT | control | other | done | 20 | +4% | -6% | +2% | -6% | 2 |
| 2026-10-23 00:59 | TQQQ | candidate | other | done | 20 | +10% | -31% | +5% | -26% | 0 |
| 2026-10-23 00:03 | UTHR | control | other | done | 20 | +3% | -7% | +1% | -4% | 1 |
| 2026-10-23 00:03 | TEAM | control | other | done | 20 | +3% | -34% | -8% | -40% | 0 |
| 2026-10-23 00:03 | AAPL | candidate | other | done | 20 | +1% | -8% | +0% | +0% | 1 |
| 2026-10-22 23:50 | CNS | control | other | done | 20 | +1% | -2% | +1% | -10% | 0 |
| 2026-10-22 23:50 | CSTL | control | other | done | 20 | +17% | -18% | +16% | +1% | 0 |
| 2026-10-22 23:50 | SOXS | candidate | other | done | 20 | -1% | -28% | -24% | +15% | 0 |
| 2026-10-22 22:49 | KYMR | control | other | done | 20 | +15% | -8% | +11% | +8% | 1 |
| 2026-10-22 22:49 | SSB | control | other | done | 20 | +2% | -4% | +1% | -5% | 0 |
| 2026-10-22 22:49 | CBRS | candidate | other | done | 20 | +11% | -35% | +6% | -20% | 0 |
| 2026-10-22 22:30 | WTM | control | other | done | 20 | +1% | -3% | +0% | -1% | 1 |
| 2026-10-22 22:30 | GHC | control | other | done | 20 | -0% | -7% | -6% | +1% | 2 |
| 2026-10-22 22:30 | CNR | control | other | done | 20 | +5% | -21% | -1% | -8% | 1 |
| 2026-10-22 22:30 | OGS | control | other | done | 20 | +1% | -2% | -0% | +3% | 1 |
| 2026-10-22 22:30 | SNDK | candidate | other | done | 20 | +14% | -43% | +8% | -39% | 1 |
| 2026-10-22 22:30 | WMT | candidate | other | done | 20 | +1% | -4% | +0% | +4% | 1 |
| 2026-10-22 22:06 | LIN | control | other | done | 20 | +1% | -1% | -1% | +0% | 1 |
| 2026-10-22 22:06 | HLT | control | other | done | 20 | +0% | -1% | -0% | +1% | 1 |
| 2026-10-22 22:06 | SGP | control | other | done | 20 | +20% | -7% | +15% | +9% | 0 |
| 2026-10-22 22:06 | FRAF | control | other | done | 20 | +13% | -5% | +11% | +7% | 2 |
| 2026-10-22 22:06 | LMT | candidate | other | done | 20 | +10% | -13% | +9% | -3% | 0 |
| 2026-10-22 22:06 | SQQQ | candidate | other | done | 20 | +1% | -10% | -5% | +25% | 0 |
| 2026-10-22 21:18 | NWE | control | other | expired | 17 | +4% | -2% | +3% |  | 1 |
| 2026-10-22 21:18 | DIOD | control | other | done | 20 | +10% | -25% | +8% | -1% | 0 |
| 2026-10-22 21:18 | INTC | candidate | other | done | 20 | +12% | -46% | +8% | -35% | 1 |
| 2026-10-22 21:05 | RSI | control | other | done | 20 | +2% | -33% | -17% | -30% | 1 |
| 2026-10-22 21:05 | CSTM | control | other | done | 20 | +1% | -17% | -3% | -16% | 1 |
| 2026-10-22 21:05 | SCHD | candidate | other | done | 20 | +1% | -2% | +1% | -3% | 0 |
| 2026-10-22 20:12 | SWKS | control | other | done | 20 | +9% | -19% | +9% | -5% | 1 |
| 2026-10-22 20:12 | EMN | control | other | done | 20 | +4% | -6% | +4% | -6% | 1 |
| 2026-10-22 20:12 | LULU | candidate | other | done | 20 | +7% | -6% | +6% | +2% | 1 |
| 2026-10-22 19:45 | ETN | control | other | done | 20 | +9% | -19% | +7% | -8% | 1 |
| 2026-10-22 19:45 | ADI | control | other | done | 20 | +11% | -17% | +11% | -1% | 0 |
| 2026-10-22 19:45 | TW | control | other | done | 20 | +1% | -5% | -2% | +5% | 1 |
| 2026-10-22 19:45 | IQV | control | other | done | 20 | +3% | -11% | +1% | -7% | 1 |
| 2026-10-22 19:45 | QQQ | candidate | other | done | 20 | +3% | -11% | +3% | -6% | 0 |
| 2026-10-22 19:45 | VST | candidate | other | done | 20 | +11% | -28% | +2% | -10% | 0 |
| 2026-10-22 19:30 | ADI | control | other | done | 20 | +11% | -17% | +10% | -2% | 0 |
| 2026-10-22 19:30 | TMO | control | other | done | 20 | +5% | -7% | +4% | +3% | 1 |
| 2026-10-22 19:30 | AMAT | candidate | other | done | 20 | +11% | -25% | +10% | -7% | 1 |
| 2026-10-22 18:52 | VEEV | control | other | done | 20 | +1% | -8% | -1% | -14% | 0 |
| 2026-10-22 18:52 | ASR | control | other | done | 20 | +2% | -5% | -1% | +4% | 1 |
| 2026-10-22 18:52 | SOXX | candidate | other | done | 20 | +10% | -25% | +9% | -11% | 0 |
| 2026-10-22 18:38 | INCY | control | other | done | 20 | +2% | -6% | +0% | +1% | 1 |
| 2026-10-22 18:38 | RHLD | control | other | done | 20 | +8% | -6% | +7% | +27% | 0 |
| 2026-10-22 18:38 | RSP | candidate | other | done | 20 | +1% | -1% | +0% | -1% | 0 |
| 2026-10-22 17:45 | GLNG | control | other | done | 20 | +4% | -8% | +3% | -9% | 1 |
| 2026-10-22 17:45 | HQY | control | other | done | 20 | +5% | -5% | +1% | -3% | 0 |
| 2026-10-22 17:45 | SHOP | control | other | done | 20 | +4% | -23% | -1% | -18% | 1 |
| 2026-10-22 17:45 | TD | control | other | done | 20 | +1% | -4% | +1% | -8% | 1 |
| 2026-10-22 17:45 | EXCBF | control | otc_penny | done | 20 | +22% | -26% | -9% | -13% | 0 |
| 2026-10-22 17:45 | ZSPC | control | otc_penny | done | 20 | +10% | -45% | -10% | -7% | 0 |
| 2026-10-22 17:45 | ARAY | control | other | done | 20 | +11% | -48% | +5% | -50% | 0 |
| 2026-10-22 17:45 | BLNK | control | other | done | 20 | +8% | -11% | +4% | -0% | 1 |
| 2026-10-22 17:45 | AAOI | candidate | other | done | 20 | +22% | -45% | +22% | -40% | 0 |
| 2026-10-22 17:45 | ORCL | candidate | other | done | 20 | +20% | -26% | +16% | -8% | 1 |
| 2026-10-22 17:45 | TOGI | candidate | otc_penny | done | 20 | +9% | -8% | +9% | -4% | 0 |
| 2026-10-22 17:45 | XXII | candidate | other | done | 20 | +76% | -93% | -61% | -97% | 3 |
| 2026-10-22 16:39 | MWH | control | other | done | 20 | +8% | -3% | +8% | +25% | 0 |
| 2026-10-22 16:39 | BBUC | control | other | done | 20 | +2% | -4% | +1% | +1% | 0 |
| 2026-10-22 16:39 | FPS | candidate | other | done | 20 | +19% | -40% | +19% | -12% | 2 |
| 2026-10-22 15:59 | PWR | control | other | done | 20 | +9% | -18% | +9% | +8% | 1 |
| 2026-10-22 15:59 | ELV | control | other | done | 20 | +0% | -10% | -8% | -11% | 0 |
| 2026-10-22 15:59 | RY | control | other | done | 20 | +1% | -2% | +1% | -6% | 0 |
| 2026-10-22 15:59 | PM | control | other | done | 20 | +1% | -6% | +0% | -4% | 0 |
| 2026-10-22 15:59 | SHEL | control | other | done | 20 | +4% | -9% | +1% | -10% | 4 |
| 2026-10-22 15:59 | LCII | control | other | done | 20 | +14% | -3% | +12% | +15% | 2 |
| 2026-10-22 15:59 | GEV | candidate | other | done | 20 | +10% | -17% | +7% | -6% | 1 |
| 2026-10-22 15:59 | PLTR | candidate | other | done | 20 | +2% | -25% | -1% | -21% | 1 |
| 2026-10-22 15:59 | SOXL | candidate | other | done | 20 | +28% | -63% | +26% | -42% | 0 |
| 2026-10-22 14:55 | RGNT | control | low_float_runner | done | 20 | +0% | -21% | -17% | -23% | 0 |
| 2026-10-22 14:55 | ARBB | control | low_float_runner | done | 20 | +10% | -26% | -0% | -13% | 1 |
| 2026-10-22 14:55 | SOAR | control | other | done | 20 | +4% | -33% | -9% | -36% | 0 |
| 2026-10-22 14:55 | IMTE | control | other | done | 20 | +7% | -37% | +5% | -22% | 1 |
| 2026-10-22 14:55 | ADP | control | other | done | 20 | +2% | -9% | -6% | +1% | 1 |
| 2026-10-22 14:55 | NSC | control | other | done | 20 | +3% | -7% | +1% | -3% | 0 |
| 2026-10-22 14:55 | BKYI | candidate | low_float_runner | done | 20 | +33% | -44% | +7% | -32% | 1 |
| 2026-10-22 14:55 | SHFS | candidate | other | done | 20 | +118% | -95% | -62% | -98% | 2 |
| 2026-10-22 14:55 | WDC | candidate | other | done | 20 | +13% | -35% | +12% | -18% | 1 |
| 2026-10-22 14:12 | MSA | control | other | done | 20 | +3% | -9% | -2% | -2% | 1 |
| 2026-10-22 14:12 | WDAY | control | other | done | 20 | +4% | -11% | -0% | -13% | 1 |
| 2026-10-22 14:12 | NXDR | control | other | done | 20 | +2% | -21% | -9% | -23% | 0 |
| 2026-10-22 14:12 | GT | control | other | done | 20 | +4% | -12% | +1% | -15% | 1 |
| 2026-10-22 14:12 | PLXS | control | other | done | 20 | +7% | -23% | +6% | -6% | 1 |
| 2026-10-22 14:12 | OSIS | control | other | done | 20 | +3% | -6% | +2% | +0% | 1 |
| 2026-10-22 14:12 | AVGO | candidate | other | done | 20 | +7% | -18% | +7% | +8% | 1 |
| 2026-10-22 14:12 | HTZ | candidate | other | done | 20 | +3% | -32% | -20% | -45% | 0 |
| 2026-10-22 14:12 | IWM | candidate | other | done | 20 | +2% | -4% | +2% | -2% | 0 |
| 2026-10-22 11:25 | ONT | control | other | done | 20 | +9% | -7% | +4% | +71% | 0 |
| 2026-10-22 11:25 | OCS | control | other | done | 20 | +6% | -18% | +1% | -6% | 1 |
| 2026-10-22 11:25 | AVEX | candidate | other | done | 20 | +16% | -27% | +15% | +26% | 0 |
| 2026-10-22 07:27 | SKYX | control | other | done | 20 | -4% | -24% | -13% | -39% | 0 |
| 2026-10-22 07:27 | BTCS | control | other | done | 20 | +2% | -27% | +1% | -32% | 0 |
| 2026-10-22 07:27 | MTSI | control | other | done | 20 | -3% | -29% | -3% | -18% | 0 |
| 2026-10-22 07:27 | KNSL | control | other | done | 20 | +4% | -10% | -5% | +6% | 2 |
| 2026-10-22 07:27 | SDEV | candidate | other | done | 20 | +3% | -34% | -11% | -50% | 1 |
| 2026-10-22 07:27 | TSLA | candidate | other | done | 20 | +10% | -18% | +8% | +3% | 0 |
| 2026-10-22 05:55 | HLN | control | other | done | 20 | +4% | -19% | -0% | -9% | 5 |
| 2026-10-22 05:55 | INFY | control | other | done | 20 | +5% | -11% | -4% | -7% | 2 |
| 2026-10-22 05:55 | NOK | candidate | other | done | 20 | +0% | -20% | +0% | -18% | 1 |
| 2026-10-22 02:50 | MRK | control | other | done | 20 | +3% | -10% | -5% | -8% | 1 |
| 2026-10-22 02:50 | AZN | control | other | done | 20 | +3% | -3% | +1% | +6% | 5 |
| 2026-10-22 02:50 | BABA | candidate | other | done | 20 | -1% | -6% | -3% | -19% | 0 |
| 2026-10-21 22:45 | MTSI | control | other | done | 20 | -3% | -29% | -3% | -18% | 0 |
| 2026-10-21 22:45 | CHD | control | other | done | 20 | +4% | -5% | -0% | +6% | 2 |
| 2026-10-21 22:45 | RDDT | candidate | other | done | 20 | -1% | -41% | -12% | -39% | 1 |
| 2026-10-21 19:47 | CCI | control | other | done | 20 | +16% | -8% | +11% | +7% | 1 |
| 2026-10-21 19:47 | BX | control | other | done | 20 | +10% | -4% | +6% | +6% | 4 |
| 2026-10-21 19:47 | MSTR | candidate | other | done | 20 | +2% | -20% | -8% | -37% | 5 |
| 2026-10-21 18:15 | UNP | control | other | done | 20 | +4% | -4% | +4% | +3% | 1 |
| 2026-10-21 18:15 | BA | control | other | done | 20 | +0% | -15% | -13% | -15% | 1 |
| 2026-10-21 18:15 | IBM | candidate | other | done | 20 | +4% | -5% | +2% | -6% | 1 |
| 2026-10-21 16:41 | OKUR | control | low_float_runner | done | 20 | +17% | -15% | +12% | +11% | 0 |
| 2026-10-21 16:41 | AMOD | candidate | low_float_runner | done | 20 | +19% | -63% | -41% | -56% | 1 |
| 2026-10-21 11:34 | DE | control | other | done | 20 | +4% | -5% | +1% | +3% | 1 |
| 2026-10-21 11:34 | MCO | control | other | done | 20 | +7% | -4% | +3% | +5% | 0 |
| 2026-10-21 11:34 | META | candidate | other | done | 20 | +3% | -15% | -10% | -10% | 2 |
| 2026-10-21 08:01 | NOMD | control | other | done | 20 | +2% | -5% | -2% | -3% | 1 |
| 2026-10-21 08:01 | EFC | control | other | done | 20 | +2% | -6% | +0% | -8% | 1 |
| 2026-10-21 08:01 | SLS | candidate | other | done | 20 | +3% | -37% | +2% | +60% | 0 |
| 2026-10-21 02:19 | J | control | other | done | 20 | +6% | -3% | +6% | +13% | 0 |
| 2026-10-21 02:19 | IT | control | other | done | 20 | +7% | -21% | +1% | -16% | 1 |
| 2026-10-21 02:19 | PAC | candidate | other | done | 20 | +5% | -4% | +3% | +7% | 1 |
| 2026-10-20 23:18 | HLT | control | other | done | 20 | +1% | -8% | -4% | +3% | 1 |
| 2026-10-20 23:18 | AMT | control | other | done | 20 | +10% | -13% | -0% | -1% | 1 |
| 2026-10-20 23:18 | MRNA | candidate | other | done | 20 | +5% | -29% | -14% | -14% | 0 |
| 2026-10-20 21:21 | HG | control | other | done | 20 | +2% | -9% | -3% | +5% | 2 |
| 2026-10-20 21:21 | FLR | control | other | done | 20 | +1% | -9% | -1% | +4% | 0 |
| 2026-10-20 21:21 | OKLO | candidate | other | done | 20 | +2% | -24% | -2% | -20% | 0 |
| 2026-10-20 21:06 | TOST | control | other | done | 20 | +2% | -8% | -3% | +3% | 0 |
| 2026-10-20 21:06 | IX | control | other | done | 20 | +2% | -3% | +1% | -9% | 1 |
| 2026-10-20 21:06 | SMCI | candidate | other | done | 20 | +2% | -22% | -4% | -34% | 0 |
| 2026-10-20 18:16 | PNRG | control | other | done | 20 | +5% | -18% | +5% | -9% | 0 |
| 2026-10-20 18:16 | PAG | control | other | done | 20 | +0% | -0% | -0% | -0% | 1 |
| 2026-10-20 18:16 | GOOGL | candidate | other | done | 20 | +1% | -20% | -7% | -17% | 1 |
| 2026-10-20 16:42 | TM | control | other | done | 20 | +1% | -3% | +0% | +9% | 0 |
| 2026-10-20 16:42 | AZN | control | other | done | 20 | +3% | -3% | +2% | +9% | 5 |
| 2026-10-20 16:42 | LRCX | candidate | other | done | 20 | +2% | -17% | -10% | -20% | 1 |
| 2026-10-20 16:03 | ENSG | control | other | done | 20 | +4% | -7% | +1% | +8% | 1 |
| 2026-10-20 16:03 | HEI | control | other | done | 20 | +2% | -8% | +1% | +11% | 0 |
| 2026-10-20 16:03 | IWM | candidate | other | done | 20 | +1% | -3% | +0% | -1% | 0 |
| 2026-10-20 14:57 | APA | control | other | done | 20 | +8% | -18% | +6% | -3% | 0 |
| 2026-10-20 14:57 | WF | control | other | done | 20 | +0% | -10% | -8% | +1% | 3 |
| 2026-10-20 14:57 | CRWV | candidate | other | done | 20 | +1% | -26% | -14% | -22% | 0 |
| 2026-10-20 13:24 | MYGN | control | other | done | 20 | +16% | -7% | +15% | +7% | 0 |
| 2026-10-20 13:24 | PRME | control | other | done | 20 | +9% | -17% | -2% | +13% | 0 |
| 2026-10-20 13:24 | HTZ | candidate | other | done | 20 | +16% | -32% | -8% | -34% | 0 |
| 2026-10-20 10:18 | LAMR | control | other | done | 20 | +5% | -4% | +4% | +7% | 0 |
| 2026-10-20 10:18 | CAR | control | other | done | 20 | +2% | -7% | -1% | +20% | 0 |
| 2026-10-20 10:18 | SPCX | candidate | other | done | 20 | +13% | -20% | +0% | -6% | 2 |
| 2026-10-20 04:07 | BNL | control | other | done | 20 | +2% | -7% | -2% | -1% | 1 |
| 2026-10-20 04:07 | VSNT | control | other | done | 20 | +3% | -7% | -3% | +17% | 0 |
| 2026-10-20 04:07 | APLD | candidate | other | done | 20 | +11% | -26% | -8% | -25% | 0 |
| 2026-10-19 22:36 | CB | control | other | done | 20 | +2% | -3% | -1% | +6% | 1 |
| 2026-10-19 22:36 | KRYS | control | other | done | 20 | +3% | -14% | -2% | -7% | 1 |
| 2026-10-19 22:36 | GOOG | candidate | other | done | 20 | +0% | -19% | -8% | -17% | 1 |
| 2026-10-19 19:31 | TNC | control | other | done | 20 | +3% | -3% | +2% | +15% | 0 |
| 2026-10-19 19:31 | USPH | control | other | done | 20 | +5% | -5% | +5% | +18% | 0 |
| 2026-10-19 19:31 | NFLX | candidate | other | done | 20 | +1% | -13% | -6% | -11% | 1 |
| 2026-10-19 18:51 | CPNG | control | other | done | 20 | +2% | -8% | -3% | +6% | 0 |
| 2026-10-19 18:51 | KEY | control | other | done | 20 | +7% | -2% | +6% | +8% | 1 |
| 2026-10-19 18:51 | RIVN | candidate | other | done | 20 | +4% | -11% | -4% | -1% | 1 |
| 2026-10-19 16:13 | CBOE | control | other | done | 20 | +11% | -9% | +11% | +23% | 1 |
| 2026-10-19 16:13 | WELL | control | other | done | 20 | +3% | -10% | +1% | +4% | 2 |
| 2026-10-19 16:13 | MCO | control | other | done | 20 | +3% | -8% | +1% | +6% | 1 |
| 2026-10-19 16:13 | CI | control | other | done | 20 | +7% | -8% | +3% | +0% | 0 |
| 2026-10-19 16:13 | SYM | control | other | done | 20 | +8% | -15% | +0% | -11% | 1 |
| 2026-10-19 16:13 | TPR | control | other | done | 20 | +2% | -9% | -6% | +13% | 0 |
| 2026-10-19 16:13 | AMZN | candidate | other | done | 20 | +1% | -14% | -6% | +1% | 1 |
| 2026-10-19 16:13 | GLD | candidate | other | done | 20 | +1% | -7% | -3% | -6% | 0 |
| 2026-10-19 16:13 | TQQQ | candidate | other | done | 20 | +2% | -19% | -8% | -20% | 0 |
| 2026-10-19 14:18 | MOGU | control | low_float_runner | done | 20 | +2% | -15% | -12% | +1% | 0 |
| 2026-10-19 14:18 | BANL | control | low_float_runner | done | 20 | +9% | -23% | +0% | -8% | 1 |
| 2026-10-19 14:18 | TCRT | candidate | low_float_runner | done | 20 | +10% | -52% | -28% | -49% | 2 |
| 2026-10-19 06:00 | NSC | control | other | done | 20 | +3% | -4% | +1% | +0% | 1 |
| 2026-10-19 06:00 | CDNS | control | other | done | 20 | +6% | -8% | +1% | +3% | 1 |
| 2026-10-19 06:00 | WDC | candidate | other | done | 20 | +17% | -16% | +5% | -10% | 1 |
| 2026-10-18 05:58 | BELFB | control | other | done | 20 | +7% | -12% | -4% | +9% | 1 |
| 2026-10-18 05:58 | MKSI | control | other | done | 20 | +4% | -14% | -9% | +0% | 1 |
| 2026-10-18 05:58 | VTI | candidate | other | done | 20 | +2% | -3% | -0% | -1% | 0 |
| 2026-10-17 17:37 | BHP | control | other | done | 20 | -0% | -8% | -7% | -5% | 3 |
| 2026-10-17 17:37 | VZ | control | other | done | 20 | +1% | -6% | -0% | +4% | 1 |
| 2026-10-17 17:37 | NFLX | candidate | other | done | 20 | +0% | -13% | -6% | -12% | 1 |
| 2026-10-17 04:49 | ZTO | control | other | done | 20 | +1% | -3% | -2% | +1% | 2 |
| 2026-10-17 04:49 | DOW | control | other | done | 20 | +10% | -5% | +9% | +10% | 1 |
| 2026-10-17 04:49 | SCHD | candidate | other | done | 20 | +3% | -1% | +3% | +5% | 0 |
| 2026-10-17 01:44 | IDCC | control | other | done | 20 | +5% | -9% | +2% | -10% | 1 |
| 2026-10-17 01:44 | MDB | control | other | done | 20 | +17% | -18% | +11% | -0% | 0 |
| 2026-10-17 01:44 | SOXX | candidate | other | done | 20 | +4% | -12% | -3% | -9% | 0 |
| 2026-10-16 21:33 | APD | control | other | done | 20 | +3% | -3% | +3% | +6% | 0 |
| 2026-10-16 21:33 | KRYS | control | other | done | 20 | +4% | -14% | -2% | -4% | 0 |
| 2026-10-16 21:33 | AMD | candidate | other | done | 20 | +5% | -16% | -3% | +1% | 0 |
| 2026-10-16 21:20 | PPBT | control | low_float_runner | done | 20 | +1% | -21% | -5% | +43% | 0 |
| 2026-10-16 21:20 | OGEN | control | other | done | 20 | +0% | -21% | -7% | -55% | 0 |
| 2026-10-16 21:20 | AMCI | control | low_float_runner | done | 20 | +4% | -28% | -21% | -62% | 0 |
| 2026-10-16 21:20 | CSBR | control | low_float_runner | done | 20 | +10% | -10% | +0% | +0% | 0 |
| 2026-10-16 21:20 | SGRX | candidate | other | done | 20 | -15% | -47% | -50% | -54% | 3 |
| 2026-10-16 21:20 | XLAB | candidate | other | done | 20 | +101% | -69% | +39% | -11% | 0 |
| 2026-10-16 20:40 | UI | control | other | done | 20 | +2% | -13% | -2% | +11% | 0 |
| 2026-10-16 20:40 | WEX | control | other | done | 20 | +9% | -11% | +8% | -1% | 1 |
| 2026-10-16 20:40 | AAPL | candidate | other | done | 20 | +2% | -8% | +1% | +4% | 0 |
| 2026-10-16 20:14 | APD | control | other | done | 20 | +3% | -3% | +3% | +6% | 0 |
| 2026-10-16 20:14 | LGND | control | other | done | 20 | +7% | -5% | +3% | +4% | 1 |
| 2026-10-16 20:14 | AVGO | candidate | other | done | 20 | +3% | -6% | -2% | +5% | 1 |
| 2026-10-16 19:34 | SILC | control | other | done | 20 | +7% | -33% | -8% | -23% | 1 |
| 2026-10-16 19:34 | FDBC | control | other | done | 20 | +9% | -2% | +9% | +16% | 1 |
| 2026-10-16 19:34 | SOXS | candidate | other | done | 20 | +13% | -28% | +11% | -5% | 0 |
| 2026-10-16 19:07 | AJG | control | other | done | 20 | +7% | -6% | +7% | +10% | 0 |
| 2026-10-16 19:07 | FLEX | control | other | done | 20 | +7% | -24% | -16% | -14% | 1 |
| 2026-10-16 19:07 | MSS | control | low_float_runner | done | 20 | +8% | -28% | -2% | -24% | 0 |
| 2026-10-16 19:07 | DFLI | control | low_float_runner | done | 20 | +9% | -39% | -4% | -23% | 1 |
| 2026-10-16 19:07 | DJCO | control | other | done | 20 | +6% | -12% | -5% | +9% | 0 |
| 2026-10-16 19:07 | FN | control | other | done | 20 | +4% | -20% | -13% | -3% | 0 |
| 2026-10-16 19:07 | MSTR | candidate | other | done | 20 | +16% | -20% | +8% | -15% | 3 |
| 2026-10-16 19:07 | OPEX | candidate | other | done | 20 | +29% | -47% | -11% | -69% | 0 |
| 2026-10-16 19:07 | VOO | candidate | other | done | 20 | +2% | -3% | +0% | -1% | 0 |
| 2026-10-16 18:54 | CALX | control | other | done | 20 | +3% | -6% | +1% | -11% | 0 |
| 2026-10-16 18:54 | CHT | control | other | done | 20 | +3% | -2% | +2% | +3% | 0 |
| 2026-10-16 18:54 | TQQQ | candidate | other | done | 20 | +8% | -19% | -3% | -12% | 0 |
| 2026-10-16 18:27 | CRS | control | other | done | 20 | +2% | -29% | -22% | -20% | 2 |
| 2026-10-16 18:27 | TRV | control | other | done | 20 | +5% | -4% | +5% | +4% | 0 |
| 2026-10-16 18:27 | QQQ | candidate | other | done | 20 | +2% | -7% | -1% | -3% | 0 |
| 2026-10-16 13:35 | XEL | control | other | done | 20 | +5% | -3% | +5% | +8% | 1 |
| 2026-10-16 13:35 | TROW | control | other | done | 20 | +2% | -2% | +1% | +6% | 1 |
| 2026-10-16 13:35 | IBKR | candidate | other | done | 20 | +3% | -13% | -3% | -4% | 0 |
| 2026-10-16 12:29 | JKS | control | other | done | 20 | +3% | -10% | -3% | +16% | 3 |
| 2026-10-16 12:29 | FXHO | control | other | done | 20 | +3% | -37% | -26% | -38% | 0 |
| 2026-10-16 12:29 | RCS | candidate | other | done | 20 | +1% | -4% | -3% | +0% | 0 |
| 2026-10-16 11:23 | HRI | control | other | done | 20 | +8% | -9% | +8% | +34% | 2 |
| 2026-10-16 11:23 | PVH | control | other | done | 20 | +2% | -6% | -1% | +9% | 1 |
| 2026-10-16 11:23 | USO | candidate | other | done | 20 | +4% | -13% | +4% | -7% | 0 |
| 2026-10-16 07:11 | RGA | control | other | done | 20 | +3% | -5% | +3% | +4% | 0 |
| 2026-10-16 07:11 | ESLT | control | other | done | 20 | +3% | -6% | +0% | -3% | 3 |
| 2026-10-16 07:11 | TSLA | candidate | other | done | 20 | +7% | -13% | +3% | +10% | 1 |
| 2026-10-15 23:28 | AUC | control | low_float_runner | done | 20 | +4% | -41% | +0% | -24% | 0 |
| 2026-10-15 23:28 | WNEB | control | other | done | 20 | +3% | -4% | +2% | -0% | 1 |
| 2026-10-15 23:28 | CALC | control | low_float_runner | done | 20 | +20% | -11% | +6% | +13% | 1 |
| 2026-10-15 23:28 | MITQ | control | other | done | 20 | +5% | -14% | -9% | -12% | 0 |
| 2026-10-15 23:28 | BETR | candidate | other | done | 20 | +61% | -11% | +54% | +45% | 1 |
| 2026-10-15 23:28 | DRMA | candidate | other | done | 20 | +8% | -31% | -4% | -27% | 0 |
| 2026-10-15 21:16 | MYSZ | control | low_float_runner | done | 20 | +8% | -28% | -13% | -42% | 1 |
| 2026-10-15 21:16 | HTCR | control | low_float_runner | done | 20 | +3% | -26% | -10% | -18% | 0 |
| 2026-10-15 21:16 | WETO | candidate | low_float_runner | done | 20 | -8% | -35% | -27% | -49% | 2 |
| 2026-10-15 15:04 | PBLS | control | other | done | 20 | +11% | -19% | +8% | +15% | 0 |
| 2026-10-15 15:04 | CUBE | control | other | done | 20 | +2% | -1% | +1% | +17% | 0 |
| 2026-10-15 15:04 | SOXS | candidate | other | done | 20 | +11% | -22% | -2% | +0% | 0 |
| 2026-10-14 20:17 | CNQ | control | other | done | 20 | +6% | -4% | +5% | -6% | 0 |
| 2026-10-14 20:17 | CSX | control | other | done | 20 | +2% | -3% | +0% | +7% | 1 |
| 2026-10-14 20:17 | PFE | candidate | other | done | 20 | +4% | -3% | +2% | +1% | 0 |
| 2026-10-14 20:04 | CP | control | other | done | 20 | +3% | -2% | +2% | +9% | 0 |
| 2026-10-14 20:04 | AEP | control | other | done | 20 | +2% | -3% | +1% | +2% | 1 |
| 2026-10-14 20:04 | HOOD | candidate | other | done | 20 | +3% | -21% | +1% | -16% | 2 |
| 2026-10-14 19:51 | WCC | control | other | done | 20 | +3% | -13% | -3% | -10% | 0 |
| 2026-10-14 19:51 | ITIC | control | other | done | 20 | +3% | -9% | +0% | -6% | 0 |
| 2026-10-14 19:51 | TSM | candidate | other | done | 20 | +2% | -8% | -1% | -8% | 2 |
| 2026-10-14 19:24 | VLTO | control | other | done | 20 | +4% | -4% | +1% | +18% | 0 |
| 2026-10-14 19:24 | TSN | control | other | done | 20 | +3% | -3% | +3% | +12% | 0 |
| 2026-10-14 19:24 | GEF | control | other | done | 20 | +7% | -4% | +5% | -6% | 0 |
| 2026-10-14 19:24 | ANDG | control | other | done | 20 | +8% | -1% | +7% | +16% | 2 |
| 2026-10-14 19:24 | RKLB | candidate | other | done | 20 | +7% | -23% | -14% | +6% | 1 |
| 2026-10-14 19:24 | WMT | candidate | other | done | 20 | +5% | -4% | +2% | +9% | 1 |
| 2026-10-14 19:11 | KBR | control | other | done | 20 | +6% | -2% | +5% | +11% | 1 |
| 2026-10-14 19:11 | WT | control | other | done | 20 | +4% | -16% | +3% | -1% | 0 |
| 2026-10-14 19:11 | LQDA | candidate | other | done | 20 | +14% | -17% | +7% | +51% | 0 |
| 2026-10-14 18:31 | MRK | control | other | done | 20 | +4% | -9% | +1% | +1% | 0 |
| 2026-10-14 18:31 | CVI | control | other | done | 20 | +2% | -13% | -0% | -38% | 0 |
| 2026-10-14 18:31 | TLT | candidate | other | done | 20 | +2% | -2% | +2% | +2% | 0 |
| 2026-10-14 18:18 | HST | control | other | done | 20 | +8% | -2% | +7% | +12% | 1 |
| 2026-10-14 18:18 | NMR | control | other | done | 20 | +2% | -5% | -1% | +3% | 2 |
| 2026-10-14 18:18 | SOFI | candidate | other | done | 20 | +11% | -9% | +5% | +17% | 1 |
| 2026-10-14 17:34 | CPAY | control | other | done | 20 | +5% | -5% | +4% | +17% | 0 |
| 2026-10-14 17:34 | TLN | control | other | done | 20 | +5% | -17% | -3% | +0% | 0 |
| 2026-10-14 17:34 | VOO | candidate | other | done | 20 | +1% | -2% | +0% | -2% | 0 |
| 2026-10-14 16:58 | RY | control | other | done | 20 | +4% | -0% | +3% | +5% | 0 |
| 2026-10-14 16:58 | SHOP | control | other | done | 20 | +5% | -14% | +1% | -15% | 0 |
| 2026-10-14 16:58 | ORCL | candidate | other | done | 20 | +6% | -13% | -1% | -11% | 0 |
| 2026-10-14 15:25 | DHR | control | other | done | 20 | +4% | -6% | +0% | +5% | 1 |
| 2026-10-14 15:25 | ETN | control | other | done | 20 | +3% | -16% | -7% | -14% | 1 |
| 2026-10-14 15:25 | ARM | candidate | other | done | 20 | +3% | -17% | -9% | -25% | 0 |
| 2026-10-14 13:12 | CLRO | control | low_float_runner | done | 20 | +1% | -57% | -49% | +13% | 1 |
| 2026-10-14 13:12 | SLE | control | low_float_runner | done | 20 | +19% | -25% | +11% | -14% | 3 |
| 2026-10-14 13:12 | TCRT | candidate | low_float_runner | done | 20 | +14% | -59% | -23% | -55% | 2 |
| 2026-10-14 12:46 | DMRA | control | other | done | 20 | +14% | -3% | +13% | +32% | 0 |
| 2026-10-14 12:46 | ASST | control | other | done | 20 | +2% | -25% | +1% | -20% | 6 |
| 2026-10-14 12:46 | UPST | candidate | other | done | 20 | +7% | -9% | +2% | -12% | 1 |
| 2026-10-14 12:29 | EGAN | control | low_float_runner | done | 20 | +6% | -4% | +4% | +11% | 0 |
| 2026-10-14 12:29 | QTRX | control | other | done | 20 | +3% | -17% | -14% | +4% | 0 |
| 2026-10-14 12:29 | GLND | candidate | other | done | 20 | +10% | -37% | -24% | -47% | 1 |
| 2026-10-14 11:39 | WY | control | other | done | 20 | +2% | -5% | -0% | +6% | 0 |
| 2026-10-14 11:39 | SBSW | control | other | done | 20 | +3% | -19% | -2% | -6% | 1 |
| 2026-10-14 11:39 | CLF | candidate | other | done | 20 | +13% | -13% | +5% | -1% | 1 |
| 2026-10-14 05:42 | SID | control | other | done | 20 | -2% | -36% | -6% | -35% | 0 |
| 2026-10-14 05:42 | MLCO | control | other | done | 20 | +2% | -15% | -3% | +6% | 1 |
| 2026-10-14 05:42 | BBAI | candidate | other | done | 20 | -4% | -12% | -11% | -5% | 0 |
| 2026-10-14 00:41 | TW | control | other | done | 20 | +9% | -2% | +9% | +18% | 1 |
| 2026-10-14 00:41 | KALU | control | other | done | 20 | +2% | -33% | +0% | -27% | 1 |
| 2026-10-14 00:41 | RSP | candidate | other | done | 20 | +1% | -1% | +1% | +4% | 0 |
| 2026-10-13 22:51 | SOLV | control | other | done | 20 | +4% | -9% | +0% | +4% | 0 |
| 2026-10-13 22:51 | SO | control | other | done | 20 | +4% | -2% | +3% | +6% | 1 |
| 2026-10-13 22:51 | SOXL | candidate | other | done | 20 | -7% | -34% | -25% | -57% | 0 |
| 2026-10-13 20:37 | CMC | control | other | done | 20 | +7% | -12% | -0% | -1% | 1 |
| 2026-10-13 20:37 | CNK | control | other | done | 20 | +6% | -10% | +6% | +9% | 0 |
| 2026-10-13 20:37 | BAC | candidate | other | done | 20 | -1% | -5% | -4% | -4% | 3 |
| 2026-10-13 20:10 | MANE | control | other | done | 20 | +12% | -2% | +9% | +28% | 1 |
| 2026-10-13 20:10 | FSV | control | other | done | 20 | +6% | -2% | +6% | +18% | 1 |
| 2026-10-13 20:10 | AAOI | candidate | other | done | 20 | -3% | -31% | -22% | -51% | 0 |
| 2026-10-13 18:51 | MLCI | control | low_float_runner | done | 20 | +8% | -5% | +3% | +18% | 2 |
| 2026-10-13 18:51 | ZOOZ | control | low_float_runner | done | 20 | +0% | -15% | -2% | -24% | 0 |
| 2026-10-13 18:51 | JBDI | candidate | low_float_runner | done | 20 | +158% | -78% | -32% | -31% | 1 |
| 2026-10-13 18:32 | VEEV | control | other | done | 20 | +5% | -4% | +4% | +0% | 0 |
| 2026-10-13 18:32 | CNI | control | other | done | 20 | +3% | -3% | +1% | +7% | 0 |
| 2026-10-13 18:32 | TTWO | candidate | other | done | 20 | +7% | -13% | +3% | +4% | 0 |
| 2026-10-13 16:38 | AMIX | control | low_float_runner | done | 20 | +4% | -35% | -13% | -44% | 0 |
| 2026-10-13 16:38 | BTLN | control | low_float_runner | done | 20 | +5% | -47% | -17% | -32% | 3 |
| 2026-10-13 16:38 | CLGN | candidate | low_float_runner | done | 20 | +2% | -17% | -12% | +6% | 1 |
| 2026-10-13 14:38 | MTCH | control | other | done | 20 | +7% | -8% | +6% | -7% | 0 |
| 2026-10-13 14:38 | APA | control | other | done | 20 | +5% | -4% | +5% | -6% | 0 |
| 2026-10-13 14:38 | GME | candidate | other | done | 20 | +5% | -18% | -2% | -5% | 1 |
| 2026-10-13 13:59 | JBLU | control | other | done | 20 | +3% | -41% | -18% | +12% | 0 |
| 2026-10-13 13:59 | UAA | control | other | done | 20 | +2% | -10% | -4% | +10% | 0 |
| 2026-10-13 13:59 | TRV | control | other | done | 20 | +5% | -2% | +4% | +6% | 1 |
| 2026-10-13 13:59 | LH | control | other | done | 20 | +5% | -4% | +2% | +19% | 1 |
| 2026-10-13 13:59 | AMC | candidate | other | done | 20 | +2% | -13% | -5% | +8% | 0 |
| 2026-10-13 13:59 | MSFT | candidate | other | done | 20 | +0% | -6% | -3% | -1% | 0 |
| 2026-10-13 13:32 | HASI | control | other | done | 20 | +2% | -4% | -3% | +7% | 0 |
| 2026-10-13 13:32 | PTRN | control | other | done | 20 | +1% | -14% | -0% | +9% | 0 |
| 2026-10-13 13:32 | RSI | control | other | done | 20 | +6% | -22% | -3% | -35% | 0 |
| 2026-10-13 13:32 | NEOG | control | other | done | 20 | +4% | -7% | -3% | +1% | 1 |
| 2026-10-13 13:32 | OKLO | candidate | other | done | 20 | +2% | -21% | -13% | -15% | 0 |
| 2026-10-13 13:32 | USAR | candidate | other | done | 20 | +0% | -24% | -13% | -24% | 0 |
| 2026-10-13 10:39 | HIFS | control | other | done | 20 | +2% | -3% | +1% | +5% | 0 |
| 2026-10-13 10:39 | ALL | control | other | done | 20 | +7% | -2% | +6% | +9% | 1 |
| 2026-10-13 10:39 | JPM | candidate | other | done | 20 | +6% | -4% | +3% | +5% | 2 |
| 2026-10-13 08:00 | AIM | control | other | done | 20 | +0% | -16% | -9% | -12% | 0 |
| 2026-10-13 08:00 | AZTR | control | other | done | 20 | +1% | -41% | -40% | -46% | 2 |
| 2026-10-13 08:00 | SXTC | candidate | other | done | 20 | +34% | -77% | +21% | -66% | 1 |
| 2026-10-13 03:58 | FAST | control | other | done | 20 | +3% | -5% | -1% | +6% | 1 |
| 2026-10-13 03:58 | APO | control | other | done | 20 | +1% | -8% | -7% | +2% | 1 |
| 2026-10-13 03:58 | CRWV | candidate | other | done | 20 | -0% | -35% | -23% | -38% | 0 |
| 2026-10-13 03:35 | HIG | control | other | done | 20 | +4% | -4% | +3% | +4% | 0 |
| 2026-10-13 03:35 | NTAP | control | other | done | 20 | +1% | -16% | -13% | -26% | 0 |
| 2026-10-13 03:35 | NBIS | candidate | other | done | 20 | +0% | -28% | -18% | -32% | 1 |
| 2026-10-13 02:56 | AFL | control | other | done | 20 | +4% | -3% | +2% | +8% | 0 |
| 2026-10-13 02:56 | SWX | control | other | done | 20 | +3% | -2% | +1% | +8% | 1 |
| 2026-10-13 02:56 | SKHY | candidate | other | done | 20 | -2% | -17% | -11% | -16% | 5 |
| 2026-10-13 01:10 | NEU | control | other | done | 20 | +1% | -5% | -2% | -23% | 0 |
| 2026-10-13 01:10 | MPWR | control | other | done | 20 | +1% | -15% | -4% | +6% | 0 |
| 2026-10-13 01:10 | SNDK | candidate | other | done | 20 | +2% | -17% | -6% | -39% | 0 |
| 2026-10-12 22:44 | CIG | control | other | done | 20 | -1% | -24% | -5% | -21% | 0 |
| 2026-10-12 22:44 | VFS | control | other | done | 20 | +6% | -13% | -5% | +8% | 2 |
| 2026-10-12 22:44 | NIO | candidate | other | done | 20 | +3% | -10% | -2% | -2% | 0 |
| 2026-10-12 21:51 | KIM | control | other | done | 20 | +3% | -2% | +2% | +16% | 0 |
| 2026-10-12 21:51 | VOD | control | other | done | 20 | +6% | -5% | +3% | +2% | 2 |
| 2026-10-12 21:51 | SOFI | candidate | other | done | 20 | +2% | -9% | -6% | +10% | 0 |
| 2026-10-12 20:58 | AVIR | control | other | done | 20 | +0% | -22% | -13% | -12% | 0 |
| 2026-10-12 20:58 | TRTX | control | other | done | 20 | +2% | -6% | -0% | +16% | 0 |
| 2026-10-12 20:58 | LFUS | control | other | done | 20 | +0% | -17% | -7% | -7% | 0 |
| 2026-10-12 20:58 | REGN | control | other | done | 20 | +6% | -4% | +3% | +21% | 0 |
| 2026-10-12 20:58 | BMBL | candidate | other | done | 20 | +57% | -1% | +56% | +57% | 1 |
| 2026-10-12 20:58 | META | candidate | other | done | 20 | +4% | -20% | -5% | -14% | 1 |
| 2026-10-12 20:32 | EG | control | other | done | 20 | +5% | -2% | +5% | +11% | 1 |
| 2026-10-12 20:32 | WELL | control | other | done | 20 | +3% | -8% | +1% | +7% | 0 |
| 2026-10-12 20:32 | UNH | candidate | other | done | 20 | +9% | -4% | +7% | +5% | 1 |
| 2026-10-12 20:18 | ON | control | other | done | 20 | +1% | -7% | -4% | -9% | 0 |
| 2026-10-12 20:18 | BURL | control | other | done | 20 | +2% | -16% | -2% | -4% | 0 |
| 2026-10-12 20:18 | RDDT | candidate | other | done | 20 | +6% | -46% | -1% | -35% | 0 |
| 2026-10-12 18:19 | WHR | control | other | done | 20 | +2% | -13% | -3% | +6% | 1 |
| 2026-10-12 18:19 | NSP | control | other | done | 20 | +8% | -16% | +6% | +3% | 0 |
| 2026-10-12 18:19 | WFF | candidate | other | done | 20 | +81% | -100% | -100% | -100% | 2 |
| 2026-10-12 17:40 | WTM | control | other | done | 20 | +4% | -1% | +3% | +7% | 0 |
| 2026-10-12 17:40 | MPWR | control | other | done | 20 | +3% | -17% | -8% | -10% | 0 |
| 2026-10-12 17:40 | ASML | candidate | other | done | 20 | +1% | -13% | -7% | -19% | 1 |
| 2026-10-12 17:00 | WPC | control | other | done | 20 | +2% | -5% | +2% | +1% | 0 |
| 2026-10-12 17:00 | BEN | control | other | done | 20 | +2% | -7% | -2% | +7% | 0 |
| 2026-10-12 17:00 | SMCI | candidate | other | done | 20 | +5% | -25% | -19% | -27% | 2 |
| 2026-10-12 15:13 | DJCO | control | other | done | 20 | +1% | -14% | -6% | -0% | 1 |
| 2026-10-12 15:13 | ALX | control | other | done | 20 | +1% | -5% | -3% | +5% | 0 |
| 2026-10-12 15:13 | TSM | candidate | other | done | 20 | +2% | -10% | -8% | -16% | 2 |
| 2026-10-12 14:47 | LION | control | other | done | 20 | +2% | -6% | -3% | +29% | 0 |
| 2026-10-12 14:47 | CTOS | control | other | done | 20 | +2% | -16% | -3% | -1% | 0 |
| 2026-10-12 14:47 | ONDS | candidate | other | done | 20 | +4% | -18% | -11% | -21% | 1 |
| 2026-10-12 14:20 | EHC | control | other | done | 20 | +4% | -8% | +2% | +10% | 0 |
| 2026-10-12 14:20 | WEC | control | other | done | 20 | +5% | -2% | +4% | +11% | 0 |
| 2026-10-12 14:20 | EQIX | control | other | done | 20 | +1% | -10% | -4% | -2% | 0 |
| 2026-10-12 14:20 | CMI | control | other | done | 20 | +2% | -8% | +0% | -15% | 0 |
| 2026-10-12 14:20 | TDY | control | other | done | 20 | +2% | -3% | +1% | +1% | 1 |
| 2026-10-12 14:20 | AIT | control | other | done | 20 | +0% | -14% | -2% | -16% | 1 |
| 2026-10-12 14:20 | CBRS | candidate | other | done | 20 | +7% | -34% | -16% | -40% | 0 |
| 2026-10-12 14:20 | MU | candidate | other | done | 20 | +2% | -15% | -11% | -30% | 0 |
| 2026-10-12 14:20 | SOXX | candidate | other | done | 20 | +1% | -15% | -10% | -25% | 0 |
| 2026-10-12 06:49 | INGM | control | other | done | 20 | +2% | -8% | -4% | -8% | 0 |
| 2026-10-12 06:49 | KVYO | control | other | done | 20 | +5% | -8% | -2% | +19% | 0 |
| 2026-10-12 06:49 | MGM | candidate | other | done | 20 | +2% | -10% | -3% | +10% | 0 |
| 2026-10-12 03:44 | EMN | control | other | done | 20 | +2% | -4% | -1% | +2% | 1 |
| 2026-10-12 03:44 | BEPC | control | other | done | 20 | +0% | -6% | -3% | +7% | 1 |
| 2026-10-12 03:44 | IREN | candidate | other | done | 20 | +4% | -35% | -23% | -39% | 0 |
| 2026-10-09 13:59 | DY | control | other | done | 20 | +5% | -24% | -4% | -28% | 0 |
| 2026-10-09 13:59 | JLL | control | other | done | 20 | +4% | -4% | +4% | +25% | 0 |
| 2026-10-09 13:59 | UNH | candidate | other | done | 20 | +9% | -4% | +7% | +4% | 1 |
| 2026-10-09 13:19 | ALKT | control | other | done | 20 | +1% | -6% | -1% | -7% | 0 |
| 2026-10-09 13:19 | RNW | control | other | done | 20 | +0% | -1% | -1% | +0% | 0 |
| 2026-10-09 13:19 | SLS | candidate | other | done | 20 | +11% | -23% | -1% | -31% | 0 |
| 2026-10-09 12:52 | FAST | control | other | done | 20 | +4% | -5% | -0% | +5% | 1 |
| 2026-10-09 12:52 | DVN | control | other | done | 20 | +5% | -5% | +2% | -12% | 0 |
| 2026-10-09 12:52 | DAL | candidate | other | done | 20 | +3% | -10% | -3% | +7% | 0 |
| 2026-10-09 12:39 | EXPE | control | other | done | 20 | +8% | -7% | +7% | +0% | 0 |
| 2026-10-09 12:39 | GRMN | control | other | done | 20 | +8% | -9% | +6% | +7% | 0 |
| 2026-10-09 12:39 | FDX | control | other | done | 20 | +1% | -2% | +1% | +8% | 0 |
| 2026-10-09 12:39 | ONC | control | other | done | 20 | +9% | -6% | +9% | +13% | 0 |
| 2026-10-09 12:39 | HUM | candidate | other | done | 20 | +2% | -11% | -4% | -8% | 1 |
| 2026-10-09 12:39 | TSM | candidate | other | done | 20 | -0% | -12% | -9% | -24% | 2 |
| 2026-10-09 01:49 | GBDC | control | other | done | 20 | +2% | -5% | +0% | +6% | 0 |
| 2026-10-09 01:49 | KD | control | other | done | 20 | +12% | -2% | +12% | +37% | 0 |
| 2026-10-09 01:49 | ONDS | candidate | other | done | 20 | +3% | -18% | -8% | -34% | 1 |
| 2026-10-09 01:09 | UNP | control | other | done | 20 | +4% | -4% | +3% | +6% | 2 |
| 2026-10-09 01:09 | ETN | control | other | done | 20 | +2% | -17% | -5% | -23% | 1 |
| 2026-10-09 01:09 | IBM | candidate | other | done | 20 | +4% | -2% | +4% | +10% | 1 |
| 2026-10-09 00:30 | LB | control | other | done | 20 | +3% | -16% | -7% | -29% | 0 |
| 2026-10-09 00:30 | AGL | control | other | done | 20 | +5% | -4% | +4% | +34% | 0 |
| 2026-10-09 00:30 | SOXL | candidate | other | done | 20 | +4% | -46% | -24% | -71% | 0 |
| 2026-10-09 00:16 | COF | control | other | done | 20 | +2% | -5% | -0% | +2% | 2 |
| 2026-10-09 00:16 | ICE | control | other | done | 20 | +2% | -3% | +2% | +12% | 0 |
| 2026-10-09 00:16 | MCD | candidate | other | done | 20 | +4% | -2% | +2% | +17% | 0 |
| 2026-10-08 21:37 | AVTR | control | other | done | 20 | +6% | -2% | +5% | -2% | 0 |
| 2026-10-08 21:37 | STNE | control | other | done | 20 | +8% | -13% | -2% | -35% | 0 |
| 2026-10-08 21:37 | CIFR | candidate | other | done | 20 | +1% | -42% | -26% | -59% | 3 |
| 2026-10-08 21:11 | BBIO | control | other | done | 20 | +4% | -4% | +3% | +14% | 1 |
| 2026-10-08 21:11 | WF | control | other | done | 20 | +0% | -10% | -4% | -6% | 1 |
| 2026-10-08 21:11 | ASTS | candidate | other | done | 20 | +1% | -34% | -20% | -45% | 1 |
| 2026-10-08 20:17 | CGNX | control | other | done | 20 | +4% | -16% | -9% | -22% | 0 |
| 2026-10-08 20:17 | ABVX | control | other | done | 20 | +9% | -8% | +8% | -2% | 0 |
| 2026-10-08 20:17 | AAOI | candidate | other | done | 20 | +10% | -43% | -22% | -56% | 0 |
| 2026-10-08 19:38 | IOT | control | other | done | 20 | +5% | -10% | -1% | +4% | 0 |
| 2026-10-08 19:38 | TRP | control | other | done | 20 | +4% | -5% | +2% | +4% | 2 |
| 2026-10-08 19:38 | CMG | candidate | other | done | 20 | +1% | -17% | -7% | +7% | 0 |
| 2026-10-08 18:59 | AEP | control | other | done | 20 | +3% | -2% | +3% | +5% | 0 |
| 2026-10-08 18:59 | NEE | control | other | done | 20 | +3% | -2% | +2% | +15% | 1 |
| 2026-10-08 18:59 | SBUX | candidate | other | done | 20 | +3% | -4% | +2% | +20% | 0 |
| 2026-10-08 18:20 | LOPE | control | other | done | 20 | +2% | -3% | +1% | -5% | 0 |
| 2026-10-08 18:20 | ITRI | control | other | done | 20 | +3% | -6% | +0% | +20% | 0 |
| 2026-10-08 18:20 | USO | candidate | other | done | 20 | +4% | -1% | +3% | -2% | 0 |
| 2026-10-08 18:05 | BIIB | control | other | done | 20 | +9% | -5% | +6% | +16% | 0 |
| 2026-10-08 18:05 | CNI | control | other | done | 20 | +3% | -0% | +2% | +10% | 0 |
| 2026-10-08 18:05 | NBIS | candidate | other | done | 20 | +6% | -33% | -16% | -36% | 0 |
| 2026-10-08 17:52 | TT | control | other | done | 20 | +3% | -10% | +0% | -13% | 0 |
| 2026-10-08 17:52 | GS | control | other | done | 20 | +6% | -8% | -0% | +5% | 1 |
| 2026-10-08 17:52 | DELL | candidate | other | done | 20 | +4% | -26% | -11% | -35% | 0 |
| 2026-10-08 17:11 | MRK | control | other | done | 20 | +5% | -6% | +5% | +7% | 1 |
| 2026-10-08 17:11 | NVS | control | other | done | 20 | +3% | +1% | +3% | +16% | 0 |
| 2026-10-08 17:11 | ORCL | candidate | other | done | 20 | +6% | -15% | -4% | -9% | 0 |
| 2026-10-08 16:17 | LNC | control | other | done | 20 | +1% | -6% | -2% | +1% | 0 |
| 2026-10-08 16:17 | SM | control | other | done | 20 | +4% | -4% | +2% | -17% | 1 |
| 2026-10-08 16:17 | GME | candidate | other | done | 20 | +11% | -18% | +7% | -1% | 1 |
| 2026-10-08 15:51 | CW | control | other | done | 20 | +2% | -12% | -1% | -11% | 0 |
| 2026-10-08 15:51 | DE | control | other | done | 20 | +2% | -6% | +1% | +5% | 0 |
| 2026-10-08 15:51 | BWET | candidate | other | done | 20 | +2% | -25% | -3% | -33% | 0 |
| 2026-10-08 13:39 | MSI | control | other | done | 20 | +1% | +0% | +1% | +11% | 0 |
| 2026-10-08 13:39 | BIO | control | other | done | 20 | +2% | -7% | -1% | +4% | 0 |
| 2026-10-08 13:39 | META | candidate | other | done | 20 | +7% | -20% | +2% | -13% | 0 |
| 2026-10-08 13:27 | NRG | control | other | done | 20 | +2% | -15% | -6% | -23% | 0 |
| 2026-10-08 13:27 | RVMD | control | other | done | 20 | +1% | -12% | -2% | +1% | 1 |
| 2026-10-08 13:27 | TTWO | candidate | other | done | 20 | +6% | -9% | -1% | +2% | 0 |
| 2026-10-08 13:12 | AWI | control | other | done | 20 | +2% | -9% | +1% | +8% | 0 |
| 2026-10-08 13:12 | CVSA | control | other | done | 20 | +4% | -5% | +2% | -2% | 0 |
| 2026-10-08 13:12 | PLTR | candidate | other | done | 20 | +7% | -13% | +1% | -14% | 0 |
| 2026-10-08 04:07 | EOG | control | other | done | 20 | +7% | -2% | +7% | +2% | 1 |
| 2026-10-08 04:07 | DLR | control | other | done | 20 | +0% | -8% | -5% | +2% | 1 |
| 2026-10-08 04:07 | ADBE | candidate | other | done | 20 | +5% | -5% | +4% | +7% | 0 |
| 2026-10-08 03:01 | HSLV | control | other | done | 20 | +10% | -10% | +0% | -7% | 1 |
| 2026-10-08 03:01 | PLBL | control | low_float_runner | done | 20 | +3% | -9% | -2% | -3% | 2 |
| 2026-10-08 03:01 | KEEL | candidate | other | done | 20 | -2% | -32% | -24% | -37% | 0 |
| 2026-10-07 20:50 | VIK | control | other | done | 20 | +4% | -2% | +3% | +13% | 0 |
| 2026-10-07 20:50 | AMCR | control | other | done | 20 | +3% | +2% | +3% | +18% | 0 |
| 2026-10-07 20:50 | AADX | control | other | done | 20 | +1% | -18% | -4% | -18% | 0 |
| 2026-10-07 20:50 | RVT | control | other | done | 20 | +0% | -7% | -3% | +1% | 0 |
| 2026-10-07 20:50 | SMCI | candidate | other | done | 20 | -2% | -30% | -20% | -34% | 3 |
| 2026-10-07 20:50 | UUUU | candidate | other | done | 20 | -1% | -28% | -19% | -30% | 2 |
| 2026-10-07 20:37 | ABXL | control | other | done | 20 | +0% | -1% | -1% | +1% | 0 |
| 2026-10-07 20:37 | IMPPP | control | other | done | 20 | +0% | -100% | -1% | -1% | 0 |
| 2026-10-07 20:37 | LEVI | candidate | other | done | 20 | +3% | -2% | +2% | +24% | 0 |
| 2026-10-07 19:18 | TTEK | control | other | done | 20 | +4% | -2% | +3% | +21% | 0 |
| 2026-10-07 19:18 | RAL | control | other | done | 20 | +1% | -12% | -1% | -3% | 0 |
| 2026-10-07 19:18 | IREN | candidate | other | done | 20 | +4% | -37% | -10% | -37% | 0 |
| 2026-10-07 17:44 | URI | control | other | done | 20 | +3% | -6% | +2% | +13% | 0 |
| 2026-10-07 17:44 | DJCO | control | other | done | 20 | +4% | -14% | +3% | +1% | 1 |
| 2026-10-07 17:44 | LLY | candidate | other | done | 20 | +1% | -6% | -2% | +18% | 0 |
| 2026-10-07 16:38 | DUKRW | control | low_float_runner | done | 20 | +17% | -49% | -7% | -31% | 0 |
| 2026-10-07 16:38 | MKZR | control | low_float_runner | done | 20 | +8% | -35% | -8% | -28% | 0 |
| 2026-10-07 16:38 | BIYA | candidate | low_float_runner | done | 20 | +37% | -59% | -30% | -42% | 0 |
| 2026-10-07 13:01 | LIN | control | other | done | 20 | +0% | -1% | -0% | +4% | 0 |
| 2026-10-07 13:01 | ADP | control | other | done | 20 | +5% | -0% | +5% | +12% | 0 |
| 2026-10-07 13:01 | GLD | candidate | other | done | 20 | +3% | -5% | +2% | -4% | 0 |
| 2026-10-07 12:34 | SE | control | other | done | 20 | +2% | -26% | +0% | -20% | 1 |
| 2026-10-07 12:34 | AGCO | control | other | done | 20 | -1% | -11% | -7% | -4% | 0 |
| 2026-10-07 12:34 | SOXL | candidate | other | done | 20 | +4% | -43% | -17% | -52% | 0 |
| 2026-10-07 12:08 | LUXE | control | other | done | 20 | +5% | -13% | -3% | +1% | 0 |
| 2026-10-07 12:08 | MLCO | control | other | done | 20 | +2% | -15% | +0% | -1% | 0 |
| 2026-10-07 12:08 | NSLRL | control | other | done | 20 | +0% | -2% | -2% | -1% | 0 |
| 2026-10-07 12:08 | UFCS | control | other | done | 20 | +4% | -4% | +2% | +3% | 0 |
| 2026-10-07 12:08 | BULL | candidate | other | done | 20 | +18% | -13% | +16% | -5% | 1 |
| 2026-10-07 12:08 | SOXS | candidate | other | done | 20 | +31% | -4% | +20% | +72% | 0 |
| 2026-10-07 10:09 | PH | control | other | done | 20 | -1% | -5% | -3% | -4% | 0 |
| 2026-10-07 10:09 | NEU | control | other | done | 20 | +0% | -7% | -3% | -19% | 0 |
| 2026-10-07 10:09 | SNDK | candidate | other | done | 20 | +7% | -26% | -9% | -31% | 0 |
| 2026-10-06 23:59 | MS | control | other | done | 20 | +1% | -9% | -3% | -3% | 1 |
| 2026-10-06 23:59 | ADI | control | other | done | 20 | -1% | -8% | -1% | -0% | 0 |
| 2026-10-06 23:59 | CRWD | candidate | other | done | 20 | -1% | -20% | -6% | -12% | 0 |
| 2026-10-06 19:34 | HUBB | control | other | done | 20 | +1% | -9% | -2% | -11% | 0 |
| 2026-10-06 19:34 | SLAB | control | other | done | 20 | +0% | -1% | -0% | -0% | 0 |
| 2026-10-06 19:34 | AVGO | candidate | other | done | 20 | +1% | -14% | -6% | -15% | 0 |
| 2026-10-06 18:54 | OPY | control | other | done | 20 | +2% | -22% | -9% | -32% | 0 |
| 2026-10-06 18:54 | WDFC | control | other | done | 20 | +1% | -5% | -1% | +11% | 0 |
| 2026-10-06 18:54 | SKHY | candidate | other | done | 20 | +4% | -29% | -12% | -20% | 1 |
| 2026-10-06 18:28 | BANF | control | other | done | 20 | +2% | -4% | +0% | +6% | 0 |
| 2026-10-06 18:28 | HLI | control | other | done | 20 | +2% | -6% | +2% | +14% | 0 |
| 2026-10-06 18:28 | INTC | candidate | other | done | 20 | +3% | -25% | -12% | -48% | 0 |
| 2026-10-06 18:14 | INGM | control | other | done | 20 | +1% | -7% | -2% | -4% | 0 |
| 2026-10-06 18:14 | BRX | control | other | done | 20 | +1% | -3% | +1% | +9% | 0 |
| 2026-10-06 18:14 | OKLO | candidate | other | done | 20 | +1% | -33% | -18% | -40% | 0 |
| 2026-10-06 18:01 | CXT | control | other | done | 20 | +4% | -3% | +3% | +22% | 1 |
| 2026-10-06 18:01 | YETI | control | other | done | 20 | +1% | -5% | -3% | +13% | 0 |
| 2026-10-06 18:01 | PENG | candidate | other | done | 20 | +40% | -37% | +38% | -17% | 2 |
| 2026-10-06 17:21 | GCL | control | other | done | 20 | +23% | -15% | +9% | +16% | 0 |
| 2026-10-06 17:21 | TEAD | control | other | done | 20 | +5% | -35% | -13% | -54% | 0 |
| 2026-10-06 17:21 | CIRC | candidate | other | done | 20 | +59% | -58% | +2% | -49% | 0 |
| 2026-10-06 17:08 | DE | control | other | done | 20 | +2% | -11% | -7% | -2% | 0 |
| 2026-10-06 17:08 | UI | control | other | done | 20 | +7% | -12% | -0% | -13% | 0 |
| 2026-10-06 17:08 | SPY | candidate | other | done | 20 | +0% | -3% | -0% | -4% | 0 |
| 2026-10-06 16:43 | RR | control | other | done | 20 | +4% | -31% | -10% | -50% | 0 |
| 2026-10-06 16:43 | VTEX | control | other | done | 20 | +6% | -12% | +5% | +4% | 0 |
| 2026-10-06 16:43 | RWTO | control | other | done | 20 | +6% | -10% | -3% | +3% | 1 |
| 2026-10-06 16:43 | SPNT | control | other | done | 20 | +3% | -4% | +3% | +5% | 0 |
| 2026-10-06 16:43 | HTZ | candidate | other | done | 20 | +11% | -25% | -8% | -3% | 1 |
| 2026-10-06 16:43 | INFQ | candidate | other | done | 20 | +4% | -36% | -19% | -36% | 0 |
| 2026-10-06 16:15 | EG | control | other | done | 20 | +2% | -3% | +1% | +13% | 0 |
| 2026-10-06 16:15 | SNA | control | other | done | 20 | +0% | -4% | -3% | -2% | 0 |
| 2026-10-06 16:15 | VOO | candidate | other | done | 20 | +0% | -3% | -0% | -4% | 0 |
| 2026-10-06 15:49 | VOD | control | other | done | 20 | +2% | -10% | -7% | -5% | 2 |
| 2026-10-06 15:49 | NWG | control | other | done | 20 | +0% | -5% | -3% | -11% | 3 |
| 2026-10-06 15:49 | NOK | candidate | other | done | 20 | +2% | -20% | -8% | -23% | 1 |
| 2026-10-06 14:55 | GS | control | other | done | 20 | +1% | -5% | -1% | -0% | 1 |
| 2026-10-06 14:55 | NEU | control | other | done | 20 | +2% | -7% | -2% | -17% | 0 |
| 2026-10-06 14:55 | AMD | candidate | other | done | 20 | +1% | -20% | -9% | -28% | 0 |
| 2026-10-06 14:02 | FNV | control | other | done | 20 | +3% | -9% | +2% | -5% | 1 |
| 2026-10-06 14:02 | PCAR | control | other | done | 20 | +0% | -4% | -2% | -6% | 0 |
| 2026-10-06 14:02 | THG | control | other | done | 20 | +1% | -2% | +0% | +12% | 0 |
| 2026-10-06 14:02 | JKHY | control | other | done | 20 | +5% | -3% | +3% | +13% | 0 |
| 2026-10-06 14:02 | MRNA | candidate | other | done | 20 | +15% | -21% | +8% | +12% | 0 |
| 2026-10-06 14:02 | NVDA | candidate | other | done | 20 | +0% | -13% | -7% | -17% | 0 |
| 2026-10-06 13:49 | RYAAY | control | other | done | 20 | +0% | -9% | -5% | -1% | 3 |
| 2026-10-06 13:49 | EW | control | other | done | 20 | +1% | -6% | -1% | +7% | 0 |
| 2026-10-06 13:49 | ARQT | control | other | done | 20 | +8% | -5% | +5% | +25% | 0 |
| 2026-10-06 13:49 | IMTX | control | other | done | 20 | +2% | -14% | -6% | -7% | 0 |
| 2026-10-06 13:49 | CRWV | candidate | other | done | 20 | +4% | -39% | -11% | -44% | 0 |
| 2026-10-06 13:49 | NVAX | candidate | other | done | 20 | +1% | -21% | -4% | -28% | 0 |
| 2026-10-06 13:36 | LOW | control | other | done | 20 | +5% | -3% | +3% | +21% | 0 |
| 2026-10-06 13:36 | SCCO | control | other | done | 20 | +3% | -14% | +2% | -12% | 0 |
| 2026-10-06 13:36 | VRTX | control | other | done | 20 | +2% | -6% | +1% | +10% | 0 |
| 2026-10-06 13:36 | ADI | control | other | done | 20 | +0% | -8% | -4% | -2% | 0 |
| 2026-10-06 13:36 | CEG | candidate | other | done | 20 | +3% | -17% | -3% | -15% | 0 |
| 2026-10-06 13:36 | MRVL | candidate | other | done | 20 | +5% | -25% | -7% | -40% | 0 |
| 2026-10-06 11:49 | REGN | control | other | done | 20 | +5% | -3% | +4% | +32% | 1 |
| 2026-10-06 11:49 | ETN | control | other | done | 20 | +2% | -17% | -2% | -16% | 1 |
| 2026-10-06 11:49 | QQQ | candidate | other | done | 20 | +0% | -7% | -2% | -10% | 0 |
| 2026-10-06 08:17 | LOW | control | other | done | 20 | +5% | -3% | +3% | +21% | 0 |
| 2026-10-06 08:17 | APD | control | other | done | 20 | +2% | -0% | +2% | +13% | 0 |
| 2026-10-06 08:17 | MSTR | candidate | other | done | 20 | +3% | -21% | -7% | -21% | 3 |
| 2026-10-06 00:59 | RJF | control | other | done | 20 | +1% | -6% | -1% | +1% | 0 |
| 2026-10-06 00:59 | ITIC | control | other | done | 20 | +4% | -7% | -1% | -7% | 0 |
| 2026-10-06 00:59 | IWM | candidate | other | done | 20 | +1% | -5% | -2% | -1% | 0 |
| 2026-10-05 23:41 | WDH | control | other | done | 20 | +2% | -5% | -1% | -3% | 0 |
| 2026-10-05 23:41 | INO | control | other | done | 20 | +4% | -33% | -4% | +64% | 1 |
| 2026-10-05 23:41 | ALEC | candidate | other | done | 20 | +14% | -22% | +6% | +10% | 2 |
| 2026-10-05 21:14 | MDGL | control | other | done | 20 | +2% | -12% | -5% | -13% | 0 |
| 2026-10-05 21:14 | WAT | control | other | done | 20 | +3% | -7% | -2% | +2% | 0 |
| 2026-10-05 21:14 | RY | control | other | done | 20 | +1% | -4% | -1% | +5% | 0 |
| 2026-10-05 21:14 | BNY | control | other | done | 20 | +1% | -7% | -1% | +3% | 2 |
| 2026-10-05 21:14 | MSFT | candidate | other | done | 20 | +3% | -5% | +3% | -3% | 0 |
| 2026-10-05 21:14 | QCOM | candidate | other | done | 20 | +1% | -8% | -4% | -11% | 0 |
| 2026-10-05 17:49 | NI | control | other | done | 20 | +3% | -1% | +3% | +12% | 1 |
| 2026-10-05 17:49 | AMRZ | control | other | done | 20 | +1% | -5% | -3% | +11% | 0 |
| 2026-10-05 17:49 | IREN | candidate | other | done | 20 | +5% | -37% | -13% | -40% | 0 |
| 2026-10-05 16:38 | ADI | control | other | done | 20 | +2% | -8% | -2% | +0% | 0 |
| 2026-10-05 16:38 | PWR | control | other | done | 20 | +5% | -19% | +2% | -10% | 0 |
| 2026-10-05 16:38 | DELL | candidate | other | done | 20 | +7% | -26% | +6% | -24% | 0 |
| 2026-10-05 16:24 | SOBO | control | other | done | 20 | +1% | -5% | -2% | +6% | 1 |
| 2026-10-05 16:24 | BEN | control | other | done | 20 | +1% | -10% | -3% | -4% | 0 |
| 2026-10-05 16:24 | GME | candidate | other | done | 20 | +5% | -8% | +4% | -5% | 0 |
| 2026-10-05 15:33 | MPU | control | low_float_runner | done | 20 | +8% | -43% | +2% | -44% | 0 |
| 2026-10-05 15:33 | FIEE | control | low_float_runner | done | 20 | +2% | -17% | +1% | -22% | 0 |
| 2026-10-05 15:33 | VEEA | candidate | low_float_runner | done | 20 | +40% | -46% | +13% | -5% | 2 |
| 2026-10-05 15:18 | SAIA | control | other | done | 20 | +4% | -8% | -2% | +0% | 0 |
| 2026-10-05 15:18 | MYRG | control | other | done | 20 | +8% | -17% | +2% | -8% | 0 |
| 2026-10-05 15:18 | TSM | candidate | other | done | 20 | +1% | -16% | -6% | -16% | 2 |
| 2026-10-05 14:51 | PPG | control | other | done | 20 | +2% | -4% | -1% | +14% | 0 |
| 2026-10-05 14:51 | TEL | control | other | done | 20 | +2% | -7% | -1% | -3% | 1 |
| 2026-10-05 14:51 | SPCX | candidate | other | done | 20 | +6% | -20% | -3% | -19% | 0 |
| 2026-10-05 14:23 | SNN | control | other | done | 20 | +2% | -0% | +1% | +10% | 1 |
| 2026-10-05 14:23 | LTH | control | other | done | 20 | +1% | -5% | -0% | +11% | 0 |
| 2026-10-05 14:23 | APLD | candidate | other | done | 20 | +5% | -32% | -4% | -28% | 1 |
| 2026-10-05 14:09 | RILYL | control | other | done | 20 | -1% | -21% | -12% | -21% | 0 |
| 2026-10-05 14:09 | PFLT | control | other | done | 20 | +1% | -9% | -2% | +0% | 1 |
| 2026-10-05 14:09 | SDEV | candidate | other | done | 20 | +43% | -92% | -78% | -85% | 0 |
| 2026-10-05 13:55 | DTST | control | low_float_runner | done | 20 | +4% | -17% | +0% | -10% | 0 |
| 2026-10-05 13:55 | ARBB | control | low_float_runner | done | 20 | -2% | -13% | -5% | -19% | 0 |
| 2026-10-05 13:55 | PMI | candidate | low_float_runner | done | 20 | +65% | -19% | +54% | +36% | 2 |
| 2026-10-05 04:15 | MMM | control | other | done | 20 | +1% | -3% | -1% | +8% | 0 |
| 2026-10-05 04:15 | STRF | control | other | done | 20 | +1% | -1% | +1% | -1% | 3 |
| 2026-10-05 04:15 | VST | candidate | other | done | 20 | +17% | -18% | +12% | -4% | 0 |
| 2026-10-04 23:23 | BCSF | control | other | done | 20 | +2% | -11% | -4% | -3% | 0 |
| 2026-10-04 23:23 | NCNO | control | other | done | 20 | +8% | -3% | +6% | +21% | 0 |
| 2026-10-04 23:23 | DRTS | candidate | other | done | 20 | +4% | -20% | -1% | -10% | 0 |
