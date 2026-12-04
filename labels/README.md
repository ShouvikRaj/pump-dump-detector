# Stage 4 labels

Updated 2026-12-04T11:33:49Z. Every candidate and control gets the same rule, `label-v1`, written down before any outcome was looked at (docs/stage4.md in the code branch). Sessions count from the flag; returns are against the price at the flag. All rows: `labels/labels.csv`.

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
| other | candidate | 8 | 142 | 339 | 28 of 475 (6%) | 43 | 0 |
| other | control | 1 | 165 | 761 | 3 of 923 (0%) | 118 | 0 |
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
| 2026-11-20 18:35 | TLT | candidate | other | not pump |  | +2% |  |  |  |
| 2026-11-20 14:10 | SGOV | candidate | other | not pump |  | +0% |  |  |  |
| 2026-11-20 14:10 | DE | control | other | real news |  | +7% |  |  | 8-K 2026-11-25T11:00 2.02,7.01,9.01 (news) |
| 2026-11-20 03:06 | ROPE | candidate | other | not pump |  | +3% |  |  |  |
| 2026-11-20 03:06 | INTU | candidate | other | real news |  | +7% |  |  | 8-K 2026-11-19T22:26 1.01,8.01,9.01 (news) |
| 2026-11-20 03:06 | ADSK | control | other | real news |  | +8% |  |  | 8-K 2026-11-24T21:05 2.02,7.01,9.01 (news) |
| 2026-11-20 00:51 | OPEX | candidate | other | not pump | yes | +11% |  |  |  |
| 2026-11-19 03:02 | CRWD | candidate | other | real news | no | +2% |  | -17% | 8-K 2026-11-23T11:04 2.02,9.01 (news); 8-K 2026-11-23T11:15 1.01,7.01,9.01 (news) |
| 2026-11-19 03:02 | RY | control | other | not pump | no | +0% |  | -4% |  |
| 2026-11-19 03:02 | GILD | control | other | not pump | no | +6% |  | -2% |  |
| 2026-11-19 01:56 | MU | candidate | other | not pump | no | +6% |  | -17% |  |
| 2026-11-19 01:56 | SITM | control | other | not pump | no | +5% |  | -15% |  |
| 2026-11-19 01:56 | JLL | control | other | not pump | no | +3% |  | -5% |  |
| 2026-11-19 00:49 | SPCX | candidate | other | not pump | no | +2% |  | -13% |  |
| 2026-11-19 00:49 | LULU | candidate | other | not pump | no | +0% |  | -8% |  |
| 2026-11-19 00:49 | AMZN | candidate | other | not pump | no | +1% |  | -10% |  |
| 2026-11-19 00:49 | WRLD | control | other | not pump | no | +0% |  | -13% |  |
| 2026-11-19 00:49 | WINA | control | other | not pump | no | +0% |  | -13% |  |
| 2026-11-19 00:49 | NNI | control | other | not pump | no | -0% |  | -4% |  |
| 2026-11-19 00:49 | KNX | control | other | not pump | no | +1% |  | -5% |  |
| 2026-11-19 00:49 | BPOP | control | other | not pump | no | +0% |  | -6% |  |
| 2026-11-19 00:49 | AGCO | control | other | not pump | no | +0% |  | -5% | 8-K 2026-11-20T23:31 1.01,2.03,9.01 |
| 2026-11-19 00:42 | TTWO | candidate | other | not pump | no | +2% |  | -6% | 8-K 2026-11-20T19:28 7.01,9.01 |
| 2026-11-19 00:42 | GLD | candidate | other | not pump | no | -1% |  | -6% |  |
| 2026-11-19 00:42 | ANT | candidate | unknown | unknown (no price at the flag) |  |  |  |  |  |
| 2026-11-19 00:42 | ODFL | control | other | not pump | no | +1% |  | -4% | 8-K 2026-11-17T21:58 2.03,9.01 |
| 2026-11-19 00:42 | EXPE | control | other | not pump | no | +1% |  | -4% |  |
| 2026-11-19 00:42 | CTAS | control | other | not pump | no | +3% |  | -2% |  |
| 2026-11-19 00:42 | CI | control | other | not pump | no | -0% |  | -6% |  |
| 2026-11-18 21:40 | PANW | candidate | other | real news | no | -1% |  | -8% | 8-K 2026-11-18T21:37 2.02,3.02,7.01,8.01,9.01 (news) |
| 2026-11-18 21:40 | RY | control | other | not pump | no | +1% |  | -4% |  |
| 2026-11-18 21:40 | RTX | control | other | not pump | no | +0% |  | -4% |  |
| 2026-11-18 17:15 | UNH | candidate | other | not pump | no | +9% | -18% | -7% |  |
| 2026-11-18 17:15 | RY | control | other | not pump | no | +2% | -7% | -4% |  |
| 2026-11-18 17:15 | RTX | control | other | not pump | no | +1% | -5% | -3% |  |
| 2026-11-17 23:46 | AAOI | candidate | other | not pump | no | +5% |  | -21% | 8-K 2026-11-17T21:09 1.01,9.01 |

1440 older rows are in `labels/labels.csv`.
