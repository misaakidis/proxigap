#!/usr/bin/env python3
"""TASK #167: the q=2 third-type test -- R102's registered forward
prediction, direct continuation of #161's decisive exhaustive
type-count machinery.

#161 found EXACTLY 2 full-wreath types among sporadic (non-block)
critical pairs at the matched t=2 antipodal cells (q=1, D=d0(1)=2),
confirmed exhaustive and exact across n=32/64 and multiple primes.

R102's mechanism: the argument that pins the type count at 2 depends on
syndrome matching forcing a sigma-pair (flip/antipodal) exclusion that
"kills only ODD rows" of the band. At q=1 there is only one row (row 1,
odd) so the exclusion is total and only 2 types survive. At q=2 (rows 1
AND 2, odd and even) the mechanism predicts the EVEN row (row 2) does
not carry the same exclusion force, so a THIRD full-wreath type should
appear among the (now necessarily all-sporadic, since D=d0(2)=4 > t=2
makes block-form impossible for t=2 2-subsets) syndrome-matching pairs.

MID-TASK CORRECTION (found before the main run, kept because it is
itself informative): a literal same-t=2 test at q=2 is DEGENERATE, not
just "no third type" -- it has ZERO critical pairs at all (block=0 AND
sporadic=0, verified exhaustively at n=16 and n=32). Reason: D=d0(2)=4
excludes block form for t=2 (as intended), but ALSO the extra row-2
constraint makes even ACCIDENTAL syndrome collisions between two
disjoint 2-subsets vanishingly rare (2 simultaneous equations mod p vs
1), and there is no algebraic identity forcing row-2 to vanish at t=2
the way it does for antipodal pairs at q=1 (an antipodal pair's row-1
sum is IDENTICALLY 0 since g^i and g^{i+n/2} sum to g^i(1 + (-1)) = 0;
no analogous identity exists for a non-block 2-subset's row-2 sum). So
"third type or ceiling stays 2" cannot even be ASKED at t=2 -- there is
no ceiling of any kind to compare. This is reported as its own finding.

THE REAL TEST: the natural D=4 analog of #161's "single-block-scale"
design (t=2=D at q=1) is t=4=D at q=2 -- exactly ONE block's worth,
j=t/D=1, matching the j=1 scale of the original decisive test exactly
(not #57/#161's other D=4 cells, which also happen to be at t=4,j=1 --
this reuses the SAME (n,p) cells already run for q=3 in #161, so the
q=2-vs-q=3 comparison at fixed D=4,t=4,j=1 is a direct, clean,
same-scale cross-check). #161 already found q=3,D=4,t=4 gives NO
constant type count (11, 1, 138, 82 across 4 matched cells) -- i.e.
already far more than 2. This task asks: does q=2 (only rows 1,2 --
ONE odd, ONE even) ALSO exceed 2, or does it uniquely stay at 2 like
q=1's one-odd-row-only case? That is the decisive q=1(1 odd row, D=2)
vs q=2(1 odd + 1 even row, D=4) vs q=3(2 odd + 1 even row, D=4)
comparison the mechanism actually predicts.

DECISIVE READING: q=2,t=4 types_full_wreath > 2 => R102's mechanism (an
even row is enough to break the 2-type exclusion, odd rows alone are
special) is CONFIRMED, and matches q=3's already-banked >2 result.
types_full_wreath stays at exactly 2 => the "odd rows only" mechanism is
wrong or incomplete (q=2's lone even row does NOT break the exclusion
even though q=3's does) -- also decisive, in the other direction.

METHOD: identical to experiments/critical_pairs_exhaustive.py (imported
directly, unchanged) -- full census_with_witnesses (all witnesses, no
cap), classify every disjoint syndrome-matching pair (all sporadic
here), exact AGL-only and full-wreath (AGL + S_{n/D} block-relabeling)
canonicalization over the complete set.

CELLS: n=16 q=2 t=2 (p=97, established valid prime, p-1=96=16*6), n=32
q=2 t=2 at p=193 and p=97 (both already validated primes for n=32 in
#161, so this is a DIRECT same-prime comparison against the q=1 data
already on record: n32_t2_q1_p193 and n32_t2_q1_p97, types_full_wreath=2
both).

MEMORY ESTIMATE (the OOM rule): C(16,2)=120, C(32,2)=496, both trivial;
same regime and code path already validated safe in #161.

Exact integer arithmetic throughout. Checkpointed per (n,t,q,p). House
conventions.
Run: python3 experiments/q2_third_type_test.py
"""
import json
import os
import sys
import time
from math import comb

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, census_with_witnesses, d0, is_block_config)
from experiments.critical_pairs_mod_symmetry import (  # noqa: E402
    agl_group, canonical_agl, canonical_full, bits)

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "q2_third_type_test_CHECKPOINT.json")


def load_checkpoint():
    if os.path.exists(CHECKPOINT_PATH):
        with open(CHECKPOINT_PATH) as f:
            return json.load(f)
    return {}


def save_checkpoint(state):
    os.makedirs(os.path.dirname(CHECKPOINT_PATH), exist_ok=True)
    tmp = CHECKPOINT_PATH + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=1)
    os.replace(tmp, CHECKPOINT_PATH)


def run_cell(n, t, q, p, state):
    key = f"n{n}_t{t}_q{q}_p{p}"
    if key in state:
        print(f"  [SKIP, checkpointed] {key}")
        return state[key]

    assert is_prime(p) and (p - 1) % n == 0
    D = d0(q)
    gen = order_n_generator(p, n)
    pts = [pow(gen, i, p) for i in range(n)]
    pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]

    t0 = time.time()
    hist = census_with_witnesses(pow_table, n, t, q, p)
    dt_census = time.time() - t0
    total = sum(1 if isinstance(v, int) else len(v) for v in hist.values())
    assert total == comb(n, t), f"MISCOUNT {total} != {comb(n,t)}"

    all_sporadic = []
    n_block = 0
    for k, v in hist.items():
        if isinstance(v, int):
            continue
        L = len(v)
        for i in range(L):
            for j in range(L):
                if i == j:
                    continue
                if v[i] & v[j] != 0:
                    continue
                if is_block_config(v[i], n, D) and is_block_config(v[j], n, D):
                    n_block += 1
                else:
                    all_sporadic.append((v[i], v[j]))
    dt_pairs = time.time() - t0 - dt_census
    raw_sporadic = len(all_sporadic)

    t0b = time.time()
    agl = agl_group(n)
    types_agl = set()
    types_full = set()
    reps_agl = {}
    reps_full = {}
    for bmA, bmB in all_sporadic:
        ca = canonical_agl(bmA, bmB, n, agl)
        cf = canonical_full(bmA, bmB, n, agl, D)
        types_agl.add(ca)
        types_full.add(cf)
        reps_agl.setdefault(ca, (bmA, bmB))
        reps_full.setdefault(cf, (bmA, bmB))
    dt_types = time.time() - t0b

    result = dict(
        n=n, t=t, q=q, p=p, D=D, total_pairs_exhaustive=comb(n, t),
        n_block_pairs=n_block, raw_sporadic_EXHAUSTIVE=raw_sporadic,
        types_agl_only=len(types_agl), types_full_wreath=len(types_full),
        representatives_agl=[dict(A=bits(a, n), B=bits(b, n)) for a, b in
                              [reps_agl[k] for k in sorted(types_agl)]][:10],
        representatives_full=[dict(A=bits(a, n), B=bits(b, n)) for a, b in
                               [reps_full[k] for k in sorted(types_full)]],
        dt_census=dt_census, dt_pairs=dt_pairs, dt_types=dt_types)
    print(f"  {key}: D={D}  total={comb(n,t):,}  block={n_block}  "
          f"EXHAUSTIVE sporadic={raw_sporadic}  "
          f"types(AGL)={len(types_agl)}  types(FULL)={len(types_full)}  "
          f"[census {dt_census:.2f}s, pairs {dt_pairs:.2f}s, types {dt_types:.2f}s]")
    state[key] = result
    save_checkpoint(state)
    return result


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} cells already done)\n")

    degenerate_check = [
        (16, 2, 2, 97),
        (32, 2, 2, 193),
    ]
    print("--- degeneracy check: t=2 (same t as #161) at q=2 ---")
    for n, t, q, p in degenerate_check:
        run_cell(n, t, q, p, state)

    cells = [
        (16, 4, 2, 97),
        (32, 4, 2, 97),
        (32, 4, 2, 193),
    ]
    print("\n--- THE REAL TEST: t=4=D (j=1, single-block scale) at q=2 ---")
    for n, t, q, p in cells:
        run_cell(n, t, q, p, state)

    print("\n" + "=" * 100)
    print("VERDICT: does a THIRD full-wreath type appear at q=2 (vs the exact 2 at q=1, D=2)?")
    print("=" * 100)
    print("degeneracy check (t=2, q=2):")
    for n, t, q, p in degenerate_check:
        key = f"n{n}_t{t}_q{q}_p{p}"
        r = state[key]
        print(f"  n={n} q={q} p={p}: total={r['total_pairs_exhaustive']}  block={r['n_block_pairs']}  "
              f"sporadic={r['raw_sporadic_EXHAUSTIVE']}  types(FULL)={r['types_full_wreath']}")
    print("\nthe real test (t=4=D, q=2):")
    for n, t, q, p in cells:
        key = f"n{n}_t{t}_q{q}_p{p}"
        r = state[key]
        print(f"  n={n} q={q} p={p}: EXHAUSTIVE raw_sporadic={r['raw_sporadic_EXHAUSTIVE']}  "
              f"types(FULL wreath)={r['types_full_wreath']}  "
              f"types(AGL only)={r['types_agl_only']}")


if __name__ == "__main__":
    main()
