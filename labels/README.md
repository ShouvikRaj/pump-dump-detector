# Stage 4 labels

Updated 2026-12-03T22:08:30Z. Every candidate and control gets the same rule, `label-v1`, written down before any outcome was looked at (docs/stage4.md in the code branch). Sessions count from the flag; returns are against the price at the flag. All rows: `labels/labels.csv`.

- **pump**: up 50% or more within 5 sessions, then down 40% or more from that peak within the next 10
- **real news**: earnings, a completed acquisition, a change of control, bankruptcy or a material agreement that isn't a share sale, filed with the SEC (8-K) between 72 hours before the flag and session 5; it beats pump
- **not pump**: neither, once the windows have closed (10 sessions; 15 after a 50% rise)
- **crash** (a separate label, for the avoid signal): a close 40% or more below the flag price within 10 sessions

| Archetype | Role | Pump | Real news | Not pump | Crash | Pending | Unknown |
|---|---|---|---|---|---|---|---|
| low float runner | candidate | 1 | 4 | 11 | 7 of 16 (44%) | 2 | 0 |
| low float runner | control | 1 | 5 | 44 | 5 of 50 (10%) | 4 | 0 |
| otc penny | candidate | 0 | 0 | 1 | 0 of 1 (0%) | 0 | 0 |
| otc penny | control | 0 | 0 | 2 | 0 of 2 (0%) | 0 | 0 |
| other | candidate | 8 | 142 | 329 | 27 of 466 (6%) | 49 | 0 |
| other | control | 1 | 164 | 745 | 2 of 906 (0%) | 127 | 0 |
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
| 2026-11-19 03:02 | CRWD | candidate | other | real news |  | +2% |  |  | 8-K 2026-11-23T11:04 2.02,9.01 (news); 8-K 2026-11-23T11:15 1.01,7.01,9.01 (news) |
| 2026-11-19 00:42 | ANT | candidate | unknown | unknown (no price at the flag) |  |  |  |  |  |
| 2026-11-18 21:40 | PANW | candidate | other | real news |  | -1% |  |  | 8-K 2026-11-18T21:37 2.02,3.02,7.01,8.01,9.01 (news) |
| 2026-11-18 17:15 | UNH | candidate | other | not pump | no | +9% |  | -7% |  |
| 2026-11-18 17:15 | RY | control | other | not pump | no | +2% |  | -4% |  |
| 2026-11-18 17:15 | RTX | control | other | not pump | no | +1% |  | -3% |  |
| 2026-11-17 23:46 | AAOI | candidate | other | not pump | no | +5% |  | -21% | 8-K 2026-11-17T21:09 1.01,9.01 |
| 2026-11-17 23:46 | OSW | control | other | not pump | no | +3% |  | -3% |  |
| 2026-11-17 23:46 | COCO | control | other | not pump | no | +9% |  | -9% |  |
| 2026-11-17 21:20 | HSBC | candidate | other | not pump | no | -1% |  | -8% | 8-K/6-K 2026-11-17T18:25 no items; 6-K 2026-11-18T18:26 no items; 6-K 2026-11-19T18:27 no items; 6-K 2026-11-20T11:40 no items; 6-K 2026-11-20T18:16 no items; 6-K 2026-11-23T18:24 no items; 6-K 2026-11-24T18:25 no items |
| 2026-11-17 21:20 | COP | control | other | not pump | no | -0% |  | -6% |  |
| 2026-11-17 18:16 | SOXX | candidate | other | not pump | no | +7% |  | -11% |  |
| 2026-11-17 18:16 | TD | control | other | not pump | no | +1% | -7% | -6% |  |
| 2026-11-17 18:16 | CHEF | control | other | not pump | no | +3% | -7% | -3% |  |
| 2026-11-17 16:08 | SPCX | candidate | other | not pump | no | +5% |  | -11% |  |
| 2026-11-17 16:08 | CAR | control | other | not pump | no | +5% |  | -2% |  |
| 2026-11-17 16:08 | AUGO | control | other | not pump | no | +4% | -21% | -17% |  |
| 2026-11-17 14:06 | SPAI | candidate | low float runner | real news | no | +13% | -39% | -27% | 8-K 2026-11-16T22:12 2.02,9.01 (news) |
| 2026-11-17 14:06 | OFS | control | low float runner | not pump | no | +4% |  | -8% |  |
| 2026-11-17 14:06 | NUCL | control | low float runner | not pump | no | +3% | -35% | -25% |  |
| 2026-11-17 12:33 | SLS | candidate | other | pump | no | +211% | -52% | +60% | 8-K 2026-11-17T12:14 7.01,8.01,9.01; 8-K 2026-11-20T11:01 1.01,8.01,9.01 |
| 2026-11-17 12:33 | MAX | control | other | not pump | no | +0% | -16% | -14% |  |
| 2026-11-17 12:33 | CLOV | control | other | not pump | no | +1% | -29% | -24% | 8-K 2026-11-16T21:50 7.01,9.01 |
| 2026-11-17 10:45 | SHAZ | candidate | other | real news | no | +27% |  | -14% | 8-K 2026-11-16T21:15 2.02,7.01,9.01 (news) |
| 2026-11-17 10:45 | GO | control | other | not pump | no | +2% |  | -15% |  |
| 2026-11-17 10:45 | APC | control | other | not pump | no | +1% | -18% | -10% |  |
| 2026-11-17 10:05 | SNDK | candidate | other | not pump | no | +6% |  | -26% | 8-K 2026-11-18T21:39 5.07; 8-K 2026-11-19T22:10 5.03,9.01 |
| 2026-11-17 10:05 | JPM | candidate | other | not pump | no | +0% | -8% | -8% | 8-K 2026-11-17T13:00 5.02 |
| 2026-11-17 10:05 | RACE | control | other | not pump | no | +2% |  | -3% | 8-K/6-K 2026-11-16T17:47 no items; 6-K 2026-11-23T18:21 no items |
| 2026-11-17 10:05 | PWR | control | other | not pump | no | +6% |  | -4% |  |
| 2026-11-17 10:05 | PAYC | control | other | not pump | no | -1% | -7% | -7% |  |
| 2026-11-17 10:05 | NXPI | control | other | not pump | no | +3% |  | -7% | 8-K 2026-11-18T21:33 8.01,9.01; 8-K 2026-11-19T13:04 8.01,9.01 |
| 2026-11-17 06:59 | ROPE | candidate | other | not pump | no | -0% | -5% | -5% |  |
| 2026-11-17 06:59 | TPG | control | other | not pump | no | +1% | -7% | -6% | 8-K 2026-11-23T14:00 7.01,9.01 |

1413 older rows are in `labels/labels.csv`.
