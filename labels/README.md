# Stage 4 labels

Updated 2027-01-01T03:50:37Z. Every candidate and control gets the same rule, `label-v1`, written down before any outcome was looked at (docs/stage4.md in the code branch). Sessions count from the flag; returns are against the price at the flag. All rows: `labels/labels.csv`.

- **pump**: up 50% or more within 5 sessions, then down 40% or more from that peak within the next 10
- **real news**: earnings, a completed acquisition, a change of control, bankruptcy or a material agreement that isn't a share sale, filed with the SEC (8-K) between 72 hours before the flag and session 5; it beats pump
- **not pump**: neither, once the windows have closed (10 sessions; 15 after a 50% rise)
- **crash** (a separate label, for the avoid signal): a close 40% or more below the flag price within 10 sessions

| Archetype | Role | Pump | Real news | Not pump | Crash | Pending | Unknown |
|---|---|---|---|---|---|---|---|
| low float runner | candidate | 1 | 4 | 15 | 9 of 20 (45%) | 0 | 0 |
| low float runner | control | 1 | 5 | 52 | 6 of 59 (10%) | 1 | 0 |
| otc penny | candidate | 0 | 0 | 1 | 0 of 1 (0%) | 0 | 0 |
| otc penny | control | 0 | 0 | 2 | 0 of 2 (0%) | 0 | 0 |
| other | candidate | 9 | 147 | 424 | 32 of 581 (6%) | 1 | 0 |
| other | control | 1 | 168 | 972 | 3 of 1141 (0%) | 1 | 0 |
| unknown | candidate | 0 | 0 | 0 | - | 0 | 5 |

Crash counts the snapshots whose crash label has settled.
87 of the labeled candidates were flagged in Stage 1's warm-up week (`warmup = 1`), when part of the chatter baseline was backfilled.

## Labeled so far

| Flagged (UTC) | Ticker | Role | Archetype | Label | Crash | Peak, 5 sessions | Drop from peak | Lowest close, 10 sessions | News filings |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-17 13:36 | MRNA | candidate | other | not pump | no | +5% |  | -13% |  |
| 2026-12-17 13:36 | TT | control | other | real news | no | +2% |  | -2% | 8-K 2026-12-16T11:14 5.02,7.01,9.01; 8-K 2026-12-21T12:30 1.01,7.01,9.01 (news); 8-K/A 2026-12-21T21:05 1.01,7.01,9.01 |
| 2026-12-17 13:36 | MRSH | control | other | not pump | no | +3% |  | -1% |  |
| 2026-12-17 10:56 | OLB | candidate | other | not pump | yes | +17% |  | -63% | 8-K 2026-12-17T16:55 5.03,9.01 |
| 2026-12-17 10:56 | EVRL | control | other | not pump | no | +8% |  | -39% | 8-K 2026-12-18T21:01 5.02,9.01 |
| 2026-12-17 10:56 | BIOT | control | other | not pump | no | +8% |  | -4% | 6-K 2026-12-18T21:05 no items; 6-K 2026-12-18T21:08 no items |
| 2026-12-17 00:55 | MRVL | candidate | other | not pump | no | +11% |  | -3% |  |
| 2026-12-17 00:55 | JPM | candidate | other | not pump | no | +6% |  | +3% | 8-K 2026-12-15T21:15 8.01,9.01 |
| 2026-12-17 00:55 | SCCO | control | other | not pump | no | +7% |  | +3% |  |
| 2026-12-17 00:55 | LOW | control | other | not pump | no | +2% |  | -1% | 8-K 2026-12-15T21:06 5.02,5.04,9.01 |
| 2026-12-17 00:55 | LOW | control | other | not pump | no | +2% |  | -1% | 8-K 2026-12-15T21:06 5.02,5.04,9.01 |
| 2026-12-17 00:55 | GILD | control | other | not pump | no | +5% |  | -0% |  |
| 2026-12-17 00:44 | NYT | candidate | other | not pump | no | +6% |  | -0% |  |
| 2026-12-17 00:44 | BZAI | candidate | other | not pump | yes | +15% |  | -46% |  |
| 2026-12-17 00:44 | PB | control | other | not pump | no | +2% |  | -1% |  |
| 2026-12-17 00:44 | FURY | control | other | not pump | no | +7% |  | -2% | 6-K 2026-12-21T11:59 no items |
| 2026-12-17 00:44 | BJ | control | other | not pump | no | +3% |  | -3% | 8-K 2026-12-14T21:09 9.01 |
| 2026-12-16 00:51 | INTC | candidate | other | not pump | no | +16% |  | +5% |  |
| 2026-12-16 00:51 | EWY | candidate | other | not pump | no | +10% |  | +6% |  |
| 2026-12-16 00:51 | BYND | candidate | other | not pump | yes | +0% | -51% | -49% | 8-K 2026-12-18T14:10 2.05,5.02,7.01,9.01 |
| 2026-12-16 00:51 | ANT | candidate | other | not pump | no | +20% |  | +1% |  |
| 2026-12-16 00:51 | UL | control | other | not pump | no | -0% |  | -2% | 6-K 2026-12-21T17:57 no items |
| 2026-12-16 00:51 | SO | control | other | not pump | no | +2% |  | -1% |  |
| 2026-12-16 00:51 | REFI | control | other | not pump | no | +4% |  | -1% |  |
| 2026-12-16 00:51 | PDD | control | other | not pump | no | +3% |  | -1% | 6-K 2026-12-18T11:18 no items |
| 2026-12-16 00:51 | MRK | control | other | not pump | no | +3% |  | -1% |  |
| 2026-12-16 00:51 | GIBO | control | other | not pump | no | +1% | -34% | -32% |  |
| 2026-12-16 00:51 | CLPT | control | other | not pump | no | +5% |  | -13% |  |
| 2026-12-16 00:51 | BHP | control | other | not pump | no | +7% |  | +0% |  |
| 2026-12-15 01:07 | GLD | candidate | other | not pump | no | +1% | -6% | -4% |  |
| 2026-12-15 01:07 | WM | control | other | not pump | no | +1% | -4% | -2% |  |
| 2026-12-15 01:07 | RYN | control | other | not pump | no | +0% | -6% | -6% |  |
| 2026-12-15 01:07 | REXR | control | other | not pump | no | +1% | -5% | -3% |  |
| 2026-12-15 01:07 | RACE | control | other | not pump | no | +3% |  | -1% | 6-K 2026-12-17T18:59 no items |
| 2026-12-14 21:43 | ORCL | candidate | other | real news | no | +23% |  | +6% | 8-K 2026-12-14T21:15 2.02,8.01,9.01 (news) |
| 2026-12-14 21:43 | CVX | control | other | not pump | no | +4% |  | -3% |  |
| 2026-12-14 21:43 | APH | control | other | not pump | no | +10% |  | -4% |  |
| 2026-12-12 01:34 | PFG | candidate | other | not pump | no | +3% | -6% | -2% | 8-K 2026-12-11T22:21 8.01; 8-K 2026-12-15T22:23 5.04,9.01 |
| 2026-12-12 01:34 | NFLX | candidate | other | not pump | no | +0% | -7% | -6% |  |
| 2026-12-12 01:34 | NBIS | candidate | other | not pump | no | +25% |  | -1% |  |
| 2026-12-12 01:34 | GOOGL | candidate | other | not pump | no | +5% |  | -3% |  |
| 2026-12-12 01:34 | AMZN | candidate | other | not pump | no | +5% |  | -1% |  |
| 2026-12-12 01:34 | VZ | control | other | not pump | no | +4% |  | -1% |  |
| 2026-12-12 01:34 | UL | control | other | not pump | no | +1% | -4% | -3% |  |
| 2026-12-12 01:34 | LPLA | control | other | not pump | no | +2% | -9% | -7% |  |
| 2026-12-12 01:34 | LEN | control | other | real news | no | +1% | -21% | -18% | 8-K 2026-12-16T21:34 2.02,9.01 (news) |
| 2026-12-12 01:34 | HRI | control | other | not pump | no | +2% |  | -6% |  |
| 2026-12-12 01:34 | GMAB | control | other | not pump | no | -2% | -6% | -7% | 6-K 2026-12-15T20:40 no items; 6-K 2026-12-15T20:47 no items; 6-K 2026-12-16T16:48 no items; 6-K 2026-12-16T18:54 no items |
| 2026-12-12 01:34 | ENTG | control | other | not pump | no | +15% |  | -6% |  |
| 2026-12-12 01:34 | ELS | control | other | not pump | no | +1% | -4% | -2% |  |

1757 older rows are in `labels/labels.csv`.
