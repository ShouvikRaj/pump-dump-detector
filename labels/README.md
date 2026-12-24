# Stage 4 labels

Updated 2026-12-24T23:24:03Z. Every candidate and control gets the same rule, `label-v1`, written down before any outcome was looked at (docs/stage4.md in the code branch). Sessions count from the flag; returns are against the price at the flag. All rows: `labels/labels.csv`.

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
| other | candidate | 9 | 147 | 406 | 30 of 560 (5%) | 19 | 0 |
| other | control | 1 | 168 | 931 | 3 of 1097 (0%) | 42 | 0 |
| unknown | candidate | 0 | 0 | 0 | - | 0 | 5 |

Crash counts the snapshots whose crash label has settled.
87 of the labeled candidates were flagged in Stage 1's warm-up week (`warmup = 1`), when part of the chatter baseline was backfilled.

## Labeled so far

| Flagged (UTC) | Ticker | Role | Archetype | Label | Crash | Peak, 5 sessions | Drop from peak | Lowest close, 10 sessions | News filings |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-17 13:36 | TT | control | other | real news |  | +2% |  |  | 8-K 2026-12-16T11:14 5.02,7.01,9.01; 8-K 2026-12-21T12:30 1.01,7.01,9.01 (news); 8-K/A 2026-12-21T21:05 1.01,7.01,9.01 |
| 2026-12-16 00:51 | EWY | candidate | other | not pump |  | +10% |  |  |  |
| 2026-12-14 21:43 | ORCL | candidate | other | real news |  | +23% |  |  | 8-K 2026-12-14T21:15 2.02,8.01,9.01 (news) |
| 2026-12-12 01:34 | LEN | control | other | real news |  | +1% |  |  | 8-K 2026-12-16T21:34 2.02,9.01 (news) |
| 2026-12-12 01:04 | TLT | candidate | other | not pump |  | +1% |  |  |  |
| 2026-12-11 17:14 | DELL | candidate | other | not pump | no | +14% |  | -3% |  |
| 2026-12-11 17:14 | TEL | control | other | not pump | no | +3% |  | -1% |  |
| 2026-12-11 17:14 | AMT | control | other | not pump | no | +4% |  | -0% |  |
| 2026-12-11 03:05 | TQQQ | candidate | other | not pump | no | +18% |  | -2% |  |
| 2026-12-11 03:05 | MTX | control | other | not pump | no | +6% |  | +0% |  |
| 2026-12-11 03:05 | AVLN | control | other | not pump | no | +22% |  | -2% |  |
| 2026-12-11 00:50 | SGOV | candidate | other | not pump | no | +0% |  | -0% |  |
| 2026-12-11 00:50 | MOBX | candidate | low float runner | not pump | yes | -11% |  | -50% | 8-K 2026-12-17T14:15 7.01,8.01,9.01 |
| 2026-12-11 00:50 | IBKR | candidate | other | not pump | no | +5% |  | -2% |  |
| 2026-12-11 00:50 | BYND | candidate | low float runner | not pump | no | +34% |  | -20% |  |
| 2026-12-11 00:50 | AVGO | candidate | other | real news | no | +22% |  | +9% | 8-K 2026-12-09T21:17 2.02,8.01,9.01 (news) |
| 2026-12-11 00:50 | AMC | candidate | other | not pump | no | +8% |  | -4% |  |
| 2026-12-11 00:50 | XCUR | control | low float runner | not pump | no | +4% |  | -4% | 8-K 2026-12-08T21:26 5.02,5.07,7.01,9.01 |
| 2026-12-11 00:50 | USAU | control | low float runner | not pump | no | +4% |  | -11% |  |
| 2026-12-11 00:50 | UGP | control | other | not pump | no | +5% |  | -2% |  |
| 2026-12-11 00:50 | TTAN | control | other | not pump | no | -0% |  | -10% |  |
| 2026-12-11 00:50 | RUM | control | low float runner | not pump | no | +24% |  | +1% | 8-K 2026-12-16T21:10 5.02,9.01 |
| 2026-12-11 00:50 | PTC | control | other | not pump | no | +0% |  | -0% | 8-K 2026-12-09T21:30 8.01 |
| 2026-12-11 00:50 | PAMT | control | low float runner | not pump | no | +2% |  | -14% |  |
| 2026-12-11 00:50 | LOW | control | other | not pump | no | +3% |  | -6% | 8-K 2026-12-09T11:00 7.01,9.01; 8-K 2026-12-15T21:06 5.02,5.04,9.01 |
| 2026-12-11 00:50 | FER | control | other | not pump | no | +4% |  | +1% | 8-K/6-K 2026-12-09T19:03 no items; 6-K 2026-12-16T21:39 no items |
| 2026-12-11 00:50 | D | control | other | not pump | no | -0% |  | -5% | 8-K 2026-12-09T02:21 7.01,8.01,9.01 |
| 2026-12-11 00:50 | AGM | control | other | not pump | no | +3% |  | -3% |  |
| 2026-12-10 00:39 | GME | candidate | other | real news | no | +1% | -22% | -20% | 8-K 2026-12-08T21:52 2.02,7.01,9.01 (news); 8-K 2026-12-10T21:25 8.01,9.01; 8-K 2026-12-15T11:42 8.01,9.01 |
| 2026-12-10 00:39 | STAG | control | other | not pump | no | +2% |  | -2% |  |
| 2026-12-10 00:39 | MBGL | control | other | not pump | no | -1% | -4% | -3% |  |
| 2026-12-08 00:47 | STRC | candidate | other | not pump | no | +4% |  | -1% | 8-K 2026-12-07T13:00 7.01,8.01; 8-K 2026-12-14T13:00 7.01,8.01 |
| 2026-12-08 00:47 | NYT | candidate | other | not pump | no | +3% |  | -1% |  |
| 2026-12-08 00:47 | LULU | candidate | other | real news | no | +4% |  | -7% | 8-K 2026-12-08T21:08 2.02,8.01,9.01 (news) |
| 2026-12-08 00:47 | IBKR | candidate | other | not pump | no | +7% | -8% | -1% |  |
| 2026-12-08 00:47 | TTC | control | other | not pump | no | +0% | -16% | -15% |  |
| 2026-12-08 00:47 | SYRE | control | other | not pump | no | +5% |  | -3% |  |
| 2026-12-08 00:47 | PKX | control | other | not pump | no | +3% | -9% | -5% | 6-K 2026-12-11T11:34 no items |
| 2026-12-08 00:47 | NDAQ | control | other | not pump | no | +4% | -8% | -4% | 8-K/A 2026-12-11T21:15 5.02 |
| 2026-12-08 00:47 | LNT | control | other | not pump | no | -0% | -7% | -6% |  |
| 2026-12-08 00:47 | HNGE | control | other | not pump | no | +4% | -8% | -3% |  |
| 2026-12-08 00:47 | EMA | control | other | not pump | no | -0% | -5% | -4% |  |
| 2026-12-08 00:47 | CBSH | control | other | not pump | no | +1% | -9% | -8% |  |
| 2026-12-06 00:54 | ECC | candidate | other | not pump | no | -0% | -14% | -13% | 8-K 2026-12-10T21:39 8.01 |
| 2026-12-06 00:54 | LSAK | control | other | not pump | no | +19% |  | +3% | 8-K 2026-12-09T13:00 1.01,2.03,7.01,9.01 |
| 2026-12-06 00:54 | AGNT | control | other | not pump | no | +4% | -19% | -14% |  |
| 2026-12-06 00:45 | DJT | candidate | other | not pump | no | +0% | -31% | -25% |  |
| 2026-12-06 00:45 | CTKB | control | other | not pump | no | +1% | -15% | -9% |  |
| 2026-12-06 00:45 | ANGX | control | other | not pump | no | +6% | -18% | -5% |  |
| 2026-12-05 01:01 | ASTS | candidate | other | not pump | no | +5% | -24% | -16% |  |

1698 older rows are in `labels/labels.csv`.
