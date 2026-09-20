# (★′) — the exact count on the prize parameters

**What is being counted.** O026 §157: the ternary attack at rung `8192` gives `3^{82} = 2^{129.96} > ε|F| = 2^{126.86}` bad parameters
*provided* distinct ternary vectors give distinct values `e_1(Y) mod r`. That distinctness is the statement

> **(★′)** the rank-84 lattice `L = {v ∈ ℤ^84 : Σ_j v_j g^{a_j} ≡ 0 (mod r)}` (`r` the BLS12-381 scalar field order, `g` a primitive 256th
> root of unity mod `r`, exponents `a_j` = the 82 chosen antipodal pairs and the parity gadget `127, 126`; `det L = r`) has **no non-zero
> vector in the box** `|v_j| ≤ 2` (`j < 82`), `|v_j| ≤ 1` (`j = 82, 83`).

So it is a *short-vector enumeration* (the corpus's TIV regime: the box has `2^{193.6}` points against `r = 2^{254.9}`, absence is
generic with 61 bits of margin) certifying the *ternary* family. It decides the attack half only: `a^* > 8192` over `𝔽_r`.
**It does not prove the prize** — the safety half at `8193` ((★)/(F), Step B, (K)) is open.

**Method** (`star_count.c`). Depth-first enumeration in a BKZ-reduced basis with **no heuristic pruning**; two rigorous cuts:
the ball of radius² `330` that contains the box, and a Hölder cut — for `v` in the box and `p = π_k(v)` a Gram–Schmidt projection,
`|p|² = ⟨p, v⟩ ≤ Σ_j β_j|p_j|` (`β` the half-widths of the box), plus `|y_k||b_k^*|² ≤ Σ_jβ_j|b^*_{k,j}|`. The Hölder cut brings the tree
from `≈ 2^{54}` nodes (ball only, BKZ-40 basis) to `≈ 2^{39}` (Knuth estimate, BKZ-60 basis). Cuts are evaluated in double precision
with a relative margin `10^{-6}`; every vector that reaches a leaf is recomputed and tested in exact integer arithmetic.

**Files.**
- `star_prepare.py` — verifies a basis in exact arithmetic (every row in `L`; `|det| = r`, so the rows span all of `L`) and exports it.
- `basis_bkz40.json` (from the O026 session), `basis_bkz60v.txt` (BKZ-60 by the fplll command-line tool, verified by `star_prepare.py`).
- `star_count.c` — the enumerator. `est` mode: Knuth estimate of the tree size. `run` mode: the enumeration, split into jobs.
- `star_selftest.py` — toy lattices of the same shape (dimension 10) against brute force: 8/8 trials agree (2026-09-20).
- `star_run.sh` — **start or resume**. `run_bkz60/` — the state and the logs of the run in progress.

**State and logs** (`run_bkz60/`).
- `done.log` — the state: a header (basis hash, split level, number of jobs) and one line per finished job
  (`J id nodes leaves deepest-level seconds`). Append-only; a job interrupted by a stop is simply redone. Not committed (large).
- `progress.log` — one line a minute: jobs, nodes against the estimate, rate, deepest level reached, ETA.
- `findings.log` — **everything interesting**: every non-zero lattice vector that survives to a leaf (with its exact norm² and whether
  it lies in the box — a line starting `!!! VECTOR IN THE BOX` would *refute* (★′)), each new deepest level, jobs slower than 10 min.
- `status.json` — the last summary, machine-readable.

**To resume after a reboot or a stop:** `./star_run.sh [threads]`. To stop: `pkill -TERM -x star_count` (it finishes nothing, loses
only the jobs in flight). The run is complete when `progress.log` ends with `COMPLETE`; then (★′) holds iff `findings.log` has no
`VECTOR IN THE BOX` line. For a certificate-grade statement, record with the result: the basis hash, the exact verification by
`star_prepare.py`, the self-test, the margin `TOL`, and (recommended) a second run on the BKZ-40 basis or with another split as a
cross-check of the node counts.
