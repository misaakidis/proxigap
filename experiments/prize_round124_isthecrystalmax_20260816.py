#!/usr/bin/env python3
"""ROUND 124 -- is the crystal the MAXIMUM, or only the best structured word?

At the m=1 rung the C.5 word f = x^r - lambda_1 x^{r-1} has
|Lambda(f)| = #{S : |S| = r, e_1(S) = lambda_1} = N_r(lambda_1),
so  max over C.5 words  =  max_lambda N_r(lambda)  --  Open 111-A's own object.
The open question is whether a word OUTSIDE that family does better.

R122 found 38 against a crystal of 35 at p = 6529, where the background
C(n,r)/p = 1.75 -- so the excess was consistent with background.  Here p is taken
large enough that the background is negligible, and the search is upgraded from a
random-move hill climb to BEST IMPROVEMENT:

   for every position i and value v, the gain of setting w_i := v is
     #{S : agree_S = r-1, vals[S,i] = v, w_i != v}      (codewords that join)
   - #{S : agree_S >= r, vals[S,i] = w_i, v != w_i}     (codewords that leave)

which is computable for all (i,v) at once from the interpolant table.
"""
import sys
from math import comb
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import primitive_root, is_prime
from prize_round121_listsearch_20260816 import build, list_size


def maxclass_dp(dom, r, p):
    """max_lambda #{S : |S| = r, sum S = lambda}, exact."""
    dp = np.zeros((r + 1, p), dtype=np.int64)
    dp[0, 0] = 1
    for v in dom:
        for kk in range(min(r, len(dom)) - 1, -1, -1):
            if dp[kk].any():
                dp[kk + 1] += np.roll(dp[kk], int(v) % p)
    return int(dp[r].max())


def best_improvement(w, subs, L, p, r, n, steps):
    """best-improvement local search on w; returns the best list size reached."""
    best = list_size(w, subs, L, p, r)
    for _ in range(steps):
        vals = np.einsum('sjv,sj->sv', L, w[subs]) % p
        agree = (vals == w[None, :]).sum(axis=1)
        inlist = agree >= r
        near = agree == r - 1
        cur = len(np.unique(vals[inlist], axis=0)) if inlist.any() else 0
        bestgain, bi, bv = 0, None, None
        for i in range(n):
            if near.any():
                cand, cnts = np.unique(vals[near, i], return_counts=True)
            else:
                cand, cnts = np.array([], dtype=np.int64), np.array([], dtype=np.int64)
            loss = int((vals[inlist, i] == w[i]).sum()) if inlist.any() else 0
            for v, c in zip(cand, cnts):
                if int(v) == int(w[i]):
                    continue
                g = int(c) - loss
                if g > bestgain:
                    bestgain, bi, bv = g, i, int(v)
        if bi is None:
            break
        w[bi] = bv
        nv = list_size(w, subs, L, p, r)
        best = max(best, nv)
        if nv <= cur:
            break
    return best


def main():
    rng = np.random.default_rng(124)
    n, k, r = 16, 8, 9
    print("=" * 92)
    print(f"124. IS THE CRYSTAL THE MAX?   n={n} k={k} r={r} (delta={1-r/n:.4f}, in band)")
    print("=" * 92)
    print(f"{'p':>9} {'background':>11} {'max_l N_r(l)':>13} {'best C.5':>9}"
          f" {'best search':>12} {'verdict':>26}")
    for p in (6529, 65537, 786433):
        if (p - 1) % n or not is_prime(p):
            continue
        g = primitive_root(p)
        a = pow(g, (p - 1) // n, p)
        mu = [pow(a, i, p) for i in range(n)]
        subs, L = build(mu, k, p)
        D = np.array(mu, dtype=np.int64) % p
        mc = maxclass_dp(mu, r, p) if p <= 10 ** 6 else None
        bestc5, arg = 0, None
        cands = [int(x) for x in D] + [int(x) for x in rng.integers(0, p, size=60)]
        for lam1 in cands:
            w = np.array([(pow(int(v), r, p) - lam1 * pow(int(v), r - 1, p)) % p for v in D],
                         dtype=np.int64)
            v = list_size(w, subs, L, p, r)
            if v > bestc5:
                bestc5, arg = v, lam1
        best = bestc5
        # seed 1: the best C.5 word
        w0 = np.array([(pow(int(v), r, p) - arg * pow(int(v), r - 1, p)) % p for v in D],
                      dtype=np.int64)
        best = max(best, best_improvement(w0.copy(), subs, L, p, r, n, 40))
        # seeds 2: corrupted codewords
        Vk = np.array([[pow(int(v), j, p) for j in range(k)] for v in D], dtype=np.int64)
        for _ in range(6):
            f = Vk @ rng.integers(0, p, size=k) % p
            w = f.copy()
            for i in rng.choice(n, size=n - r, replace=False):
                w[i] = int(rng.integers(0, p))
            best = max(best, best_improvement(w, subs, L, p, r, n, 40))
        verdict = ("crystal IS the max found" if best <= bestc5
                   else f"beaten by {best - bestc5}")
        print(f"{p:9d} {comb(n,r)/p:11.4f} {str(mc):>13} {bestc5:9d}"
              f" {best:12d} {verdict:>26}")
    print()
    print("  max over C.5 words = max_lambda N_r(lambda) by construction, so the")
    print("  'best C.5' and 'max_l N_r(l)' columns must agree -- a check on both.")


if __name__ == "__main__":
    main()
