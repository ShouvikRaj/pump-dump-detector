# Stage 4 labels

Updated 2026-11-30T23:28:58Z. Every candidate and control gets the same rule, `label-v1`, written down before any outcome was looked at (docs/stage4.md in the code branch). Sessions count from the flag; returns are against the price at the flag. All rows: `labels/labels.csv`.

- **pump**: up 50% or more within 5 sessions, then down 40% or more from that peak within the next 10
- **real news**: earnings, a completed acquisition, a change of control, bankruptcy or a material agreement that isn't a share sale, filed with the SEC (8-K) between 72 hours before the flag and session 5; it beats pump
- **not pump**: neither, once the windows have closed (10 sessions; 15 after a 50% rise)
- **crash** (a separate label, for the avoid signal): a close 40% or more below the flag price within 10 sessions

| Archetype | Role | Pump | Real news | Not pump | Crash | Pending | Unknown |
|---|---|---|---|---|---|---|---|
| low float runner | candidate | 1 | 4 | 11 | 7 of 15 (47%) | 2 | 0 |
| low float runner | control | 0 | 5 | 42 | 5 of 48 (10%) | 7 | 0 |
| otc penny | candidate | 0 | 0 | 1 | 0 of 1 (0%) | 0 | 0 |
| otc penny | control | 0 | 0 | 2 | 0 of 2 (0%) | 0 | 0 |
| other | candidate | 7 | 138 | 320 | 27 of 449 (6%) | 39 | 0 |
| other | control | 1 | 164 | 713 | 2 of 873 (0%) | 111 | 0 |
| unknown | candidate | 0 | 0 | 0 | - | 0 | 5 |

Crash counts the snapshots whose crash label has settled.
87 of the labeled candidates were flagged in Stage 1's warm-up week (`warmup = 1`), when part of the chatter baseline was backfilled.

## Labeled so far

| Flagged (UTC) | Ticker | Role | Archetype | Label | Crash | Peak, 5 sessions | Drop from peak | Lowest close, 10 sessions | News filings |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-24 21:15 | DELL | candidate | other | real news |  |  |  |  | 8-K 2026-11-24T21:09 2.02,9.01 (news) |
| 2026-11-24 00:45 | HPE | candidate | other | real news |  |  |  |  | 8-K 2026-11-23T21:12 2.02,7.01,9.01 (news) |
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
| 2026-11-17 18:16 | SOXX | candidate | other | not pump |  | +7% |  |  |  |
| 2026-11-17 14:06 | SPAI | candidate | low float runner | real news |  | +13% |  |  | 8-K 2026-11-16T22:12 2.02,9.01 (news) |
| 2026-11-17 10:45 | SHAZ | candidate | other | real news |  | +27% |  |  | 8-K 2026-11-16T21:15 2.02,7.01,9.01 (news) |
| 2026-11-17 06:59 | ROPE | candidate | other | not pump |  | -0% |  |  |  |
| 2026-11-17 03:38 | RSP | candidate | other | not pump |  | +0% |  |  |  |
| 2026-11-17 01:13 | TQQQ | candidate | other | not pump |  | +6% |  |  |  |
| 2026-11-17 01:13 | VVV | control | other | real news |  | +11% |  |  | 8-K 2026-11-19T12:03 2.02,7.01,9.01 (news) |
| 2026-11-17 00:31 | VOO | candidate | other | not pump |  | -0% |  |  |  |
| 2026-11-16 22:11 | RCAT | candidate | other | real news |  | +0% |  |  | 8-K 2026-11-16T21:06 2.02,9.01 (news) |
| 2026-11-16 20:09 | LXEO | candidate | other | real news | no | +32% |  | -13% | 8-K 2026-11-16T12:02 2.02,7.01,8.01,9.01 (news) |
| 2026-11-16 20:09 | TLSI | control | other | not pump | no | +19% |  | -2% |  |
| 2026-11-16 20:09 | BNC | control | other | not pump | no | +5% |  | -19% |  |
| 2026-11-16 18:57 | IREN | candidate | other | not pump | no | +4% |  | -28% |  |
| 2026-11-16 18:57 | CAI | control | other | not pump | no | +5% |  | -18% |  |
| 2026-11-16 18:57 | AGI | control | other | not pump | no | +2% |  | -12% | 6-K 2026-11-18T22:14 no items; 6-K 2026-11-19T12:53 no items |
| 2026-11-16 16:34 | ANT | candidate | unknown | unknown (no price at the flag) |  |  |  |  |  |
| 2026-11-16 15:08 | HOOD | candidate | other | not pump | no | +1% |  | -17% |  |
| 2026-11-16 15:08 | SYY | control | other | not pump | no | +3% |  | -1% | 8-K 2026-11-17T21:41 5.02; 8-K 2026-11-18T21:05 5.07 |
| 2026-11-16 15:08 | BKR | control | other | not pump | no | +2% |  | -7% |  |
| 2026-11-16 07:17 | WMT | candidate | other | real news | no | +2% |  | -1% | 8-K 2026-11-16T12:58 5.02,9.01; 8-K 2026-11-19T11:58 2.02,9.01 (news) |
| 2026-11-16 07:17 | PRU | control | other | not pump | no | +1% |  | -5% |  |
| 2026-11-16 07:17 | JBHT | control | other | not pump | no | +0% |  | -6% |  |
| 2026-11-15 23:05 | ASML | candidate | other | not pump | no | -2% |  | -14% |  |
| 2026-11-15 23:05 | MKL | control | other | not pump | no | +1% |  | -2% | 8-K 2026-11-18T21:41 8.01 |
| 2026-11-15 23:05 | FIX | control | other | not pump | no | +8% |  | -5% | 8-K 2026-11-17T21:43 8.01,9.01 |
| 2026-11-15 21:05 | COIN | candidate | other | not pump | no | -2% |  | -19% |  |
| 2026-11-15 21:05 | NVT | control | other | not pump | no | +2% |  | -10% |  |
| 2026-11-15 21:05 | GIB | control | other | not pump | no | +1% |  | -4% |  |
| 2026-11-15 07:52 | TSM | candidate | other | not pump | no | -2% |  | -19% | 8-K/6-K 2026-11-13T11:02 no items |
| 2026-11-15 07:52 | MATX | control | other | not pump | no | +4% |  | -11% | 8-K 2026-11-17T11:30 7.01,9.01 |
| 2026-11-15 07:52 | MANH | control | other | not pump | no | +1% |  | -6% |  |
| 2026-11-14 23:53 | DXYZ | candidate | other | not pump | no | +6% |  | -10% |  |
| 2026-11-14 23:53 | PTA | control | other | not pump | no | +0% |  | -2% |  |
| 2026-11-14 23:53 | PDFS | control | other | not pump | no | +2% |  | -18% |  |
| 2026-11-14 03:08 | LHX | candidate | other | not pump | no | +3% |  | -5% |  |

1364 older rows are in `labels/labels.csv`.
