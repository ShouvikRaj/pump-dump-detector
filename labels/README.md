# Stage 4 labels

Updated 2026-12-05T23:27:32Z. Every candidate and control gets the same rule, `label-v1`, written down before any outcome was looked at (docs/stage4.md in the code branch). Sessions count from the flag; returns are against the price at the flag. All rows: `labels/labels.csv`.

- **pump**: up 50% or more within 5 sessions, then down 40% or more from that peak within the next 10
- **real news**: earnings, a completed acquisition, a change of control, bankruptcy or a material agreement that isn't a share sale, filed with the SEC (8-K) between 72 hours before the flag and session 5; it beats pump
- **not pump**: neither, once the windows have closed (10 sessions; 15 after a 50% rise)
- **crash** (a separate label, for the avoid signal): a close 40% or more below the flag price within 10 sessions

| Archetype | Role | Pump | Real news | Not pump | Crash | Pending | Unknown |
|---|---|---|---|---|---|---|---|
| low float runner | candidate | 1 | 4 | 11 | 8 of 17 (47%) | 2 | 0 |
| low float runner | control | 1 | 5 | 44 | 5 of 50 (10%) | 4 | 0 |
| otc penny | candidate | 0 | 0 | 1 | 0 of 1 (0%) | 0 | 0 |
| otc penny | control | 0 | 0 | 2 | 0 of 2 (0%) | 0 | 0 |
| other | candidate | 8 | 142 | 342 | 28 of 482 (6%) | 54 | 0 |
| other | control | 1 | 165 | 776 | 3 of 940 (0%) | 131 | 0 |
| unknown | candidate | 0 | 0 | 0 | - | 0 | 5 |

Crash counts the snapshots whose crash label has settled.
87 of the labeled candidates were flagged in Stage 1's warm-up week (`warmup = 1`), when part of the chatter baseline was backfilled.

## Labeled so far

| Flagged (UTC) | Ticker | Role | Archetype | Label | Crash | Peak, 5 sessions | Drop from peak | Lowest close, 10 sessions | News filings |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 00:53 | CRM | candidate | other | real news |  |  |  |  | 8-K 2026-12-02T21:06 2.02,9.01 (news) |
| 2026-12-02 00:40 | RBRK | candidate | other | real news |  |  |  |  | 8-K 2026-11-30T21:09 2.02,9.01 (news) |
| 2026-12-01 21:53 | MRVL | candidate | other | real news |  |  |  |  | 8-K 2026-12-01T21:06 2.02,9.01 (news) |
| 2026-12-01 21:53 | CRDO | candidate | other | real news |  |  |  |  | 8-K 2026-12-01T21:11 2.02,9.01 (news) |
| 2026-12-01 00:44 | DG | control | other | real news |  |  |  |  | 8-K 2026-12-03T11:54 2.02,5.02,7.01,9.01 (news) |
| 2026-11-26 00:54 | VTI | candidate | other | not pump |  | +3% |  |  |  |
| 2026-11-26 00:44 | SOXS | candidate | other | not pump |  | +5% |  |  |  |
| 2026-11-26 00:44 | SOXL | candidate | other | not pump |  | +46% |  |  |  |
| 2026-11-25 21:55 | SGOV | candidate | other | not pump |  | +0% |  |  |  |
| 2026-11-24 21:15 | DELL | candidate | other | real news |  | +25% |  |  | 8-K 2026-11-24T21:09 2.02,9.01 (news) |
| 2026-11-24 00:45 | HPE | candidate | other | real news |  | +5% |  |  | 8-K 2026-11-23T21:12 2.02,7.01,9.01 (news) |
| 2026-11-21 00:55 | VOO | candidate | other | not pump |  | +5% |  |  |  |
| 2026-11-21 00:55 | CRWD | candidate | other | real news |  | +8% |  |  | 8-K 2026-11-23T11:04 2.02,9.01 (news); 8-K 2026-11-23T11:15 1.01,7.01,9.01 (news) |
| 2026-11-21 00:55 | WWD | control | other | real news |  | +9% |  |  | 8-K 2026-11-18T21:00 2.02,9.01 (news) |
| 2026-11-20 18:35 | TLT | candidate | other | not pump | no | +2% |  | -2% |  |
| 2026-11-20 18:35 | WLFC | control | other | not pump | no | +5% |  | -4% |  |
| 2026-11-20 18:35 | FEIM | control | other | not pump | no | +10% |  | -2% |  |
| 2026-11-20 17:56 | ORCL | candidate | other | not pump | no | +16% |  | -5% | 8-K 2026-11-20T21:30 5.07 |
| 2026-11-20 17:56 | WMB | control | other | not pump | no | +4% |  | -1% |  |
| 2026-11-20 17:56 | COP | control | other | not pump | no | +1% |  | -4% |  |
| 2026-11-20 14:10 | SGOV | candidate | other | not pump | no | +0% |  | -0% |  |
| 2026-11-20 14:10 | AMD | candidate | other | not pump | no | +2% |  | -13% | 8-K 2026-11-20T21:19 5.03,9.01 |
| 2026-11-20 14:10 | PLPC | control | other | not pump | no | +10% |  | -5% |  |
| 2026-11-20 14:10 | NGVT | control | other | not pump | no | +5% |  | -4% |  |
| 2026-11-20 14:10 | H | control | other | not pump | no | +2% |  | -2% |  |
| 2026-11-20 14:10 | DE | control | other | real news | no | +7% |  | -3% | 8-K 2026-11-25T11:00 2.02,7.01,9.01 (news) |
| 2026-11-20 03:06 | ROPE | candidate | other | not pump | no | +3% |  | -1% |  |
| 2026-11-20 03:06 | INTU | candidate | other | real news | no | +7% |  | -3% | 8-K 2026-11-19T22:26 1.01,8.01,9.01 (news) |
| 2026-11-20 03:06 | ICE | control | other | not pump | no | +5% |  | -0% |  |
| 2026-11-20 03:06 | GLIBA | control | other | not pump | no | +4% |  | -3% |  |
| 2026-11-20 03:06 | CAI | control | other | not pump | no | +6% |  | -5% |  |
| 2026-11-20 03:06 | ADSK | control | other | real news | no | +8% |  | -3% | 8-K 2026-11-24T21:05 2.02,7.01,9.01 (news) |
| 2026-11-20 00:51 | OPEX | candidate | other | not pump | yes | +11% |  | -51% |  |
| 2026-11-20 00:51 | GME | candidate | other | not pump | no | +2% |  | -7% | 8-K 2026-11-25T21:16 8.01 |
| 2026-11-20 00:51 | TX | control | other | not pump | no | +9% |  | -2% |  |
| 2026-11-20 00:51 | PACB | control | other | not pump | no | +4% |  | -10% |  |
| 2026-11-20 00:51 | FMS | control | other | not pump | no | +6% |  | -1% |  |
| 2026-11-20 00:51 | CDXS | control | other | not pump | no | +5% |  | -6% |  |
| 2026-11-19 03:02 | CRWD | candidate | other | real news | no | +2% | -24% | -17% | 8-K 2026-11-23T11:04 2.02,9.01 (news); 8-K 2026-11-23T11:15 1.01,7.01,9.01 (news) |
| 2026-11-19 03:02 | RY | control | other | not pump | no | +0% | -5% | -4% |  |
| 2026-11-19 03:02 | GILD | control | other | not pump | no | +6% |  | -2% |  |
| 2026-11-19 01:56 | MU | candidate | other | not pump | no | +6% | -28% | -17% |  |
| 2026-11-19 01:56 | SITM | control | other | not pump | no | +5% | -24% | -15% |  |
| 2026-11-19 01:56 | JLL | control | other | not pump | no | +3% |  | -5% |  |
| 2026-11-19 00:49 | SPCX | candidate | other | not pump | no | +2% | -23% | -13% |  |
| 2026-11-19 00:49 | LULU | candidate | other | not pump | no | +0% | -9% | -8% |  |
| 2026-11-19 00:49 | AMZN | candidate | other | not pump | no | +1% | -14% | -10% |  |
| 2026-11-19 00:49 | WRLD | control | other | not pump | no | +0% | -15% | -13% |  |
| 2026-11-19 00:49 | WINA | control | other | not pump | no | +0% | -14% | -13% |  |
| 2026-11-19 00:49 | NNI | control | other | not pump | no | -0% | -6% | -4% |  |

1458 older rows are in `labels/labels.csv`.
