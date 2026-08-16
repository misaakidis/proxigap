#!/usr/bin/env python3
"""ROUND 122b/c -- the CORRECT attack word (LANDING C.5 at m=1, q=1), and whether
any word beats the crystal.

C.5's word is f(x) = sum_{i<=q} (-1)^i lambda_i x^{(r-i)m}, with the family being
the r-subsets whose first q elementary symmetric functions are pinned to COMMON
VALUES lambda_i -- not to zero.  At m=1, q=1 that is

    f = x^r - lambda_1 x^{r-1},   F = {S : |S| = r, e_1(S) = lambda_1},

and C.7 (antipodal pairs, s even, r odd) predicts |Lambda| >= C(s/2-1,(r-1)/2).
"""
import sys, itertools
import numpy as np
from math import comb
sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, primitive_root
from prize_round121_listsearch_20260816 import build, list_size, best_over_words

def main():
    n, k, r = 16, 8, 9
    print("=" * 96)
    print(f"122b. LANDING C.5 word f = x^{r} - lambda_1 x^{r-1};  C.7 predicts"
          f" |Lambda| >= C(7,4) = {comb(7,4)}")
    print("=" * 96)
    print(f"{'p':>6} {'domain':>10} {'bkgd C(n,r)/p':>14} {'best |F|':>9}"
          f" {'|Lambda(f)|':>12} {'C.7':>6}")
    rng = np.random.default_rng(7)
    for p in (257, 1153, 2593, 6529):
        if (p - 1) % n:
            continue
        g = primitive_root(p); a = pow(g, (p - 1) // n, p)
        mu = [pow(a, i, p) for i in range(n)]
        doms = [("mu_16", mu)] + [
            (f"random {t}", [int(x) for x in rng.choice(np.arange(1, p), size=n, replace=False)])
            for t in range(2)]
        for nm, dom in doms:
            subs, L = build(dom, k, p)
            D = np.array(dom, dtype=np.int64) % p
            cnt = {}
            for S in itertools.combinations(range(n), r):
                e1 = int(sum(int(D[i]) for i in S) % p)
                cnt[e1] = cnt.get(e1, 0) + 1
            lam1, best = max(cnt.items(), key=lambda kv: kv[1])
            w = np.array([(pow(int(v), r, p) - lam1 * pow(int(v), r - 1, p)) % p for v in D],
                         dtype=np.int64)
            print(f"{p:6d} {nm:>10} {comb(n,r)/p:14.2f} {best:9d}"
                  f" {list_size(w, subs, L, p, r):12d}"
                  f" {comb(7,4) if nm.startswith('mu') else 0:6d}")
        print()

    p = 6529
    g = primitive_root(p); a = pow(g, (p - 1) // n, p)
    mu = [pow(a, i, p) for i in range(n)]
    subs, L = build(mu, k, p); D = np.array(mu, dtype=np.int64) % p
    print("=" * 96)
    print(f"122c. CAN ANY WORD BEAT THE CRYSTAL?  p={p}, crystal={comb(7,4)},"
          f" background={comb(n,r)/p:.2f}")
    print("=" * 96)
    best_c5, arg = 0, None
    for lam1 in list(D) + [int(x) for x in np.random.default_rng(3).integers(0, p, size=40)]:
        w = np.array([(pow(int(v), r, p) - int(lam1) * pow(int(v), r - 1, p)) % p for v in D],
                     dtype=np.int64)
        v = list_size(w, subs, L, p, r)
        if v > best_c5:
            best_c5, arg = v, int(lam1)
    print(f"  best C.5 word over lambda_1                     : {best_c5}")
    rng = np.random.default_rng(122)
    print(f"  best hill climb from corrupted codewords        : "
          f"{best_over_words(mu, k, p, r, subs, L, rng, restarts=8, steps=200)}")
    w0 = np.array([(pow(int(v), r, p) - arg * pow(int(v), r - 1, p)) % p for v in D],
                  dtype=np.int64)
    cur = list_size(w0, subs, L, p, r); w = w0.copy()
    for _ in range(600):
        i = int(rng.integers(0, n)); old = w[i]; w[i] = int(rng.integers(0, p))
        nv = list_size(w, subs, L, p, r)
        if nv >= cur:
            cur = nv
        else:
            w[i] = old
    print(f"  hill climb SEEDED FROM the C.5 word             : {cur}")
    print(f"  crystal + background = {comb(7,4) + comb(n,r)/p:.2f}")

if __name__ == "__main__":
    main()
