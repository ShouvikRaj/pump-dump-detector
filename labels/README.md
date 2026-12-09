# Stage 4 labels

Updated 2026-12-09T07:43:14Z. Every candidate and control gets the same rule, `label-v1`, written down before any outcome was looked at (docs/stage4.md in the code branch). Sessions count from the flag; returns are against the price at the flag. All rows: `labels/labels.csv`.

- **pump**: up 50% or more within 5 sessions, then down 40% or more from that peak within the next 10
- **real news**: earnings, a completed acquisition, a change of control, bankruptcy or a material agreement that isn't a share sale, filed with the SEC (8-K) between 72 hours before the flag and session 5; it beats pump
- **not pump**: neither, once the windows have closed (10 sessions; 15 after a 50% rise)
- **crash** (a separate label, for the avoid signal): a close 40% or more below the flag price within 10 sessions

| Archetype | Role | Pump | Real news | Not pump | Crash | Pending | Unknown |
|---|---|---|---|---|---|---|---|
| low float runner | candidate | 1 | 4 | 12 | 8 of 18 (44%) | 1 | 0 |
| low float runner | control | 1 | 5 | 46 | 6 of 52 (12%) | 2 | 0 |
| otc penny | candidate | 0 | 0 | 1 | 0 of 1 (0%) | 0 | 0 |
| otc penny | control | 0 | 0 | 2 | 0 of 2 (0%) | 0 | 0 |
| other | candidate | 8 | 142 | 352 | 28 of 494 (6%) | 50 | 0 |
| other | control | 1 | 165 | 802 | 3 of 967 (0%) | 117 | 0 |
| unknown | candidate | 0 | 0 | 0 | - | 0 | 5 |

Crash counts the snapshots whose crash label has settled.
87 of the labeled candidates were flagged in Stage 1's warm-up week (`warmup = 1`), when part of the chatter baseline was backfilled.

## Labeled so far

| Flagged (UTC) | Ticker | Role | Archetype | Label | Crash | Peak, 5 sessions | Drop from peak | Lowest close, 10 sessions | News filings |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 00:53 | CRM | candidate | other | real news |  |  |  |  | 8-K 2026-12-02T21:06 2.02,9.01 (news) |
| 2026-12-02 00:40 | RBRK | candidate | other | real news |  | +24% |  |  | 8-K 2026-11-30T21:09 2.02,9.01 (news) |
| 2026-12-01 21:53 | MRVL | candidate | other | real news |  | +11% |  |  | 8-K 2026-12-01T21:06 2.02,9.01 (news) |
| 2026-12-01 21:53 | CRDO | candidate | other | real news |  | +9% |  |  | 8-K 2026-12-01T21:11 2.02,9.01 (news) |
| 2026-12-01 00:44 | DG | control | other | real news |  | +2% |  |  | 8-K 2026-12-03T11:54 2.02,5.02,7.01,9.01 (news) |
| 2026-11-26 00:54 | VTI | candidate | other | not pump |  | +3% |  |  |  |
| 2026-11-26 00:44 | SOXS | candidate | other | not pump |  | +5% |  |  |  |
| 2026-11-26 00:44 | SOXL | candidate | other | not pump |  | +46% |  |  |  |
| 2026-11-25 21:55 | SGOV | candidate | other | not pump |  | +0% |  |  |  |
| 2026-11-24 21:15 | DELL | candidate | other | real news |  | +25% |  |  | 8-K 2026-11-24T21:09 2.02,9.01 (news) |
| 2026-11-24 00:45 | SOAR | candidate | other | not pump | no | +7% |  | -3% | 8-K 2026-11-23T15:40 8.01,9.01 |
| 2026-11-24 00:45 | NYT | candidate | other | not pump | no | +7% |  | +2% |  |
| 2026-11-24 00:45 | MSS | candidate | low float runner | not pump | no | +11% |  | -27% | 8-K 2026-11-21T01:00 3.01,5.02,9.01; 8-K 2026-11-27T21:01 3.01,7.01,9.01 |
| 2026-11-24 00:45 | IVVD | candidate | other | not pump | no | +34% |  | +9% | 8-K 2026-11-23T13:32 8.01,9.01 |
| 2026-11-24 00:45 | HPE | candidate | other | real news | no | +5% |  | -10% | 8-K 2026-11-23T21:12 2.02,7.01,9.01 (news) |
| 2026-11-24 00:45 | DJT | candidate | other | not pump | no | +24% |  | -16% | 8-K 2026-11-30T21:19 1.01,1.02,2.03,7.01,9.01; 8-K/A 2026-12-01T13:46 7.01,9.01 |
| 2026-11-24 00:45 | VHUB | control | other | not pump | no | +36% |  | -8% |  |
| 2026-11-24 00:45 | TTC | control | other | not pump | no | +3% |  | +0% |  |
| 2026-11-24 00:45 | TRP | control | other | not pump | no | +6% |  | +0% |  |
| 2026-11-24 00:45 | MNKD | control | other | not pump | no | +5% |  | +0% |  |
| 2026-11-24 00:45 | LAB | control | other | not pump | no | +9% |  | -10% | 8-K 2026-11-25T13:25 3.03,5.03,7.01,9.01 |
| 2026-11-24 00:45 | HTLM | control | other | not pump | no | +12% |  | -8% | 8-K/6-K 2026-11-23T14:00 no items |
| 2026-11-24 00:45 | FUTU | control | other | not pump | no | +5% |  | -2% |  |
| 2026-11-24 00:45 | FINV | control | other | not pump | no | +14% |  | -3% | 6-K 2026-11-27T13:59 no items |
| 2026-11-24 00:45 | EQT | control | other | not pump | no | +10% |  | +2% |  |
| 2026-11-24 00:45 | ENLV | control | low float runner | not pump | yes | +42% |  | -41% | 8-K/6-K 2026-11-23T13:00 no items; 6-K 2026-11-30T13:03 no items |
| 2026-11-24 00:45 | DYAI | control | other | not pump | no | +0% |  | -22% |  |
| 2026-11-24 00:45 | ADGM | control | low float runner | not pump | no | -2% |  | -36% |  |
| 2026-11-23 00:51 | SMCI | candidate | other | not pump | no | +19% | -21% | +2% |  |
| 2026-11-23 00:51 | RF | control | other | not pump | no | +5% |  | -2% |  |
| 2026-11-23 00:51 | JHX | control | other | not pump | no | +11% |  | +2% |  |
| 2026-11-22 00:48 | NYT | candidate | other | not pump | no | +6% |  | -0% |  |
| 2026-11-22 00:48 | MSTR | candidate | other | not pump | no | +15% | -33% | -19% | 8-K 2026-11-23T13:00 7.01,8.01; 8-K 2026-11-30T13:00 7.01,8.01 |
| 2026-11-22 00:48 | TRMB | control | other | not pump | no | +10% |  | +6% |  |
| 2026-11-22 00:48 | RYAAY | control | other | not pump | no | +7% |  | +2% |  |
| 2026-11-22 00:48 | HONA | control | other | not pump | no | +13% |  | +3% |  |
| 2026-11-22 00:48 | DT | control | other | not pump | no | +9% |  | +4% | 8-K 2026-11-30T13:06 5.02,7.01,9.01 |
| 2026-11-21 03:02 | ASML | candidate | other | not pump | no | +10% | -13% | +1% |  |
| 2026-11-21 03:02 | GHC | control | other | not pump | no | +2% |  | -0% |  |
| 2026-11-21 03:02 | ESLT | control | other | not pump | no | +7% |  | +1% |  |
| 2026-11-21 00:55 | VOO | candidate | other | not pump | no | +5% |  | +3% |  |
| 2026-11-21 00:55 | CRWD | candidate | other | real news | no | +8% |  | -4% | 8-K 2026-11-23T11:04 2.02,9.01 (news); 8-K 2026-11-23T11:15 1.01,7.01,9.01 (news) |
| 2026-11-21 00:55 | WWD | control | other | real news | no | +9% | -8% | +4% | 8-K 2026-11-18T21:00 2.02,9.01 (news) |
| 2026-11-21 00:55 | SPOT | control | other | not pump | no | +9% |  | +1% |  |
| 2026-11-21 00:55 | SCCO | control | other | not pump | no | +8% |  | +0% |  |
| 2026-11-21 00:55 | GILD | control | other | not pump | no | +8% |  | +2% |  |
| 2026-11-21 00:46 | VWAV | candidate | other | not pump | yes | +19% | -96% | -94% | 8-K 2026-11-20T22:03 5.02,5.03,5.07,9.01; 8-K 2026-11-27T19:33 1.01,8.01,9.01 |
| 2026-11-21 00:46 | SNDK | candidate | other | not pump | no | +22% | -32% | -9% | 8-K 2026-11-19T22:10 5.03,9.01 |
| 2026-11-21 00:46 | OGEN | control | other | not pump | no | +2% | -38% | -32% | 8-K 2026-11-25T22:15 3.03,8.01,9.01 |
| 2026-11-21 00:46 | NDAQ | control | other | not pump | no | +7% |  | +2% | 8-K 2026-11-18T21:05 5.02 |

1497 older rows are in `labels/labels.csv`.
