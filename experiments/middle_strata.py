#!/usr/bin/env python3
"""THE MIDDLE STRATA: is Lambda_max carried by symmetric cosets?

REFORMULATION (elementary). For a center w, Lambda(w, delta) is in bijection
with the weight-<= t vectors of the coset w + C (t = delta n): if c is in the
list then e = w - c has wt(e) <= t, and e - e' = c' - c lies in C. So

    Lambda_max = max over cosets of #{e in coset : wt(e) <= t},
    annealed   = average over cosets = Vol_q(t,n) / q^{n-k}.

WHY COMBINATORICS STOPS AT JOHNSON. Distinct e, e' in a coset have
wt(e-e') >= n-k+1, so |supp(e) ^ supp(e')| <= 2t - (n-k+1). Double counting
with convexity (Sum_i C(d_i,2) >= n C(Lt/n,2)) yields 1-rho <= delta(2-delta),
i.e. delta >= 1 - sqrt(rho): JOHNSON. Triple intersections add nothing (any
three distinct codewords agreeing pairwise still only give |^| <= k-1).
So the improvement must be ALGEBRAIC.

THE ALGEBRA. For a smooth domain L = mu_n, RS[F,mu_n,k] is CYCLIC: with
ehat_j = sum_i e_i x_i^{-j}, one has c in C iff chat_j = 0 for j = k..n-1, so
the syndrome is s = (chat_k, ..., chat_{n-1}). The cyclic shift i -> i+1 sends
s_j -> g^{-j} s_j, hence PERMUTES COSETS. Stratify cosets by the order of
their stabilizer under this action:
    stabilizer trivial  = "generic" center,
    stabilizer large    = comb-like ("crystalline") center.

THE PREDICTION UNDER TEST (crystal picture): the maximal lists sit at cosets
with NONTRIVIAL stabilizer -- i.e. Lambda_max is a symmetry phenomenon, and
the generic stratum is annealed-controlled.

Exhaustive over ALL q^{n-k} cosets. n = 8, k = 4 (rho = 1/2), q = 17.
Johnson radius is 1 - sqrt(1/2) = 0.293, i.e. t = 2; capacity is t = 4. So
t = 3, 4 are BEYOND Johnson, which is exactly the open regime.
"""
import numpy as np
from itertools import combinations
from math import comb


def build(q, n, k, g):
    xs = np.array([pow(g, i, q) for i in range(n)], dtype=np.int64)
    # syndrome exponents j = k..n-1 ; ehat_j = sum_i e_i x_i^{-j}
    js = np.arange(k, n, dtype=np.int64)
    xinv = np.array([pow(int(x), q - 2, q) for x in xs], dtype=np.int64)
    # W[i, jj] = x_i^{-j}
    W = np.ones((n, len(js)), dtype=np.int64)
    for a, j in enumerate(js):
        W[:, a] = [pow(int(xi), int(j), q) for xi in xinv]
    return xs, js, W


def coset_counts(q, n, k, W, t):
    """histogram of #{e : wt(e) <= t} over all q^{n-k} syndromes."""
    r = n - k
    base = q ** np.arange(r, dtype=np.int64)
    hist = np.zeros(q ** r, dtype=np.int64)
    hist[0] += 1                                     # e = 0
    for wt in range(1, t + 1):
        for supp in combinations(range(n), wt):
            # all nonzero value assignments on supp
            grids = np.meshgrid(*[np.arange(1, q)] * wt, indexing="ij")
            vals = np.stack([g.ravel() for g in grids], axis=1)   # M x wt
            syn = np.zeros((vals.shape[0], r), dtype=np.int64)
            for a, i in enumerate(supp):
                syn = (syn + vals[:, a:a + 1] * W[i][None, :]) % q
            idx = (syn * base[None, :]).sum(axis=1)
            np.add.at(hist, idx, 1)
    return hist


def stabilizer_orders(q, n, k, g):
    """order of the stabilizer of each syndrome under the cyclic shift."""
    r = n - k
    base = q ** np.arange(r, dtype=np.int64)
    js = np.arange(k, n, dtype=np.int64)
    idx = np.arange(q ** r, dtype=np.int64)
    digits = (idx[:, None] // base[None, :]) % q          # N x r
    stab = np.ones(q ** r, dtype=np.int64)
    for a in range(1, n):
        # shift^a : s_j -> g^{-j a} s_j
        mult = np.array([pow(pow(g, int(j) * a, q), q - 2, q) for j in js],
                        dtype=np.int64)
        fixed = ((digits * mult[None, :]) % q == digits).all(axis=1)
        stab += fixed.astype(np.int64)
    return stab


def main():
    q, n, k, g = 17, 8, 4, 9          # g has order 8 in F_17
    assert pow(g, n, q) == 1 and pow(g, n // 2, q) != 1
    rho = k / n
    xs, js, W = build(q, n, k, g)
    stab = stabilizer_orders(q, n, k, g)
    print(f"RS[F_{q}, mu_{n}, {k}]  rho = {rho}  "
          f"Johnson t = {int(n*(1-(rho)**0.5))}  capacity t = {n-k}")
    print(f"cosets = {q**(n-k)};  stabilizer-order histogram: "
          f"{dict(zip(*np.unique(stab, return_counts=True)))}\n")

    print(f"{'t':>3} {'delta':>6} {'annealed':>10} {'Lambda_max':>11} "
          f"{'max/mean':>9} {'stab at argmax':>15} {'max on stab=1':>14}")
    for t in range(1, n - k + 1):
        hist = coset_counts(q, n, k, W, t)
        vol = sum(comb(n, i) * (q - 1) ** i for i in range(t + 1))
        assert hist.sum() == vol, (hist.sum(), vol)
        mean = vol / q ** (n - k)
        mx = hist.max()
        arg = np.flatnonzero(hist == mx)
        stabs = sorted(set(stab[arg].tolist()))
        gen = hist[stab == 1]
        print(f"{t:>3} {t/n:>6.3f} {mean:>10.3f} {mx:>11d} {mx/mean:>9.3f} "
              f"{str(stabs):>15} {gen.max() if gen.size else 0:>14d}")

    print("\nPER-STRATUM MAXIMA (t = capacity)")
    hist = coset_counts(q, n, k, W, n - k)
    for s in sorted(set(stab.tolist())):
        sel = hist[stab == s]
        print(f"  stabilizer order {s:>2}: {sel.size:>7} cosets, "
              f"mean {sel.mean():>8.3f}, max {sel.max():>6}")
    print("\n  -> if Lambda_max sits at stabilizer > 1, the crystal picture is")
    print("     confirmed and the middle strata are the real object.")
    print("     if it sits at stabilizer = 1, symmetry is NOT the mechanism.")


if __name__ == "__main__":
    main()
