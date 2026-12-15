# Stage 4 labels

Updated 2026-12-15T23:33:15Z. Every candidate and control gets the same rule, `label-v1`, written down before any outcome was looked at (docs/stage4.md in the code branch). Sessions count from the flag; returns are against the price at the flag. All rows: `labels/labels.csv`.

- **pump**: up 50% or more within 5 sessions, then down 40% or more from that peak within the next 10
- **real news**: earnings, a completed acquisition, a change of control, bankruptcy or a material agreement that isn't a share sale, filed with the SEC (8-K) between 72 hours before the flag and session 5; it beats pump
- **not pump**: neither, once the windows have closed (10 sessions; 15 after a 50% rise)
- **crash** (a separate label, for the avoid signal): a close 40% or more below the flag price within 10 sessions

| Archetype | Role | Pump | Real news | Not pump | Crash | Pending | Unknown |
|---|---|---|---|---|---|---|---|
| low float runner | candidate | 1 | 4 | 13 | 9 of 19 (47%) | 2 | 0 |
| low float runner | control | 1 | 5 | 48 | 6 of 54 (11%) | 5 | 0 |
| otc penny | candidate | 0 | 0 | 1 | 0 of 1 (0%) | 0 | 0 |
| otc penny | control | 0 | 0 | 2 | 0 of 2 (0%) | 0 | 0 |
| other | candidate | 8 | 147 | 378 | 28 of 525 (5%) | 38 | 0 |
| other | control | 1 | 166 | 865 | 3 of 1030 (0%) | 90 | 0 |
| unknown | candidate | 0 | 0 | 0 | - | 0 | 5 |

Crash counts the snapshots whose crash label has settled.
87 of the labeled candidates were flagged in Stage 1's warm-up week (`warmup = 1`), when part of the chatter baseline was backfilled.

## Labeled so far

| Flagged (UTC) | Ticker | Role | Archetype | Label | Crash | Peak, 5 sessions | Drop from peak | Lowest close, 10 sessions | News filings |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-14 21:43 | ORCL | candidate | other | real news |  |  |  |  | 8-K 2026-12-14T21:15 2.02,8.01,9.01 (news) |
| 2026-12-11 00:50 | AVGO | candidate | other | real news |  |  |  |  | 8-K 2026-12-09T21:17 2.02,8.01,9.01 (news) |
| 2026-12-10 00:39 | GME | candidate | other | real news |  |  |  |  | 8-K 2026-12-08T21:52 2.02,7.01,9.01 (news); 8-K 2026-12-10T21:25 8.01,9.01; 8-K 2026-12-15T11:42 8.01,9.01 |
| 2026-12-08 00:47 | LULU | candidate | other | real news |  | +4% |  |  | 8-K 2026-12-08T21:08 2.02,8.01,9.01 (news) |
| 2026-12-05 00:55 | VOO | candidate | other | not pump |  | +0% |  |  |  |
| 2026-12-05 00:55 | SOXS | candidate | other | not pump |  | +13% |  |  |  |
| 2026-12-05 00:55 | SCHD | candidate | other | not pump |  | +1% |  |  |  |
| 2026-12-05 00:55 | AVGO | candidate | other | real news |  | +13% |  |  | 8-K 2026-12-09T21:17 2.02,8.01,9.01 (news) |
| 2026-12-05 00:55 | CASY | control | other | real news |  | +6% |  |  | 8-K 2026-12-08T21:30 2.02,9.01 (news); 8-K 2026-12-10T22:16 5.04,9.01 |
| 2026-12-04 23:12 | VTI | candidate | other | not pump |  | +0% |  |  |  |
| 2026-12-03 00:53 | CRM | candidate | other | real news |  | +10% |  |  | 8-K 2026-12-02T21:06 2.02,9.01 (news) |
| 2026-12-02 01:39 | AMZN | candidate | other | not pump | no | +1% |  | -5% | 8-K 2026-12-04T22:05 8.01,9.01 |
| 2026-12-02 01:39 | IESC | control | other | not pump | no | +4% |  | -16% |  |
| 2026-12-02 01:39 | ALGN | control | other | not pump | no | +0% |  | -12% |  |
| 2026-12-02 00:46 | RDDT | candidate | other | not pump | no | +4% |  | -4% |  |
| 2026-12-02 00:46 | TSN | control | other | not pump | no | +5% |  | +2% |  |
| 2026-12-02 00:46 | RVTY | control | other | not pump | no | +4% |  | -4% |  |
| 2026-12-02 00:40 | USO | candidate | other | not pump | no | +2% |  | -11% | 8-K 2026-11-30T20:24 7.01,9.01 |
| 2026-12-02 00:40 | SLS | candidate | other | not pump | no | +11% |  | -32% |  |
| 2026-12-02 00:40 | RBRK | candidate | other | real news | no | +24% |  | +1% | 8-K 2026-11-30T21:09 2.02,9.01 (news) |
| 2026-12-02 00:40 | PLTR | candidate | other | not pump | no | +3% |  | -3% |  |
| 2026-12-02 00:40 | MSFT | candidate | other | not pump | no | +0% |  | -11% |  |
| 2026-12-02 00:40 | IREN | candidate | other | not pump | no | +10% |  | -26% | 8-K 2026-12-01T21:01 5.07,9.01 |
| 2026-12-02 00:40 | INTC | candidate | other | not pump | no | +4% |  | -17% |  |
| 2026-12-02 00:40 | AVGO | candidate | other | not pump | no | +2% |  | -9% |  |
| 2026-12-02 00:40 | WIX | control | other | not pump | no | +1% |  | -11% |  |
| 2026-12-02 00:40 | SOHU | control | other | not pump | no | +3% |  | -1% |  |
| 2026-12-02 00:40 | RPT | control | other | not pump | no | +1% |  | -7% |  |
| 2026-12-02 00:40 | PRAX | control | other | not pump | no | +5% |  | -7% |  |
| 2026-12-02 00:40 | POOL | control | other | not pump | no | +5% |  | -5% |  |
| 2026-12-02 00:40 | PG | control | other | not pump | no | +4% |  | +0% |  |
| 2026-12-02 00:40 | NCLH | control | other | not pump | no | +3% |  | -6% |  |
| 2026-12-02 00:40 | MRK | control | other | not pump | no | +5% |  | -4% | 8-K 2026-12-04T21:11 5.02 |
| 2026-12-02 00:40 | LOAR | control | other | not pump | no | +8% |  | +1% |  |
| 2026-12-02 00:40 | HOMB | control | other | not pump | no | +1% |  | -12% |  |
| 2026-12-02 00:40 | FSLY | control | other | not pump | no | +18% |  | -2% |  |
| 2026-12-02 00:40 | FHN | control | other | not pump | no | +0% |  | -11% |  |
| 2026-12-02 00:40 | DAC | control | other | not pump | no | +7% |  | -3% |  |
| 2026-12-02 00:40 | CI | control | other | not pump | no | +4% |  | -7% | 8-K 2026-12-07T21:15 5.02 |
| 2026-12-02 00:40 | CHKP | control | other | not pump | no | +13% |  | -1% |  |
| 2026-12-02 00:40 | CASH | control | other | not pump | no | +2% |  | -11% |  |
| 2026-12-02 00:40 | APD | control | other | not pump | no | +3% |  | -10% | 8-K 2026-12-04T13:15 5.02,9.01 |
| 2026-12-02 00:40 | AKAM | control | other | not pump | no | +20% |  | -1% |  |
| 2026-12-01 21:53 | MRVL | candidate | other | real news | no | +11% |  | -3% | 8-K 2026-12-01T21:06 2.02,9.01 (news) |
| 2026-12-01 21:53 | CRDO | candidate | other | real news | no | +9% |  | -23% | 8-K 2026-12-01T21:11 2.02,9.01 (news) |
| 2026-12-01 21:53 | LNT | control | other | not pump | no | +3% |  | -5% |  |
| 2026-12-01 21:53 | L | control | other | not pump | no | +1% |  | -6% |  |
| 2026-12-01 21:53 | CI | control | other | not pump | no | +4% |  | -7% | 8-K 2026-12-07T21:15 5.02 |
| 2026-12-01 21:53 | BNS | control | other | not pump | no | +1% |  | -8% | 6-K 2026-12-02T13:23 no items |
| 2026-12-01 17:14 | CBRS | candidate | other | not pump | no | +6% |  | -22% |  |

1595 older rows are in `labels/labels.csv`.
