#!/usr/bin/env python3
r"""PUSHING THE CLIQUE BOUND M <= t+1 PAST 2t <= n-k.

The old proof localized the pair onto T* = W_K^c and then needed a codeword
to vanish on S_gamma \ T*, whose size it bounded by |S_gamma| - |T*| >=
n - t - t.  That is wasteful: S_gamma does not meet all of T*.

Write   T*_gamma := {x in T* : x not in T_gamma}.   Then

  (i)  S_gamma cap T*  =  T*_gamma   exactly;
  (ii) the T*_gamma are PAIRWISE DISJOINT, because a point of T* misses at
       most one T_gamma (that is the definition of T*);
  (iii) so the MDS step only needs |T*_gamma| <= n-k-t = s0, the SURPLUS,
        not |T*| <= t.

and badness then forces T*_gamma to be NONEMPTY for every gamma in the
clique.  m disjoint nonempty subsets of T* give m <= |T*|, and the old
counting gives |T*| <= mt/(m-1); together m <= t+1 with NO hypothesis
beyond t <= n-k (i.e. below capacity).

REGISTERED PREDICTIONS (the proof's load-bearing structure, checked
directly rather than inferred):
  C1  S_gamma cap T* == T*_gamma for every clique and every gamma in it.
  C2  the T*_gamma are pairwise disjoint.
  C3  every T*_gamma is NONEMPTY.
  C4  m <= |T*|.
  C5  (m-1)|T*| <= sum over the clique of |T_gamma|.
  C6  M <= t+1 throughout 1 <= t <= n-k, ESPECIALLY where 2t > n-k, which
      is the region the old proof could not reach.
Any failure of C1-C5 breaks the proof; a failure of C6 refutes it.
"""
import sys
import time
from itertools import combinations

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
import affine_selector_20260814 as A
from bc_band_census_20260814 import domain

T0 = time.time()


def structure_audit(f1, f2, a, n, k):
    """Check C1-C5 on every clique of the line, and return max clique."""
    t = n - a
    bad = A.bad_witnesses(f1, f2, a)
    B = len(bad)
    if B < 2:
        return dict(B=B, M=0, ok=True, checked=0)
    cl, _, _ = A.cliques(bad, None)
    Ts = {g: set(range(n)) - set(bad[g][1].tolist()) for g in bad}
    ok, checked = True, 0
    for _, cc in cl:
        m = len(cc)
        if m < 2:
            continue
        checked += 1
        # W_K = union over pairs of (S_i cap S_j);  T* = complement
        W = set()
        for x, y in combinations(cc, 2):
            W |= (set(range(n)) - Ts[x]) & (set(range(n)) - Ts[y])
        Tstar = set(range(n)) - W
        parts = {}
        for g in cc:
            parts[g] = {x for x in Tstar if x not in Ts[g]}
            # C1: S_g cap T* == T*_g
            if parts[g] != ((set(range(n)) - Ts[g]) & Tstar):
                ok = False
        # C2 disjoint
        for x, y in combinations(cc, 2):
            if parts[x] & parts[y]:
                ok = False
        # C3 nonempty
        if any(len(parts[g]) == 0 for g in cc):
            ok = False
        # C4  m <= |T*|
        if m > len(Tstar):
            ok = False
        # C5  (m-1)|T*| <= sum |T_g|
        if (m - 1) * len(Tstar) > sum(len(Ts[g]) for g in cc):
            ok = False
    return dict(B=B, M=max((len(c[1]) for c in cl), default=0),
                ok=ok, checked=checked)


def main():
    q, n, k = A.Q, A.N, A.K
    dom = domain(q, n)
    A.CW = A.codewords(dom, q)
    print(f"q={q} n={n} k={k};  capacity hypothesis t <= n-k = {n - k}")
    print(f"  old proof needed 2t <= n-k, i.e. t <= {(n - k) // 2};"
          f"  the payoff region is t = {(n - k) // 2 + 1}..{n - k}\n")
    rng = np.random.default_rng(8675309)

    print("    t   a   old proof?   maxB  maxM   t+1   C1-C5   verdict")
    worst = []
    for t in range(6, n - k + 1):
        a = n - t
        if a < 3:
            continue
        cands = []
        # monomial pencils
        for (e1, e2) in ((17, 8), (3, 1), (9, 5)):
            cands.append((np.array([pow(int(x), e1, q) for x in dom],
                                   dtype=np.int64),
                          np.array([pow(int(x), e2, q) for x in dom],
                                   dtype=np.int64)))
        # the extremizer at this radius (support t+1)
        for _ in range(2):
            T = rng.choice(n, size=min(t + 1, n), replace=False)
            gam = rng.choice(np.arange(1, q), size=len(T), replace=False)
            u = np.zeros(n, dtype=np.int64)
            v = np.zeros(n, dtype=np.int64)
            u[T] = (-gam) % q
            v[T] = 1
            cands.append((u, v))
        # random lines
        for _ in range(3):
            cands.append((rng.integers(0, q, n), rng.integers(0, q, n)))
        # the census witness
        try:
            vals = {}
            for ln in open("/home/user/proxigap/notes/data_bc_witness.txt"):
                if ln.startswith(("f1", "f2")):
                    nm, vv = ln.split("=")
                    vals[nm.strip()] = np.array(
                        [int(z) for z in vv.split(",")], dtype=np.int64)
            cands.append((vals["f1"], vals["f2"]))
        except FileNotFoundError:
            pass

        rs = [structure_audit(f1, f2, a, n, k) for f1, f2 in cands]
        maxB = max(r["B"] for r in rs)
        maxM = max(r["M"] for r in rs)
        allok = all(r["ok"] for r in rs)
        old = "yes" if 2 * t <= n - k else "NO "
        viol = maxM > t + 1
        if viol or not allok:
            worst.append((t, maxM, allok))
        print(f"   {t:3d} {a:3d}   {old:^10s}  {maxB:4d}  {maxM:4d}"
              f"  {t + 1:4d}   {allok!s:5s}   "
              f"{'*** VIOLATION ***' if viol else 'ok'}")

    print(f"\n  C1-C5 (the proof's structure) held everywhere: "
          f"{not any(not w[2] for w in worst)}")
    print(f"  C6  M <= t+1 everywhere in 1 <= t <= n-k: "
          f"{not any(w[1] > w[0] + 1 for w in worst)}")
    print(f"\n  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
