# Stage 4 labels

Updated 2026-12-12T12:20:34Z. Every candidate and control gets the same rule, `label-v1`, written down before any outcome was looked at (docs/stage4.md in the code branch). Sessions count from the flag; returns are against the price at the flag. All rows: `labels/labels.csv`.

- **pump**: up 50% or more within 5 sessions, then down 40% or more from that peak within the next 10
- **real news**: earnings, a completed acquisition, a change of control, bankruptcy or a material agreement that isn't a share sale, filed with the SEC (8-K) between 72 hours before the flag and session 5; it beats pump
- **not pump**: neither, once the windows have closed (10 sessions; 15 after a 50% rise)
- **crash** (a separate label, for the avoid signal): a close 40% or more below the flag price within 10 sessions

| Archetype | Role | Pump | Real news | Not pump | Crash | Pending | Unknown |
|---|---|---|---|---|---|---|---|
| low float runner | candidate | 1 | 4 | 13 | 8 of 18 (44%) | 2 | 0 |
| low float runner | control | 1 | 5 | 48 | 6 of 54 (11%) | 5 | 0 |
| otc penny | candidate | 0 | 0 | 1 | 0 of 1 (0%) | 0 | 0 |
| otc penny | control | 0 | 0 | 2 | 0 of 2 (0%) | 0 | 0 |
| other | candidate | 8 | 146 | 361 | 28 of 505 (6%) | 53 | 0 |
| other | control | 1 | 166 | 824 | 3 of 988 (0%) | 125 | 0 |
| unknown | candidate | 0 | 0 | 0 | - | 0 | 5 |

Crash counts the snapshots whose crash label has settled.
87 of the labeled candidates were flagged in Stage 1's warm-up week (`warmup = 1`), when part of the chatter baseline was backfilled.

## Labeled so far

| Flagged (UTC) | Ticker | Role | Archetype | Label | Crash | Peak, 5 sessions | Drop from peak | Lowest close, 10 sessions | News filings |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-11 00:50 | AVGO | candidate | other | real news |  |  |  |  | 8-K 2026-12-09T21:17 2.02,8.01,9.01 (news) |
| 2026-12-10 00:39 | GME | candidate | other | real news |  |  |  |  | 8-K 2026-12-08T21:52 2.02,7.01,9.01 (news); 8-K 2026-12-10T21:25 8.01,9.01 |
| 2026-12-08 00:47 | LULU | candidate | other | real news |  |  |  |  | 8-K 2026-12-08T21:08 2.02,8.01,9.01 (news) |
| 2026-12-05 00:55 | VOO | candidate | other | not pump |  | +0% |  |  |  |
| 2026-12-05 00:55 | SOXS | candidate | other | not pump |  | +13% |  |  |  |
| 2026-12-05 00:55 | SCHD | candidate | other | not pump |  | +1% |  |  |  |
| 2026-12-05 00:55 | AVGO | candidate | other | real news |  | +13% |  |  | 8-K 2026-12-09T21:17 2.02,8.01,9.01 (news) |
| 2026-12-05 00:55 | CASY | control | other | real news |  | +6% |  |  | 8-K 2026-12-08T21:30 2.02,9.01 (news); 8-K 2026-12-10T22:16 5.04,9.01 |
| 2026-12-04 23:12 | VTI | candidate | other | not pump |  | +0% |  |  |  |
| 2026-12-03 00:53 | CRM | candidate | other | real news |  | +10% |  |  | 8-K 2026-12-02T21:06 2.02,9.01 (news) |
| 2026-12-02 00:40 | RBRK | candidate | other | real news |  | +24% |  |  | 8-K 2026-11-30T21:09 2.02,9.01 (news) |
| 2026-12-01 21:53 | MRVL | candidate | other | real news |  | +11% |  |  | 8-K 2026-12-01T21:06 2.02,9.01 (news) |
| 2026-12-01 21:53 | CRDO | candidate | other | real news |  | +9% |  |  | 8-K 2026-12-01T21:11 2.02,9.01 (news) |
| 2026-12-01 00:44 | DG | control | other | real news |  | +2% |  |  | 8-K 2026-12-03T11:54 2.02,5.02,7.01,9.01 (news) |
| 2026-11-30 18:54 | DSX | control | other | not pump | no | +5% |  | -1% | 6-K 2026-12-03T21:07 no items |
| 2026-11-30 18:54 | CERS | control | other | not pump | no | +14% |  | +3% | 8-K 2026-12-03T22:01 5.02 |
| 2026-11-30 15:22 | TSLA | candidate | other | not pump | no | +6% |  | -15% | 8-K 2026-12-04T02:36 5.07 |
| 2026-11-30 15:22 | NOC | control | other | not pump | no | +7% |  | -1% | 8-K 2026-11-30T21:31 5.02,9.01 |
| 2026-11-30 15:22 | ALX | control | other | not pump | no | +1% |  | -4% |  |
| 2026-11-28 00:38 | SAP | candidate | other | not pump | no | -1% |  | -8% |  |
| 2026-11-28 00:38 | SYK | control | other | not pump | no | +0% |  | -12% |  |
| 2026-11-28 00:38 | ISRG | control | other | not pump | no | +0% |  | -8% |  |
| 2026-11-26 00:54 | VTI | candidate | other | not pump | no | +3% |  | -2% |  |
| 2026-11-26 00:54 | META | candidate | other | not pump | no | +7% |  | +2% | 8-K 2026-11-23T21:54 8.01 |
| 2026-11-26 00:54 | AAPL | candidate | other | not pump | no | +1% | -6% | -4% |  |
| 2026-11-26 00:54 | WWD | control | other | not pump | no | +9% |  | +2% |  |
| 2026-11-26 00:54 | WAB | control | other | not pump | no | +6% |  | -2% |  |
| 2026-11-26 00:54 | STLD | control | other | not pump | no | +6% |  | -2% |  |
| 2026-11-26 00:54 | MMM | control | other | not pump | no | +2% |  | -3% |  |
| 2026-11-26 00:54 | MEDP | control | other | not pump | no | +5% |  | -1% |  |
| 2026-11-26 00:54 | HON | control | other | not pump | no | +6% |  | +1% | 8-K 2026-11-30T12:09 5.02,7.01,9.01 |
| 2026-11-26 00:44 | SOXS | candidate | other | not pump | no | +5% | -39% | -35% |  |
| 2026-11-26 00:44 | SOXL | candidate | other | not pump | no | +46% |  | -9% |  |
| 2026-11-26 00:44 | NRSN | candidate | low float runner | not pump | yes | +12% | -63% | -58% | 6-K 2026-11-30T13:30 no items; 6-K 2026-12-01T13:30 no items |
| 2026-11-26 00:44 | SEPN | control | other | not pump | no | +17% |  | +2% |  |
| 2026-11-26 00:44 | REVB | control | low float runner | not pump | no | +5% | -18% | -12% |  |
| 2026-11-26 00:44 | PACS | control | other | not pump | no | +4% |  | -1% |  |
| 2026-11-26 00:44 | OCFC | control | other | not pump | no | +1% |  | -8% |  |
| 2026-11-26 00:44 | INTS | control | low float runner | not pump | no | +9% |  | -2% |  |
| 2026-11-26 00:44 | EXE | control | other | not pump | no | +2% |  | -4% |  |
| 2026-11-25 21:55 | SGOV | candidate | other | not pump | no | +0% |  | -0% |  |
| 2026-11-25 21:55 | BILL | control | other | not pump | no | +1% |  | +0% |  |
| 2026-11-25 21:55 | ATRC | control | other | not pump | no | -3% | -8% | -8% |  |
| 2026-11-25 00:43 | BENF | candidate | other | not pump | no | +49% | -60% | -33% | 8-K 2026-11-24T12:45 7.01,8.01,9.01 |
| 2026-11-25 00:43 | OBAI | control | other | not pump | yes | +0% | -74% | -58% | 8-K 2026-11-23T21:05 5.03,9.01 |
| 2026-11-25 00:43 | BMR | control | other | not pump | no | +39% |  | -3% |  |
| 2026-11-24 21:15 | DELL | candidate | other | real news | no | +25% |  | +3% | 8-K 2026-11-24T21:09 2.02,9.01 (news) |
| 2026-11-24 21:15 | HCA | control | other | not pump | no | +5% | -11% | -5% |  |
| 2026-11-24 21:15 | ETN | control | other | not pump | no | +12% |  | -0% |  |
| 2026-11-24 00:45 | SOAR | candidate | other | not pump | no | +7% |  | -3% | 8-K 2026-11-23T15:40 8.01,9.01 |

1536 older rows are in `labels/labels.csv`.
