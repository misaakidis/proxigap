#!/usr/bin/env python3
"""TASK #177 ITEM 2: #150's distortion profile D(l), now a THREE-WAY
DISCRIMINATOR between three banked/named shapes:
  (i)   Landauer emission: GEOMETRIC, D(l) ~ n/2^l, monotone, no structure.
  (ii)  R93 holographic distortion: PLATEAU, then OSCILLATION, then
        BLOW-UP.
  (iii) The stabilizer ladder: k = log2(n) STEPS -- plateaus separated
        by drops, one per rung of translation symmetry lost.

INDEX CONVENTION, CHECKED FIRST (per instruction): l here is the
BAND-SHELL index used throughout this session and the corpus's mass/
ramification ladder (R50.3: m_l = gcd(r,n) = 2^l at row r=2^l), l =
v_2(r) for band row r, cumulative q_l = min(2^(l+1)-1, q), crystal
block size D_l = 2^(l+1). This is DIFFERENT from the domain-side "fold
tower" index v (R34/R35: "the fold tower is indexed by v in {0,...,20}",
21 elements at the prize, n=2^21) -- v indexes DOMAIN subgroup depth
(range log2(n)), while l indexes the much shorter BAND (range log2(q)).
They coincide in RANGE only because this reconstruction sets q=n (to
maximize the reachable shell tower for small feasible n); at the actual
prize q << n and l is a short PREFIX of the much longer v-tower. Any
shape finding here characterizes only the shallowest few rungs.

COMPUTATIONAL CEILING (found and confirmed before committing to a
design): block-capability at shell l needs t >= D_l = 2^(l+1)
(a full block must fit), and disjointness needs 2t <= n, so the
SMALLEST n admitting shell l needs n >= 2^(l+2). For l=3 (D=16) this
forces n>=32, t>=16 -> C(32,16)=601,080,390, 40x over the 15M safety
cap -- and C(n,16) is SMALLEST at exactly that minimal n, so no larger
n helps either. l=0,1,2 (D=2,4,8) are the full reachable range for
EXHAUSTIVE census at this session's resources -- not a bug, a hard
combinatorial wall, confirmed by sweeping every individual q_l=1..15 at
the smallest possible prime for n=16 (sporadic count hits exactly 0 at
q_l=3 and STAYS exactly 0 through q_l=15, ruling out "a smaller prime
would reveal more" -- 17 is already the smallest prime n=16 admits).

METHOD: identical machinery to experiments/spectral_distortion_profile.py
(census_cumulative = census_with_witnesses, is_block_config, d0, all
from pte_pair_census.py, unchanged), run across three (n,t,p) cells
spanning n=16..64 and p=17..10^7 (four orders of magnitude) to test
whether the shape is prime-independent.

MEMORY ESTIMATE (the OOM rule): all three cells have C(n,t) <= 10.5M,
under the safety cap; n=32's t=8 needed a LARGE prime (~10^7) to avoid
the O(bucket^2) blowup at shell l=0 (q_l=1, weak constraint -> huge
buckets at small p) -- confirmed by a direct timeout at p=97 before
this was diagnosed and fixed.

Exact integer arithmetic throughout. Checkpointed per (n,t,p,l). House
conventions.
Run: python3 experiments/d150_three_way_discriminator.py
"""
import json
import os
import sys
import time
from math import comb

sys.path.insert(0, "/home/user/proxigap")
from experiments.pte_pair_census import (  # noqa: E402
    is_prime, order_n_generator, census_with_witnesses, is_block_config, d0)

CHECKPOINT_PATH = ("/tmp/claude-0/-home-user-proxigap/"
                    "6b9c8676-a956-5101-91e6-26a11141cfaa/scratchpad/"
                    "d150_three_way_discriminator_CHECKPOINT.json")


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


def run_shell(n, t, p, l, state):
    key = f"n{n}_t{t}_p{p}_l{l}"
    if key in state:
        print(f"  [SKIP, checkpointed] {key}")
        return state[key]

    assert is_prime(p) and (p - 1) % n == 0
    q_l = min(2 ** (l + 1) - 1, n)
    D = d0(q_l)
    gen = order_n_generator(p, n)
    pts = [pow(gen, i, p) for i in range(n)]
    pow_table = [tuple(pow(x, r, p) for r in range(1, q_l + 1)) for x in pts]

    t0 = time.time()
    hist = census_with_witnesses(pow_table, n, t, q_l, p)
    dt = time.time() - t0
    total = sum(1 if isinstance(v, int) else len(v) for v in hist.values())
    assert total == comb(n, t), f"MISCOUNT {total} != {comb(n,t)}"

    n_block = 0
    n_sporadic = 0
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
                if D <= n and is_block_config(v[i], n, D) and is_block_config(v[j], n, D):
                    n_block += 1
                else:
                    n_sporadic += 1
    tot = n_block + n_sporadic
    D_l = n_sporadic / tot if tot else None

    result = dict(n=n, t=t, p=p, l=l, q_l=q_l, D=D, n_block=n_block,
                  n_sporadic=n_sporadic, D_l=D_l, dt=dt)
    print(f"  n={n} t={t} p={p} l={l}: q_l={q_l} D={D} block={n_block} "
          f"sporadic={n_sporadic} D(l)={D_l}  [{dt:.2f}s]")
    state[key] = result
    save_checkpoint(state)
    return result


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    state = load_checkpoint()
    print(f"checkpoint: {CHECKPOINT_PATH}  ({len(state)} shells already done)\n")

    cells = [
        (16, 8, 17, [0, 1, 2, 3]),           # smallest valid prime for n=16
        (32, 8, 10000481, [0, 1, 2, 3]),     # large prime, avoids O(bucket^2) at l=0
        (64, 4, 1000193, [0, 1, 2, 3, 4]),   # t=4 (t=8 infeasible: C(64,8)=4.4B)
    ]
    profiles = {}
    for n, t, p, ls in cells:
        print(f"--- n={n} t={t} p={p} ---")
        profile = {}
        for l in ls:
            res = run_shell(n, t, p, l, state)
            profile[l] = res["D_l"]
        profiles[f"n{n}_t{t}_p{p}"] = profile
        print()

    print("=" * 100)
    print("RAW D(l) CURVES")
    print("=" * 100)
    for key, profile in profiles.items():
        row = "  ".join(f"l={l}:{d:.4f}" if d is not None else f"l={l}:VACUUM"
                         for l, d in sorted(profile.items()))
        print(f"{key}: {row}")


if __name__ == "__main__":
    main()
