#!/usr/bin/env python3
"""ROUND 133 -- the safety half: does a DENSE spectrum beat a sparse one?

THE_REDUCTION section 10, open problem 4: "Identify the j >= 2 optimum in R125's
framework.  Sparse Ghat supports give 7 at n=16; a dense Ghat is unexplored."

R125's criterion, re-derived from scratch here.  For |A| = k+j, B = mu_n \\ A,
b = |B| = n-k-j, the word w is interpolable on A by deg < k iff

    sum_{x in mu_n} g_x x^i pi_B(x) = 0,    i = 0..j-1,     g_x = x*w_x

(the sum extends from A to all of mu_n because pi_B kills B), i.e.

    sum_{l=0}^{b} (-1)^l e_l(B) * Ghat(b-l+i) = 0,   Ghat(m) = sum_x g_x x^m.

KEY STRUCTURAL POINT: for FIXED B this is j linear conditions ON Ghat.  So

    max_w #{agreement sets of size k+j}  =  max_{Ghat != 0} #{B : R(B) Ghat = 0}

with R(B)[i, (b-l+i) mod n] = (-1)^l e_l(B).  Each B is a codimension-<=j
subspace of F_p^n and we want the point lying in the most of them.

The move set below is an EXACT best-improvement step: changing one coordinate
Ghat(m), each B either becomes satisfiable at a unique required value of
Ghat(m) or not at all, so the best new value is the mode of the vote histogram.
"""
import sys
from math import comb
from itertools import combinations

import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup


def build_R(n, k, j, p, alpha):
    """R[B, i, m] for every b-subset B of mu_n."""
    b = n - k - j
    mu = np.array([pow(int(alpha), i, p) for i in range(n)], dtype=np.int64)
    subs = list(combinations(range(n), b))
    R = np.zeros((len(subs), j, n), dtype=np.int64)
    for t, S in enumerate(subs):
        # elementary symmetric functions of {mu[s] : s in S}
        e = np.zeros(b + 1, dtype=np.int64)
        e[0] = 1
        for s in S:
            v = int(mu[s])
            e[1:] = (e[1:] + v * e[:-1]) % p
        for i in range(j):
            for l in range(b + 1):
                R[t, i, (b - l + i) % n] = (e[l] if l % 2 == 0 else -e[l]) % p
    return R, subs, b


def count(R, G, p):
    return int((((R @ G) % p) == 0).all(axis=1).sum())


def best_improve(R, G, p, rng, rounds=60):
    """Exact coordinate-wise best improvement, with the vote-histogram move."""
    n = R.shape[2]
    G = G.copy() % p
    cur = count(R, G, p)
    inv = np.zeros(p, dtype=np.int64)
    for a in range(1, p):
        inv[a] = pow(a, p - 2, p)
    for _ in range(rounds):
        improved = False
        for m in rng.permutation(n):
            S = (R @ G) % p                              # (numB, j) current sums
            Rm = R[:, :, m] % p                          # (numB, j) coefficients
            # delta required by condition i (where Rm != 0);  where Rm == 0 need S == 0
            zero_ok = ((Rm != 0) | (S == 0)).all(axis=1)
            need = np.where(Rm != 0, (-S) % p * inv[Rm] % p, -1)
            first = np.full(len(need), -1, dtype=np.int64)
            consistent = np.ones(len(need), dtype=bool)
            for i in range(R.shape[1]):
                col = need[:, i]
                use = col >= 0
                consistent &= ~(use & (first >= 0) & (col != first))
                first = np.where(use & (first < 0), col, first)
            ok = zero_ok & consistent
            cand = np.where(first >= 0, first, 0)        # all-zero row: any delta works
            free = ok & (first < 0)
            votes = np.bincount(cand[ok & (first >= 0)], minlength=p)
            votes = votes + int(free.sum())              # these B's satisfied for every delta
            d = int(np.argmax(votes))
            if int(votes[d]) > cur:
                G[m] = (G[m] + d) % p
                cur = int(votes[d])
                improved = True
        if not improved:
            break
    return cur, G


def main():
    print("=" * 100)
    print("133. THE SAFETY HALF -- max over Ghat of #{B : R(B) Ghat = 0}.  Dense vs sparse.")
    print("=" * 100)
    n, k = 16, 8
    for p in (97, 1153):
        if not (is_prime(p) and (p - 1) % n == 0):
            continue
        alpha, _ = setup(n, p)
        print(f"\n### n={n}, k={k}, p={p},  rho=1/2,  capacity 1-rho = 0.5")
        print(f"{'j':>2} {'|A|':>4} {'b':>3} {'delta':>8} {'#B':>7} "
              f"{'sparse best':>12} {'DENSE best':>11} {'ladder':>8}")
        for j in (1, 2, 3):
            b = n - k - j
            R, subs, _ = build_R(n, k, j, p, alpha)
            rng = np.random.default_rng(20260816 + j)
            delta = (n - (k + j)) / n

            # --- sparse seeds: Ghat supported on <= 2 frequencies
            sparse = 0
            for m1 in range(n):
                for v1 in range(1, min(p, 40)):
                    G = np.zeros(n, dtype=np.int64)
                    G[m1] = v1
                    sparse = max(sparse, count(R, G, p))
            for m1 in range(n):
                for m2 in range(m1 + 1, n):
                    for v2 in range(1, min(p, 12)):
                        G = np.zeros(n, dtype=np.int64)
                        G[m1] = 1
                        G[m2] = v2
                        sparse = max(sparse, count(R, G, p))

            # --- dense: exact best-improvement from many seeds
            dense = sparse
            best_G = None
            for trial in range(24):
                G0 = rng.integers(0, p, size=n) if trial else np.ones(n, dtype=np.int64)
                c, G = best_improve(R, G0, p, rng)
                if c > dense:
                    dense, best_G = c, G
            # ladder prediction: the d | n rung that lands on this j  (t = j+1 -> d = j)
            lad = comb(n // j, (k + j) // j) if (n % j == 0 and (k + j) % j == 0) else None
            print(f"{j:2d} {k+j:4d} {b:3d} {delta:8.4f} {len(subs):7d} "
                  f"{sparse:12d} {dense:11d} {str(lad):>8}")
            if best_G is not None:
                nz = int((best_G % p != 0).sum())
                print(f"     best dense Ghat has {nz}/{n} nonzero coordinates"
                      f"   ({'DENSE' if nz > 3 else 'sparse'})")
                if dense > sparse:
                    print(f"     *** DENSE BEATS SPARSE: {dense} > {sparse} ***")


if __name__ == "__main__":
    main()
