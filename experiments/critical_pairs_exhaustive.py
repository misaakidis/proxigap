#!/usr/bin/env python3
"""TASK #161: exhaustive critical-pair type count at the matched cells
(spec relayed by the coordinator, no TaskGet access) -- the decisive
upgrade of #137's sampled constant-2 result. C(n,2) and C(n,4) are tiny
at n=32/64 (496, 2016, 35960, 635376), so EXHAUSTIVE enumeration (every
disjoint syndrome-matching pair, not a <=20-witness sample) is cheap;
this is not a scale problem, it is a completeness problem the sampled
#137 pass left open on purpose.

CELLS: antipodal (q=1, D=2, t=2) at n=32 and n=64, sharing prime p=193
for a genuinely matched comparison (plus each cell's OTHER established
prime for a same-n cross-check); D=4 matched pair (q=3, t=4) at n=32
and n=64, sharing p is not directly available (different valid-prime
sets) so each n's own two established primes are used instead.

METHOD: full census_with_witnesses (ALL witnesses, no cap), classify
every disjoint syndrome-matching pair as block/sporadic exactly as
before, then run the EXACT AGL-only and full-wreath canonicalization
(experiments/critical_pairs_mod_symmetry.py's own functions, reused
unchanged) over the COMPLETE sporadic set.

MEMORY ESTIMATE (the OOM rule): all four (n,t) combinations have
C(n,t) <= 635,376 -- far under the ~30M safe-exhaustive cap, and the
O(bucket^2) pairing risk is bounded since q=1 or 3 (small) but t is
also small (2 or 4), keeping total pair-checks bounded (verified by
direct run, not just estimated, before committing results).

Exact integer arithmetic throughout. Checkpointed per (n,t,q,p).
House conventions.
Run: python3 experiments/critical_pairs_exhaustive.py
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
                    "critical_pairs_exhaustive_CHECKPOINT.json")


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

    cells = [
        # antipodal, matched: p=193 shared by BOTH n=32 and n=64's
        # established valid-prime lists
        (32, 2, 1, 193), (64, 2, 1, 193),
        # same-n cross-checks at the antipodal cell's OTHER established prime
        (32, 2, 1, 97), (64, 2, 1, 257),
        # D=4 matched pair (q=3, t=4), each n's own established primes
        (32, 4, 3, 97), (32, 4, 3, 193),
        (64, 4, 3, 193), (64, 4, 3, 257),
    ]
    for n, t, q, p in cells:
        run_cell(n, t, q, p, state)

    print("\n" + "=" * 100)
    print("VERDICT: is constant-2 (antipodal, full wreath) EXACT?")
    print("=" * 100)
    for n in (32, 64):
        for p in (193, 97 if n == 32 else 257):
            key = f"n{n}_t2_q1_p{p}"
            if key in state:
                r = state[key]
                print(f"  n={n} p={p}: EXHAUSTIVE raw_sporadic={r['raw_sporadic_EXHAUSTIVE']}  "
                      f"types(FULL wreath)={r['types_full_wreath']}  "
                      f"types(AGL only)={r['types_agl_only']}")

    print("\nD=4 matched pair:")
    for n in (32, 64):
        for p in ((97, 193) if n == 32 else (193, 257)):
            key = f"n{n}_t4_q3_p{p}"
            if key in state:
                r = state[key]
                print(f"  n={n} p={p}: EXHAUSTIVE raw_sporadic={r['raw_sporadic_EXHAUSTIVE']}  "
                      f"types(FULL wreath)={r['types_full_wreath']}  "
                      f"types(AGL only)={r['types_agl_only']}")


if __name__ == "__main__":
    main()
