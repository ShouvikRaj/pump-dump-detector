# Stage 4 labels

Updated 2026-12-02T18:16:11Z. Every candidate and control gets the same rule, `label-v1`, written down before any outcome was looked at (docs/stage4.md in the code branch). Sessions count from the flag; returns are against the price at the flag. All rows: `labels/labels.csv`.

- **pump**: up 50% or more within 5 sessions, then down 40% or more from that peak within the next 10
- **real news**: earnings, a completed acquisition, a change of control, bankruptcy or a material agreement that isn't a share sale, filed with the SEC (8-K) between 72 hours before the flag and session 5; it beats pump
- **not pump**: neither, once the windows have closed (10 sessions; 15 after a 50% rise)
- **crash** (a separate label, for the avoid signal): a close 40% or more below the flag price within 10 sessions

| Archetype | Role | Pump | Real news | Not pump | Crash | Pending | Unknown |
|---|---|---|---|---|---|---|---|
| low float runner | candidate | 1 | 4 | 11 | 7 of 16 (44%) | 2 | 0 |
| low float runner | control | 0 | 5 | 44 | 5 of 50 (10%) | 5 | 0 |
| otc penny | candidate | 0 | 0 | 1 | 0 of 1 (0%) | 0 | 0 |
| otc penny | control | 0 | 0 | 2 | 0 of 2 (0%) | 0 | 0 |
| other | candidate | 7 | 141 | 326 | 27 of 463 (6%) | 51 | 0 |
| other | control | 1 | 164 | 740 | 2 of 901 (0%) | 126 | 0 |
| unknown | candidate | 0 | 0 | 0 | - | 0 | 5 |

Crash counts the snapshots whose crash label has settled.
87 of the labeled candidates were flagged in Stage 1's warm-up week (`warmup = 1`), when part of the chatter baseline was backfilled.

## Labeled so far

| Flagged (UTC) | Ticker | Role | Archetype | Label | Crash | Peak, 5 sessions | Drop from peak | Lowest close, 10 sessions | News filings |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 00:40 | RBRK | candidate | other | real news |  |  |  |  | 8-K 2026-11-30T21:09 2.02,9.01 (news) |
| 2026-12-01 21:53 | MRVL | candidate | other | real news |  |  |  |  | 8-K 2026-12-01T21:06 2.02,9.01 (news) |
| 2026-12-01 21:53 | CRDO | candidate | other | real news |  |  |  |  | 8-K 2026-12-01T21:11 2.02,9.01 (news) |
| 2026-11-24 21:15 | DELL | candidate | other | real news |  |  |  |  | 8-K 2026-11-24T21:09 2.02,9.01 (news) |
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
| 2026-11-17 18:16 | SOXX | candidate | other | not pump | no | +7% |  | -11% |  |
| 2026-11-17 18:16 | TD | control | other | not pump | no | +1% |  | -6% |  |
| 2026-11-17 18:16 | CHEF | control | other | not pump | no | +3% |  | -3% |  |
| 2026-11-17 16:08 | SPCX | candidate | other | not pump | no | +5% |  | -11% |  |
| 2026-11-17 16:08 | CAR | control | other | not pump | no | +5% |  | -2% |  |
| 2026-11-17 16:08 | AUGO | control | other | not pump | no | +4% |  | -17% |  |
| 2026-11-17 14:06 | SPAI | candidate | low float runner | real news | no | +13% |  | -27% | 8-K 2026-11-16T22:12 2.02,9.01 (news) |
| 2026-11-17 14:06 | OFS | control | low float runner | not pump | no | +4% |  | -8% |  |
| 2026-11-17 14:06 | NUCL | control | low float runner | not pump | no | +3% |  | -25% |  |
| 2026-11-17 12:33 | MAX | control | other | not pump | no | +0% |  | -14% |  |
| 2026-11-17 12:33 | CLOV | control | other | not pump | no | +1% |  | -24% | 8-K 2026-11-16T21:50 7.01,9.01 |
| 2026-11-17 10:45 | SHAZ | candidate | other | real news | no | +27% |  | -14% | 8-K 2026-11-16T21:15 2.02,7.01,9.01 (news) |
| 2026-11-17 10:45 | GO | control | other | not pump | no | +2% |  | -15% |  |
| 2026-11-17 10:45 | APC | control | other | not pump | no | +1% |  | -10% |  |
| 2026-11-17 10:05 | SNDK | candidate | other | not pump | no | +6% |  | -26% | 8-K 2026-11-18T21:39 5.07; 8-K 2026-11-19T22:10 5.03,9.01 |
| 2026-11-17 10:05 | JPM | candidate | other | not pump | no | +0% |  | -8% | 8-K 2026-11-17T13:00 5.02 |
| 2026-11-17 10:05 | RACE | control | other | not pump | no | +2% |  | -3% | 8-K/6-K 2026-11-16T17:47 no items; 6-K 2026-11-23T18:21 no items |
| 2026-11-17 10:05 | PWR | control | other | not pump | no | +6% |  | -4% |  |
| 2026-11-17 10:05 | PAYC | control | other | not pump | no | -1% |  | -7% |  |
| 2026-11-17 10:05 | NXPI | control | other | not pump | no | +3% |  | -7% | 8-K 2026-11-18T21:33 8.01,9.01; 8-K 2026-11-19T13:04 8.01,9.01 |
| 2026-11-17 06:59 | ROPE | candidate | other | not pump | no | -0% |  | -5% |  |
| 2026-11-17 06:59 | TPG | control | other | not pump | no | +1% |  | -6% | 8-K 2026-11-23T14:00 7.01,9.01 |
| 2026-11-17 06:59 | ARX | control | other | not pump | no | +0% |  | -0% |  |
| 2026-11-17 03:38 | RSP | candidate | other | not pump | no | +0% |  | -5% |  |
| 2026-11-17 03:38 | NUTX | control | other | not pump | no | +6% |  | -5% | 8-K 2026-11-17T13:00 8.01,9.01 |
| 2026-11-17 03:38 | HII | control | other | not pump | no | +2% |  | -6% |  |
| 2026-11-17 03:28 | ASTS | candidate | other | not pump | no | +2% |  | -18% | 8-K 2026-11-17T21:35 8.01,9.01; 8-K 2026-11-18T21:35 8.01,9.01 |
| 2026-11-17 03:28 | MMED | control | other | not pump | no | -0% |  | -14% | 8-K 2026-11-16T14:18 7.01,9.01 |
| 2026-11-17 03:28 | FFIN | control | other | not pump | no | +0% |  | -5% |  |
| 2026-11-17 01:13 | TQQQ | candidate | other | not pump | no | +6% |  | -22% |  |
| 2026-11-17 01:13 | VVV | control | other | real news | no | +11% |  | -3% | 8-K 2026-11-19T12:03 2.02,7.01,9.01 (news) |
| 2026-11-17 01:13 | CLMB | control | other | not pump | no | +2% |  | -7% |  |

1402 older rows are in `labels/labels.csv`.
