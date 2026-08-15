#!/usr/bin/env python3
"""ROUND 84 -- the holes in R81's gap map, closed by a rotation-quotiented search.

R81/R83's completed sweep (notes/data_gapmap_par_20260816.jsonl, 252/252 cells)
left the single most informative cell in the whole design untested: (n,w,s) =
(256,4,7) at p=257, whose orbit first moment is 12.8 -- 36x larger than any cell
that WAS swept, and the only cell where R58's law predicts a FAMILY rather than
a single orbit.  It was dropped because the 3+4 meet-in-the-middle needs
C(256,4) = 174,792,640 rows.

THE FIX (worth more than the cell): the whole problem is rotation-equivariant,
so every solution can be rotated to contain the element index 0.  Enumerate only
sets containing 0 and split the REMAINING s-1 elements evenly:

    (256,4,7):  C(255,3) = 2,731,135 per side   instead of   C(256,4) = 174.8M
    (512,4,7):  C(511,3) = 22,175,395 per side  instead of   C(512,4) = 2.83G

a factor ~n/s saving, which is what puts these cells in reach at all.  Each
orbit is found s times (once per element rotated to 0), so #orbits = N_0/s when
stabilisers are trivial -- and the stabiliser is measured, not assumed.

Every hit is re-verified directly against sum_{i in S} zeta^{r i} = 0, r=1..w.
"""
import json
import math
import os
import sys
import time
from itertools import combinations

import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "..", "notes", "data_gapmap_holes_20260816.jsonl")


def isprime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def primitive_root_of_unity(p, n):
    assert (p - 1) % n == 0
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if all(pow(z, n // q, p) != 1 for q in (2,) if n % q == 0):
            return z
    raise RuntimeError


def subset_syndromes(idx_arr, pw, p, w):
    """idx_arr: (m, t) int32 of domain indices.  returns (m, w) residues."""
    acc = np.zeros((idx_arr.shape[0], w), dtype=np.int64)
    for c in range(idx_arr.shape[1]):
        col = idx_arr[:, c]
        for r in range(w):
            acc[:, r] += pw[r][col]
    return (acc % p).astype(np.int64)


def pack(res, p, w):
    """lexicographic-comparable int64 key; guarded so p^w never overflows."""
    key = np.zeros(res.shape[0], dtype=np.int64)
    for r in range(w):
        key = key * p + res[:, r]
    return key


def combos_array(pool, t):
    return np.fromiter((i for c in combinations(pool, t) for i in c),
                       dtype=np.int32).reshape(-1, t)


def cell(n, p, w, s, verbose=True):
    """exhaustive over all s-subsets of mu_n CONTAINING index 0."""
    t0 = time.time()
    assert p ** w < 2 ** 62, "packing would overflow"
    z = primitive_root_of_unity(p, n)
    pw = [np.array([pow(z, (r + 1) * i, p) for i in range(n)], dtype=np.int64)
          for r in range(w)]

    rest = s - 1
    a = rest // 2
    b = rest - a
    pool = list(range(1, n))
    A = combos_array(pool, a)
    B = combos_array(pool, b)
    synA = subset_syndromes(A, pw, p, w)
    synB = subset_syndromes(B, pw, p, w)
    # need syn({0}) + synA + synB = 0, and syn({0})_r = zeta^0 = 1
    keyA = pack(synA, p, w)
    tgt = pack(((-1 - synB) % p).astype(np.int64), p, w)

    order = np.argsort(keyA, kind="stable")
    keyA_s = keyA[order]
    lo = np.searchsorted(keyA_s, tgt, side="left")
    hi = np.searchsorted(keyA_s, tgt, side="right")

    found = set()
    raw = 0
    for j in np.nonzero(hi > lo)[0]:
        Bj = B[j]
        for pos in range(lo[j], hi[j]):
            Ai = A[order[pos]]
            raw += 1
            S = (0,) + tuple(int(v) for v in Ai) + tuple(int(v) for v in Bj)
            if len(set(S)) != s:
                continue
            found.add(tuple(sorted(S)))

    # direct re-verification, no reliance on the meet-in-the-middle
    verified = []
    for S in sorted(found):
        if all(sum(pow(z, r * i, p) for i in S) % p == 0 for r in range(1, w + 1)):
            verified.append(S)
    assert len(verified) == len(found), "a meet-in-the-middle hit failed direct check"

    # structure: rotation stabiliser, and whether S is a union of mu_d-cosets
    stabs, cosets = [], 0
    for S in verified:
        ss = set(S)
        stab = sum(1 for g in range(n) if {(i + g) % n for i in ss} == ss)
        stabs.append(stab)
        d = n // stab if stab else n
        is_coset = stab > 1 and all(((i + n // stab) % n) in ss for i in ss)
        cosets += bool(is_coset)

    fm = n ** (s - 1) / (math.factorial(s) * p ** w)
    n0 = len(verified)
    orbits = n0 / s                      # exact when stabilisers are trivial
    rec = {"kind": "hole", "n": n, "p": p, "w": w, "s": s, "a": a,
           "sets_containing_0": n0, "orbits_est": orbits,
           "orbit_first_moment": fm,
           "obs_over_pred": (orbits / fm) if fm > 0 else None,
           "stab_hist": {str(k): stabs.count(k) for k in sorted(set(stabs))},
           "cosets": cosets, "noncoset": n0 - cosets,
           "raw_matches": raw, "secs": round(time.time() - t0, 1),
           "sideA": int(A.shape[0]), "sideB": int(B.shape[0])}
    if verbose:
        print(f"  n={n:>5} p={p:>6} w={w} s={s} | sides {A.shape[0]:>10,}/"
              f"{B.shape[0]:>10,} | sets(0 in S)={n0:>6}  orbits~{orbits:>8.2f}  "
              f"pred {fm:>9.4g}  obs/pred "
              f"{(orbits/fm if fm else 0):>7.2f}  [{rec['secs']}s]", flush=True)
    return rec, verified


def sweep(n, w, s, nprimes=6):
    out = []
    k, taken = 1, 0
    while taken < nprimes and k < 200000:
        p = k * n + 1
        k += 1
        if p <= w or not isprime(p) or p ** w >= 2 ** 62:
            continue
        rec, _ = cell(n, p, w, s)
        out.append(rec)
        taken += 1
        if rec["orbit_first_moment"] < 1e-6:
            break
    return out


if __name__ == "__main__":
    plan = [(16, 4, 6), (16, 4, 7), (16, 5, 7),
            (256, 4, 7), (256, 5, 7), (512, 4, 7)]
    if len(sys.argv) > 1:
        plan = [tuple(int(x) for x in a.split(",")) for a in sys.argv[1:]]
    print("=" * 100)
    print("ROUND 84 -- gap-map holes, rotation-quotiented")
    print("=" * 100)
    with open(OUT, "a") as fh:
        for (n, w, s) in plan:
            print(f"\n(n,w,s) = ({n},{w},{s})")
            for rec in sweep(n, w, s):
                fh.write(json.dumps(rec) + "\n")
                fh.flush()
