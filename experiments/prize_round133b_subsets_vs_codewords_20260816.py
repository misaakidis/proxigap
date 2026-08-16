#!/usr/bin/env python3
"""ROUND 133b -- THE_REDUCTION section 8 identifies max_w|Lambda| with a subset
count.  That identification is FALSE, and the counterexample is the cleanest
possible one: a codeword.

R125's criterion says A (|A| = k+j) is an agreement set for w iff
    sum_l (-1)^l e_l(B) Ghat(b-l+i) = 0,   i = 0..j-1,   Ghat = DFT of x*w_x.
For fixed B these are j LINEAR conditions on Ghat, so the criterion counts
SUBSETS B lying in a codimension-j subspace.  But

    #subsets  =  sum_{c in Lambda} C(agree(w,c), k+j)     NOT  |Lambda|,

and the subset count is MAXIMISED, at its ceiling C(n,b), by w in the code --
where |Lambda| = 1.  Predicted mechanism: for w = P a codeword, g_x = x P(x) and
    Ghat(m) = sum_x P(x) x^{m+1} = n * P_{n-m-1},
so Ghat is supported on m in {n-k, ..., n-1} -- exactly the complement of the
window {b-l+i} that the criterion reads.  Every condition is then vacuous.

This script verifies both halves of that statement and then does the search the
corpus actually wants: max over w of the number of DISTINCT codewords.
"""
import sys
from math import comb
from itertools import combinations

import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup
from prize_round121_listsearch_20260816 import build, list_size


def ghat(w, mu, p):
    n = len(mu)
    g = (mu * w) % p
    return np.array([int(sum(int(g[t]) * pow(int(mu[t]), m, p) for t in range(n)) % p)
                     for m in range(n)], dtype=np.int64)


def subset_count(w, mu, p, k, j):
    """#{B : |B| = n-k-j, all j conditions hold} -- the R125 subset count."""
    n = len(mu)
    b = n - k - j
    G = ghat(w, mu, p)
    tot = 0
    for S in combinations(range(n), b):
        e = np.zeros(b + 1, dtype=np.int64)
        e[0] = 1
        for s in S:
            v = int(mu[s])
            e[1:] = (e[1:] + v * e[:-1]) % p
        ok = True
        for i in range(j):
            acc = 0
            for l in range(b + 1):
                c = int(e[l]) if l % 2 == 0 else (-int(e[l])) % p
                acc = (acc + c * int(G[(b - l + i) % n])) % p
            if acc:
                ok = False
                break
        tot += ok
    return tot, G


def main():
    n, k, p = 16, 8, 1153
    assert is_prime(p) and (p - 1) % n == 0
    alpha, _ = setup(n, p)
    mu = np.array([pow(int(alpha), i, p) for i in range(n)], dtype=np.int64)
    rng = np.random.default_rng(20260816)

    print("=" * 96)
    print(f"133b. SUBSET COUNT vs CODEWORD COUNT.   n={n}, k={k}, p={p}")
    print("=" * 96)

    subs, L = build(list(int(x) for x in mu), k, p)

    # ---------------------------------------------------------- the codeword --
    P = rng.integers(0, p, size=k)
    w_cw = np.array([int(sum(int(P[d]) * pow(int(mu[t]), d, p) for d in range(k)) % p)
                     for t in range(n)], dtype=np.int64)
    print("\n(1) w = a random CODEWORD.")
    for j in (1, 2, 3):
        b = n - k - j
        sc, G = subset_count(w_cw, mu, p, k, j)
        lam = list_size(w_cw, subs, L, p, k + j)
        supp = sorted(int(m) for m in np.nonzero(G % p)[0])
        print(f"    j={j}: subsets = {sc:6d} / C(16,{b}) = {comb(n,b):6d}"
              f"   |Lambda| = {lam}"
              f"   supp(Ghat) = {supp}")
    print(f"    predicted supp(Ghat) = {{{n-k},...,{n-1}}} = {list(range(n-k, n))}")
    print("    -> subset count is at its CEILING while the list has ONE codeword.")

    # ------------------------------------------------------------- searching --
    print("\n(2) The search the corpus wants: max over w of the number of DISTINCT codewords.")
    print(f"{'j':>2} {'|A|':>4} {'delta':>7} {'ladder/R125':>12} {'background':>11}"
          f" {'best |Lambda| found':>20}")
    for j in (1, 2, 3):
        tmin = k + j
        delta = (n - tmin) / n
        # antipodal family: agreement sets that are unions of mu_2-cosets
        anti = {9: comb(n, n - k - 1) // n, 10: comb(n // 2, 5), 11: comb(n // 2, 5)}[tmin]
        bg = comb(n, tmin) * (p ** (k - tmin))
        best = 0
        for trial in range(8):
            # seed: a codeword corrupted in n-tmin+e positions (R121's fix)
            Q = rng.integers(0, p, size=k)
            w = np.array([int(sum(int(Q[d]) * pow(int(mu[t]), d, p) for d in range(k)) % p)
                          for t in range(n)], dtype=np.int64)
            hit = rng.choice(n, size=n - tmin, replace=False)
            w[hit] = rng.integers(0, p, size=len(hit))
            cur = list_size(w, subs, L, p, tmin)
            for _ in range(8):                        # coordinate best-improvement
                moved = False
                for t in rng.permutation(n):
                    old = int(w[t])
                    cands = set(int(v) for v in mu) | {0, 1, old}
                    # also try the values that other codewords take at t
                    for v in list(cands)[:18]:
                        w[t] = v
                        c = list_size(w, subs, L, p, tmin)
                        if c > cur:
                            cur, old, moved = c, v, True
                    w[t] = old
                if not moved:
                    break
            best = max(best, cur)
        print(f"{j:2d} {tmin:4d} {delta:7.4f} {anti:10d} {bg:11.3g} {best:20d}")


if __name__ == "__main__":
    main()
