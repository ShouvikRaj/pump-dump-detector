# Stage 4 labels

Updated 2026-12-18T02:26:57Z. Every candidate and control gets the same rule, `label-v1`, written down before any outcome was looked at (docs/stage4.md in the code branch). Sessions count from the flag; returns are against the price at the flag. All rows: `labels/labels.csv`.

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
| other | candidate | 9 | 147 | 388 | 29 of 534 (5%) | 37 | 0 |
| other | control | 1 | 167 | 881 | 3 of 1046 (0%) | 93 | 0 |
| unknown | candidate | 0 | 0 | 0 | - | 0 | 5 |

Crash counts the snapshots whose crash label has settled.
87 of the labeled candidates were flagged in Stage 1's warm-up week (`warmup = 1`), when part of the chatter baseline was backfilled.

## Labeled so far

| Flagged (UTC) | Ticker | Role | Archetype | Label | Crash | Peak, 5 sessions | Drop from peak | Lowest close, 10 sessions | News filings |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-14 21:43 | ORCL | candidate | other | real news |  |  |  |  | 8-K 2026-12-14T21:15 2.02,8.01,9.01 (news) |
| 2026-12-12 01:34 | LEN | control | other | real news |  |  |  |  | 8-K 2026-12-16T21:34 2.02,9.01 (news) |
| 2026-12-11 03:05 | TQQQ | candidate | other | not pump |  | +18% |  |  |  |
| 2026-12-11 00:50 | SGOV | candidate | other | not pump |  | +0% |  |  |  |
| 2026-12-11 00:50 | AVGO | candidate | other | real news |  | +22% |  |  | 8-K 2026-12-09T21:17 2.02,8.01,9.01 (news) |
| 2026-12-10 00:39 | GME | candidate | other | real news |  | +1% |  |  | 8-K 2026-12-08T21:52 2.02,7.01,9.01 (news); 8-K 2026-12-10T21:25 8.01,9.01; 8-K 2026-12-15T11:42 8.01,9.01 |
| 2026-12-08 00:47 | LULU | candidate | other | real news |  | +4% |  |  | 8-K 2026-12-08T21:08 2.02,8.01,9.01 (news) |
| 2026-12-05 00:55 | VOO | candidate | other | not pump |  | +0% |  |  |  |
| 2026-12-05 00:55 | SOXS | candidate | other | not pump |  | +13% |  |  |  |
| 2026-12-05 00:55 | SCHD | candidate | other | not pump |  | +1% |  |  |  |
| 2026-12-05 00:55 | AVGO | candidate | other | real news |  | +13% |  |  | 8-K 2026-12-09T21:17 2.02,8.01,9.01 (news) |
| 2026-12-05 00:55 | CASY | control | other | real news |  | +6% |  |  | 8-K 2026-12-08T21:30 2.02,9.01 (news); 8-K 2026-12-10T22:16 5.04,9.01 |
| 2026-12-04 23:12 | VTI | candidate | other | not pump |  | +0% |  |  |  |
| 2026-12-04 20:23 | ORCL | candidate | other | not pump | no | +7% |  | -3% |  |
| 2026-12-04 20:23 | SHEL | control | other | not pump | no | +2% |  | -9% |  |
| 2026-12-04 20:23 | MRK | control | other | not pump | no | +2% |  | -7% | 8-K 2026-12-04T21:11 5.02 |
| 2026-12-04 00:41 | MSTR | candidate | other | not pump | no | -1% |  | -26% | 8-K 2026-12-07T13:00 7.01,8.01 |
| 2026-12-04 00:41 | LAES | candidate | other | not pump | no | +14% |  | -17% | 8-K/6-K 2026-12-03T15:13 no items; 6-K 2026-12-04T14:35 no items; 6-K 2026-12-09T21:52 no items |
| 2026-12-04 00:41 | IONQ | candidate | other | not pump | no | +5% |  | -17% |  |
| 2026-12-04 00:41 | ECC | candidate | other | not pump | no | +0% |  | -14% |  |
| 2026-12-04 00:41 | WB | control | other | not pump | no | +0% |  | -3% |  |
| 2026-12-04 00:41 | VYLR | control | other | not pump | no | +2% |  | -7% |  |
| 2026-12-04 00:41 | VTEX | control | other | not pump | no | +5% |  | -2% | 8-K/6-K 2026-12-02T13:30 no items |
| 2026-12-04 00:41 | SGML | control | other | not pump | no | +1% |  | -24% | 8-K/6-K 2026-12-01T15:56 no items; 6-K 2026-12-08T14:40 no items |
| 2026-12-04 00:41 | ROIV | control | other | not pump | no | -0% |  | -11% | 8-K 2026-12-09T13:38 7.01,9.01 |
| 2026-12-04 00:41 | PONY | control | other | not pump | no | +1% |  | -16% | 6-K 2026-12-04T21:01 no items |
| 2026-12-04 00:41 | EXEL | control | other | not pump | no | +1% |  | -5% |  |
| 2026-12-04 00:41 | BEN | control | other | not pump | no | +0% |  | -14% |  |
| 2026-12-03 00:53 | CRM | candidate | other | real news | no | +10% |  | -9% | 8-K 2026-12-02T21:06 2.02,9.01 (news) |
| 2026-12-03 00:53 | ASML | candidate | other | not pump | no | +6% | -10% | -4% |  |
| 2026-12-03 00:53 | UI | control | other | not pump | no | +6% |  | +0% | 8-K 2026-12-04T21:55 5.02,5.07 |
| 2026-12-03 00:53 | NET | control | other | not pump | no | +18% | -21% | -6% |  |
| 2026-12-03 00:53 | MRSH | control | other | not pump | no | +3% |  | -4% |  |
| 2026-12-03 00:53 | MPWR | control | other | not pump | no | +8% | -13% | -5% |  |
| 2026-12-03 00:46 | ALAB | candidate | other | not pump | no | +8% | -22% | -13% |  |
| 2026-12-03 00:46 | TROW | control | other | not pump | no | +1% |  | -12% |  |
| 2026-12-03 00:46 | DLR | control | other | not pump | no | +1% | -7% | -6% |  |
| 2026-12-02 01:39 | AMZN | candidate | other | not pump | no | +1% | -8% | -5% | 8-K 2026-12-04T22:05 8.01,9.01 |
| 2026-12-02 01:39 | IESC | control | other | not pump | no | +4% | -19% | -16% |  |
| 2026-12-02 01:39 | ALGN | control | other | not pump | no | +0% | -13% | -12% |  |
| 2026-12-02 00:46 | RDDT | candidate | other | not pump | no | +4% |  | -4% |  |
| 2026-12-02 00:46 | TSN | control | other | not pump | no | +5% |  | +2% |  |
| 2026-12-02 00:46 | RVTY | control | other | not pump | no | +4% | -9% | -4% |  |
| 2026-12-02 00:40 | USO | candidate | other | not pump | no | +2% | -13% | -11% | 8-K 2026-11-30T20:24 7.01,9.01 |
| 2026-12-02 00:40 | SLS | candidate | other | not pump | no | +11% |  | -32% |  |
| 2026-12-02 00:40 | RBRK | candidate | other | real news | no | +24% |  | +1% | 8-K 2026-11-30T21:09 2.02,9.01 (news) |
| 2026-12-02 00:40 | PLTR | candidate | other | not pump | no | +3% |  | -3% |  |
| 2026-12-02 00:40 | MSFT | candidate | other | not pump | no | +0% | -12% | -11% |  |
| 2026-12-02 00:40 | JEM | candidate | other | pump | yes | +122% | -99% | -97% | 8-K/6-K 2026-12-01T11:15 no items; 6-K 2026-12-02T11:09 no items; 6-K 2026-12-03T11:20 no items; 6-K 2026-12-03T15:30 no items |
| 2026-12-02 00:40 | IREN | candidate | other | not pump | no | +10% | -36% | -26% | 8-K 2026-12-01T21:01 5.07,9.01 |

1623 older rows are in `labels/labels.csv`.
