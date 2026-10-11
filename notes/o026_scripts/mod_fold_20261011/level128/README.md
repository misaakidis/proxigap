# Level-128 lift law of the two-pair seeds: scratch scripts (mod + fold plane note, section M22; harness `experiments/o026mo_lift_law_128.py`)

These are the scratch scripts behind the level-128 lift law. They are kept so that every count in o026mo's docstring can be
regenerated. The data files (`*.pkl`, `*.txt`, `*.log`) are **not** committed; the commands below regenerate them.

**Working directory.** Every script reads and writes its data in the **current directory**:
- `lib.load(n)` opens `c{n}.pkl`;
- `bitmask_test.py` opens `quad_log128_{3,4}.pkl`.

Run all commands from one data directory, for example `mkdir -p /tmp/l128 && cd /tmp/l128`, calling the scripts by their path in this
folder. Imports between the scripts resolve through the script directory, so nothing needs editing. `fastcyc.py` (self-test) and
`verify128.py` import `o026gi_coset_law` / `o026kj_rotation_pencil` from `../../../../experiments`, a path relative to this folder; it
resolves as long as the folder stays at `notes/o026_scripts/mod_fold_20261011/level128/`. If the folder moves, edit that one
`sys.path.insert` line in each of the two files.

Runtimes below were measured on the campaign machine under load. `S` stands for the path of this folder.

## Order of regeneration

```bash
S=$(git rev-parse --show-toplevel)/notes/o026_scripts/mod_fold_20261011/level128   # run inside the repository
mkdir -p /tmp/l128 && cd /tmp/l128
python3 $S/census2p.py 64  c64.pkl  4      # 280 representatives, ~5 s
python3 $S/census2p.py 128 c128.pkl 5      # 10,920 representatives, ~7.5 min on 5 processes
python3 $S/quad_log.py 128 3 > quad_log128_3.txt   # writes quad_log128_3.pkl
python3 $S/quad_log.py 128 4 > quad_log128_4.txt   # writes quad_log128_4.pkl
python3 $S/oct_log.py 64;  python3 $S/oct_log.py 128 > oct_log128.txt   # writes oct_log64.pkl, oct_log128.pkl
```
Everything else reads these files.

## Scripts

| script | claim it supports | runtime | output |
|---|---|---|---|
| `fastcyc.py` | Exact numpy port of `Cyc.G` / `Cyc.val`: `Fast` (one certificate) and `Batch` (all lifts of one class set at once). Overflow is guarded by an L1 bound. The valuation uses Lucas' theorem (superset-sum parity) after dividing out the common power of 2. `python3 fastcyc.py` checks it against `Cyc` at 64 and 128 (certificates, valuations, skeleton). | ~2 s | the lines `64 agree …`, `128 agree …` |
| `census2p.py n out.pkl [nproc] [a-filter]` | Claim (1): every Galois representative of a seven-point class set with exactly two quarter-turn pairs, all 128 lifts. Representatives are canonicalised by min over the 32 multipliers. | 64: ~5 s; 128: ~7.5 min (5 processes) | pickle: a list of `{cs, a, sk, E, fe[128]}`; `a` = v2 of the pair offset, `fe[L]` = floor excess at lift pattern `L` (bit `i` lifts `cs[i]`). At 64 it reproduces M18 on all 7,168 certificates. |
| `lib.py` | Shared tools: `expand`, orbit expansion that moves the class set and the lifts together; `lift_profile`, which reports free / handedness-only / multi; handedness; the F_2-affine fitter. | — | — |
| `law128.py` | Claim (2): the closed rule `u_law(cs, ks, sk)` in log coordinates (class = 5^e). The same rule is inlined in o026mo. | — | — |
| `verify128.py` | Claim (2): (A) all 1,397,760 census certificates; (B) 20,000 random Galois images; (C) 2,400 fresh certificates on 600 random class sets; (D) named rows of §131 recomputed with the reference `Cyc`. Needs `c128.pkl`. | ~25–50 s | `(A) … 0 mismatches`, `(B) … 0 mismatches`, `(C) … 0 mismatches`, `(D) …` |
| `oct_hand_check.py` | Claim (3): the intrinsic octagon handedness law on every class set and lift of the octagon equality family, by orbit expansion. Needs `c64.pkl` and `c128.pkl`. | ~15 s | `n = 64: 24 … 384 class sets, 49152 certificates ok, 0 bad` and `n = 128: 136 … 4352 class sets, 557056 certificates ok, 0 bad` |
| `w80_cancel.py` | Claim (4): the W = 80 band, dominated against cancelling (§173's one-pair values), at lift 0 plus 2 random lifts per representative. Needs `c128.pkl`. | ~75 s | `sk 32 dominated u=0: 1584`, `sk 64 cancelling u=0: 1344`, `sk 76 cancelling u=…` |
| `quad_log.py n a` | The cousin tables in log coordinates (`P` at e = 0, `Q` at e = t), from which the W = 72 / W = 80 rules were read. Writes `quad_log{n}_{a}.pkl`. | ≤ 3 s | stdout: counts per (skeleton, profile) and the equality orbits |
| `oct_log.py n` | The octagon table in log coordinates (frame e(m) = 4): b and the intrinsic h~* per orbit. Writes `oct_log{n}.pkl`. | ≤ 2 s | stdout: per-orbit `(e1, e2) h~* = … b = …` |
| `bitmask_test.py` | Claim (5), negative: the W = 72 / 80 paddings are not affine, symmetric-affine or quadratic in the log digits of the singles. Needs `quad_log128_{3,4}.pkl`. | ~1 s | `beta bits 0,1,2 affine: [False, False, …]` |
| `bitmask_cls.py n a` | Claim (5), negative: the same F_2-rank test in additive class digits. It recovers M13's cousin bitmask at `64 3` (all True) and fails at `128 3` and `128 4`. Needs `c{n}.pkl`. | `64 3`: <1 s; `128 4`: ~4 s; `128 3`: ~7 s | `beta bit j affine in class digits: True/False` |

Every script ran clean from this folder, with the data in a separate directory, on 2026-10-11. The rerun of `census2p.py 64` reproduced
`c64.pkl` byte-for-byte in content (`==` on the unpickled lists).
