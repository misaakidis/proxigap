#!/usr/bin/env python3
"""
eps_pmin_sweep.py -- re-measure the Delsarte-LP hypothesis parameter `eps`
with p_min discipline.

DEFINITION (recovered verbatim from notes/delsarte_lp.md 2, 4, 8.1).
For a fibre (list) F = {M : E_w(M) = z}, |F| = L, the inner distribution is

     a_i = (1/L) * #{ ordered pairs (M,M') in F^2 : |M \\ M'| = i }

so a_0 = 1 and sum_i a_i = L.  With d0 = least power of two exceeding w, the
"allowed" classes are i in d0*Z (the char-0 coset exchanges) and

     eps(F) = sum_{i >= 1, d0 does not divide i} a_i

is the forbidden / "off-multiple" mass.  Equivalently L*eps(F) = the number of
ordered SPORADIC collision pairs in the fibre.  The LP result is

     Lambda_max <= (2n-2)(1 + 0.47*eps)        [delsarte_lp.md 4]

so `eps = poly(n)` would give `Lambda_max = poly(n)`.

WHY RE-MEASURE.  The banked claim is `eps = O(1)` (range 0 .. 7.71).  That survey
(delsarte_lp.md 8) used p in {193,257,449,769,1153,1217,1409} -- for n=32
(p_min=97) and n=64 (p_min=193) every one of those is at or above p_min, and the
n=64 rows are 2.3x-6x above it.  Meanwhile delsarte_lp.md 2 records eps = 28.44
at (n,p) = (16,17) -- p_min(16) = 17 -- which the 8 headline range EXCLUDES.
This is the same p_min omission that audit_G0_orbit_correction.md 6 found five
times elsewhere in the corpus.

Everything here is EXACT: full enumeration of all C(n,m) subsets, all p^w fibres.

Usage: python3 experiments/eps_pmin_sweep.py [n16|n32|n64|all]
"""
import sys, math, itertools
from collections import defaultdict

import numpy as np
from sympy import isprime

sys.path.insert(0, "/home/marios/source/proxigap/experiments")
from Nsp_prime_dependence import mu_list


def d0_of(w):
    d = 1
    while d <= w:
        d *= 2
    return d


def eps_for(p, n, m, w, S=None):
    """Exact: enumerate every m-subset, group into fibres, inner distribution.

    Returns dict with Lambda_max, eps at the extremal fibre, max/mean eps."""
    if S is None:
        S = mu_list(p, n)
    d0 = d0_of(w)
    idx = np.array(list(itertools.combinations(range(n), m)), dtype=np.int8)
    N = idx.shape[0]

    # bitmask of each subset (n <= 64)
    masks = np.zeros(N, dtype=np.uint64)
    for c in range(m):
        masks |= (np.uint64(1) << idx[:, c].astype(np.uint64))

    # syndrome key = sum of x^j over the subset, j = 1..w, packed base p
    Sarr = np.array(S, dtype=np.int64)
    key = np.zeros(N, dtype=np.int64)
    for j in range(1, w + 1):
        powj = np.mod(np.power(Sarr % p, j, dtype=object).astype(object), p)
        powj = np.array([int(v) for v in powj], dtype=np.int64)
        sj = powj[idx.astype(np.int64)].sum(axis=1) % p
        key = key * p + sj

    order = np.argsort(key, kind="stable")
    key_s, mask_s = key[order], masks[order]
    bounds = np.flatnonzero(np.diff(key_s)) + 1
    starts = np.concatenate(([0], bounds))
    ends = np.concatenate((bounds, [N]))

    Lmax, eps_ext, eps_max, eps_sum, nf, zero_ct = 0, 0.0, 0.0, 0.0, 0, 0
    for a, b in zip(starts, ends):
        L = b - a
        nf += 1
        if L == 1:
            zero_ct += 1
            continue
        mm = mask_s[a:b]
        # pairwise |M \ M'| = m - popcount(M & M')
        inter = np.bitwise_and(mm[:, None], mm[None, :])
        # popcount on uint64
        pc = np.zeros_like(inter, dtype=np.int16)
        v = inter.copy()
        while v.any():
            pc += (v & np.uint64(1)).astype(np.int16)
            v >>= np.uint64(1)
        dist = m - pc
        forb = (dist >= 1) & (dist % d0 != 0)
        e = forb.sum() / L
        eps_sum += e
        if e == 0:
            zero_ct += 1
        if e > eps_max:
            eps_max = e
        if L > Lmax:
            Lmax, eps_ext = L, e
    return dict(p=p, n=n, m=m, w=w, d0=d0, Lambda_max=Lmax, eps_ext=eps_ext,
                eps_max=eps_max, eps_mean=eps_sum / nf, frac0=zero_ct / nf,
                nfib=nf, A=math.comb(n, m) / p ** w)


def sweep(n, ms, ws, pmax, label):
    ps = [k * n + 1 for k in range(1, pmax // n + 1) if isprime(k * n + 1)]
    print(f"\n{'='*104}\n{label}:  n={n}, ALL primes p = 1 mod n up to {pmax} "
          f"(p_min = {ps[0]})\n{'='*104}")
    print(f"{'m':>3}{'w':>3}{'d0':>4}{'p':>7}{'p/p_min':>9}{'A':>10}"
          f"{'Lam_max':>9}{'eps_ext':>9}{'eps_max':>9}{'eps_mean':>10}"
          f"{'frac0':>8}{'eps/(L-1)':>11}")
    rows = []
    for m in ms:
        for w in ws:
            if m <= w:
                continue
            for p in ps:
                r = eps_for(p, n, m, w)
                rows.append(r)
                L = r["Lambda_max"]
                ratio = r["eps_ext"] / (L - 1) if L > 1 else float("nan")
                print(f"{m:>3}{w:>3}{r['d0']:>4}{p:>7}{p/ps[0]:>9.2f}{r['A']:>10.3f}"
                      f"{L:>9}{r['eps_ext']:>9.3f}{r['eps_max']:>9.3f}"
                      f"{r['eps_mean']:>10.3f}{100*r['frac0']:>7.1f}%{ratio:>11.3f}")
    return rows


def summarise(rows):
    print(f"\n{'='*104}\nSUMMARY\n{'='*104}")
    e = np.array([r["eps_max"] for r in rows])
    L = np.array([r["Lambda_max"] for r in rows], float)
    ee = np.array([r["eps_ext"] for r in rows])
    print(f"  max over sweep:  eps_max = {e.max():.3f}   eps_ext = {ee.max():.3f}   "
          f"Lambda_max = {L.max():.0f}")
    print(f"  banked claim was 'eps = O(1), range 0 .. 7.71' (delsarte_lp.md 8)")
    over = [r for r in rows if r["eps_max"] > 7.71]
    print(f"  rows exceeding the banked max 7.71: {len(over)} / {len(rows)}")
    for r in sorted(over, key=lambda r: -r["eps_max"])[:12]:
        print(f"     n={r['n']} m={r['m']} w={r['w']} p={r['p']:<6} "
              f"eps_max={r['eps_max']:8.3f}  eps_ext={r['eps_ext']:8.3f}  "
              f"Lambda_max={r['Lambda_max']}")
    # the equivalence prediction: eps should track Lambda_max
    ok = L > 1
    if ok.sum() > 2:
        c = np.corrcoef(ee[ok], L[ok] - 1)[0, 1]
        print(f"\n  EQUIVALENCE TEST  eps_ext vs (Lambda_max - 1):  corr = {c:.4f}")
        print(f"  ratio eps_ext/(Lambda_max-1): mean={np.mean(ee[ok]/(L[ok]-1)):.3f} "
              f"max={np.max(ee[ok]/(L[ok]-1)):.3f}  [theory: <= 1 always]")
        bad = ee[ok] > (L[ok] - 1) + 1e-9
        print(f"  violations of eps <= Lambda_max - 1: {int(bad.sum())} "
              "(must be 0 -- it is a theorem)")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    allrows = []
    if which in ("n16", "all"):
        allrows += sweep(16, (6, 8, 10), (2, 3), 1200, "n = 16, exhaustive")
    if which in ("n32", "all"):
        allrows += sweep(32, (6,), (2, 3), 1500, "n = 32, m = 6, exhaustive")
    if which in ("n64", "all"):
        allrows += sweep(64, (4,), (2,), 1300, "n = 64, m = 4, exhaustive")
    if allrows:
        summarise(allrows)
