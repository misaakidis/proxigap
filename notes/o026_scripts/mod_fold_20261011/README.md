# Scratch scripts of the mod + fold plane note (M1–M19)

These are the scratch runs behind the exhaustive and sampled claims of `notes/MOD_FOLD_PLANE_20261011.md`. The committed harnesses
`experiments/o026ks` … `o026md` re-check only named rows or samples. The scripts are copied unchanged from the session scratchpad, except
`predictor_full_check.py`, which was added at review time.

## How to run them

- Every script puts `/home/marios/source/proxigap/experiments` on `sys.path`, so the harness helpers (`o026gi`, `o026kj`, `o026kt`, `o026ks`,
  `o026lk`, `o026ln`, `o026lo`, `o026lu`) must be present there.
- Scripts that use `sys.path.insert(0, '.')` import the local helpers `fp.py`, `torsion.py`, `treeadd.py` and `lucasrule.py`. Run them from
  this directory, or copy the helpers next to them.
- Every script reads its inputs from, and writes its outputs to, the working directory.
- The data files are **not committed**. Regenerate them in this order:
  1. `census64.py`, then `accidents.py`;
  2. `seeds.py`, `oct128.py` and `two128v.py`;
  3. everything else, which only reads.

## Runtimes

Measured on 2026-10-11 on the 8-core workstation while other sessions were running, so they vary with load. "Reproduced" means a rerun
of the script gave a byte-identical output file.

## Data files (not committed)

| file | size | made by |
|---|---|---|
| `census64_{0,1,2,3}.jsonl` → `census64.jsonl` | 4 × 136 KB → 546 KB, 11,440 rows `[classes, pairs, octagon, tie offset, excT]` | `python3 census64.py k 4`, `k = 0 … 3`, then `cat` |
| `acc_{0,1,2,3}.jsonl` → `acc64.jsonl` | 4 × 532 KB → 2.1 MB, 11,440 rows (`fe`, `sk`, `first_odd`, `birth`, tiers) | `python3 accidents.py k 4`, then `cat` |
| `seeds_64_7.jsonl` | 17 KB, 120 rows | `python3 seeds.py 64 120 7 2` |
| `oct_128_11.jsonl`, `two_128_12.jsonl` | 31 KB each, 300 rows | `python3 oct128.py 128 300 11 oct`, `python3 oct128.py 128 300 12 two` |
| `two128v_21.jsonl`, `two128v_22.jsonl` | 19 KB, 18 KB, 250 rows | `python3 two128v.py 21 250 lift`, `python3 two128v.py 22 250 nolift` |
| `u_lifts.jsonl`, `u_three.jsonl` | 95 KB, 30 KB | `python3 u_lifts.py`, `python3 u_three.py` |

## Scripts

| script | backs | runtime | output |
|---|---|---|---|
| `fp.py` | helper: Pell coordinates and fold-plane data (tie offset, `excT`); its self-test prints six named rows | — | — |
| `torsion.py` | helper for `torsion64.py` | — | — |
| `census64.py` | M2 claim 3 (square class at 64, lift 0, exhaustive); the base table for M3 claim 5, M7, M10–M12 | about 20 min on 4 processes (`o026kv` docstring; not re-measured) | `census64_k.jsonl` |
| `accidents.py` | M12 claims 1–3 (tree versus digit accidents); the input of every M13–M19 script | not re-measured (4 processes) | `acc_k.jsonl` |
| `seeds.py` | M1 claim 6 (120 two-pair seeds at 64, pencil split) | about 25 s (from its log) | `seeds_64_7.jsonl` |
| `fp_census.py` | M1 claim 6 (c) (400 sets at 64, 150 at 128; args `n M seed`) | 3.6 s for `64 400 1` (the note's seed is not recorded) | stdout |
| `hole.py` | M1 claim 5 (centre distances on the seeds) | 0.7 s | stdout |
| `pairtier.py` | M1 "the tier law is not enough" (`300` at 64) | 1.5 s; reproduces `187` / `113` | stdout |
| `torsion64.py` | M2 claim 5 (torsion negative on the seeds) | 4.6 s | stdout |
| `oct128.py` | M2 claim 4, M10 claim 3 (128 samples) | 16 s per run; reproduced | `oct_128_11.jsonl`, `two_128_12.jsonl` |
| `two128v.py` | M3 claim 4, M10 claim 3 | 12–13 s per run; reproduced | `two128v_21.jsonl`, `two128v_22.jsonl` |
| `seedexp.py` | M3 claim 3 (Hasse expansion; `python3 seedexp.py 40` reads 40 rows, 37 of them two-pair) | 72 s | stdout |
| `dilpell.py` | M4 claim 1 (Pell dilation laws; args `seed count`) | 9.5 s for `1 250` (the note's seed is not recorded) | stdout |
| `ladder.py` | M6 "the binary ladder" (args `n seed trials`) | 0.5 s for `128 1 6` | stdout |
| `topquad.py` | M7 claim 1 | 66 s | stdout |
| `tilebin.py`, `tilebin2.py` | M10 claims 2–3 | under 1 s each | stdout |
| `treeadd.py` | M11 claims 1, 3 (tree recursion against brute force on all 11,440 sets; parity law) | 5.4 s | stdout |
| `treebirth.py` | M11 claim 4 (where the cancellation is born) | 9.1 s | stdout |
| `colpar.py`, `colpar2.py`, `colpar3.py` | M13 claims 1–2 (column parities in the top-quad frame) | 2–5 s each | stdout |
| `predictor.py` | M15, earlier version: everything except the 16 cascade-tail sets, which it reports as open | 4.0 s | stdout |
| `predictor_full_check.py` | M15 claim 1: harness `o026lu`'s predictor on all 11,440 lift-0 sets gives `{True: 11440}` | 11 s | stdout |
| `lucasrule.py` | M16 claim 1 at 64 (all 11,440 sets): `{True: 11440}` | 316 s | stdout |
| `lucas128.py` | M16 claim 1 at 128 (100 sets): `{True: 100}`, maximum skeleton `92` | 11 s | stdout |
| `committee_u.py` | M17 claim 1 (240 certificates) | 14 s | stdout |
| `fivepoint_phase.py` | M17 claim 2 (60 five-point sets) | 9.3 s | stdout |
| `u_lifts.py` | M18 (56 Galois representatives × 128 lifts = 7,168 certificates) | 67 s; reproduced | `u_lifts.jsonl` |
| `u_law.py` | M18 (400 random class sets with random lifts): `ok 400 bad 0` | 4.2 s | stdout |
| `u_three.py` | M19 claim 1 (15 three-pair octagon representatives × 128 lifts) | 24 s; reproduced | `u_three.jsonl` |
| `u_three_all.py` | M19 claim 2: the handedness law on all 6,144 non-orbit certificates; per-family `b = 3, 1, 1` (fitted); the representative's orbit frame transfers on 1,376 of 2,048 | 32 s | stdout |
| `orbit_frame.py` | M19: best simple frame for the orbit, 1,408 of 2,048 | 7.3 s | stdout |

## Notes from the review (lane L4, 2026-10-11)

- **M2 claim 5.** On the seeds, `torsion64.py` gives square-class torsion depths of 24, 40, 48 and 56, not only `(24, 24)` as the note's
  parenthesis says. Every one of them is below that row's `excT`, so the negative itself holds.
- **M4 claim 1.** With seed 1, `dilpell.py` gives `v(q̃₂) ↦ 2v − 18` on all 250 sets, the `q₁` exception (`−10`) on 24 sets, and the
  certificate law `−4N` on 234. The note's counts (`220` / `30`, `229` / `21`) come from an unrecorded seed.
- **`u_three_all.py`.** The script reads `h*` off lift 0 and fits `b` per family (review issue 8).

## Section M21 (lanes L3 and L2, 2026-10-11): the byte form, the lift-change lemma, the orbit frame

Committed harness: `experiments/o026mn_byte_form_lift_change.py` (about 15 s). The scripts below are the scratch runs behind its claims. Unlike
the older scripts above, the L3 scripts read and write their data files next to themselves, not in the working directory.

| script | claim | runtime | output (not committed) |
|---|---|---|---|
| `fastcyc.py`, `cyc2n.py`, `committee_exact.py` | helpers: numpy negacyclic arithmetic and the all-lift batch certificate (lane L1); the unreduced cyclic-ring certificate and the fold law; the exact committee form of DISCUSSION 38.4, cleared of denominators | — | — |
| `census_lifts64.py` | M21 claim 5 at 64: all 715 Galois representatives × 128 lifts | 20–30 s | `census_lifts64.jsonl` (715 rows: `cs`, `E`, `vS1`, `sk`, `v` per lift) |
| `census_lifts128.py` | M21 claim 5 at 128: 8,276 class sets × 128 lifts (all 3,276 through the octagon `{1, 33, 65, 97}`, 2,500 two-pair sets without an octagon, 2,500 random; seed 128) | 12 min | `census_lifts128.jsonl` (8,276 rows, same fields plus `kind`) |
| `u_lane_checks.py` | M21 claims 1–3, 5: committee-term parities, fold law, binomial lift expansion, lift-change bound (17,920 differences at 64, 4,480 at 128), and the census numbers read from the two jsonl files | 8–11 s | stdout; needs both jsonl files |
| `orbit_cascade.py`, `orbit_fiber.py`, `common.py` (lane L2) | M21 claim 4: the orbit's normal-form cascade, 2,048 / 2,048, against the naive M19 transfer, 1,376 / 2,048; `orbit_fiber.py` gives the even/odd split per point | 27 s; a few s | `orbit_u.json`; stdout |

Regenerate with `python3 census_lifts64.py` and `python3 census_lifts128.py`, then run `python3 u_lane_checks.py`. The `census_lifts64.py` copy
enumerates the 11,440 class sets itself rather than reading `acc64.jsonl`. Its orbit representatives therefore differ from the scratch run's,
but on all 715 orbits `E`, `sk` and the multiset of `v(G)` over the 128 lifts are identical. The scratch counts for the lift-change lemma
(320,320 single-lift differences at 64, equality on 76,800) came from a lane scratch run over `census_lifts64.jsonl` (`t4.py`, not copied). `u_lane_checks.py` re-checks
a 40-set subset.

The prize is not proved.
