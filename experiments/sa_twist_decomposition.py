#!/usr/bin/env python3
"""Exc IS the non-paired twist sum: the exact bridge between the (V) lane and Conj:SA.

ker(rho) = mu_s, so with s = n the twist decomposition of the domain indicator gives

    P(xi) := Sum_{x in mu_n} e_p(xi_1 x + xi_2 x^2)  =  (1/d) Sum_{j in Z/d} T_j(xi),
    d = (p-1)/n,   T_j(xi) = Sum_{a in F_p^x} rho^j(a) e_p(xi_1 a + xi_2 a^2).

Raising to the sixth power and averaging over xi, with F(J;K) as in the (V) runs,

    R_3  =  p^-2 Sum_xi |P|^6  =  d^-6 Sum_{J,K} m(J) m(K) F(J;K)                    (*)

(m(J) = #ordered triples with multiset J). Splitting (*) on J = K versus J != K is a
split of R_3 into a DIAGONAL and an OFF-DIAGONAL part. The claim this script tests is
that the split is exactly the one Conj:SA cares about:

    d^-6 Sum_{J = K}  m(J)^2   F(J;J)  =  D_3  =  6n^3 - 9n^2 + 4n      (the main term)
    d^-6 Sum_{J != K} m(J)m(K) F(J;K)  =  Exc                            (the excess)

If that holds, Conj:SA is a cancellation statement about the non-paired twist components
-- whose individual SIZE the k = 3..8 ladder has now measured (|F| ~ p^{k-1/2}) -- and the
whole conjecture becomes a question of how much those ~d^5 components cancel against each
other. Everything is computed here twice, from both sides, so the identity can fail.

Usage:
    python3 experiments/sa_twist_decomposition.py --n 8
"""

import argparse
import itertools
import math
import sys

import numpy as np


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def direct_R3(p, n, g):
    """R_3 = p^-2 Sum_xi |P|^6 straight from the domain mu_n."""
    h = pow(g, (p - 1) // n, p)
    mu = np.array([pow(h, t, p) for t in range(n)], dtype=np.int64)
    x = np.arange(p)
    E1 = np.exp(2j * np.pi * np.outer(mu, x) / p)
    E2 = np.exp(2j * np.pi * np.outer((mu * mu) % p, x) / p)
    P = E1.T @ E2                                    # P[xi1, xi2]
    a2 = np.abs(P) ** 2
    return float((a2 ** 3).sum() / p ** 2), P


def twist_gram(p, d, k, budget=192 << 20):
    """COMPLEX Gram {(J,K): F(J;K)} plus the multiplicities m(J)."""
    mss = list(itertools.combinations_with_replacement(range(d), k))
    M = len(mss)
    mult = np.array([math.factorial(k) //
                     math.prod(math.factorial(J.count(j)) for j in set(J))
                     for J in mss], dtype=float)
    rows = max(1, min(p, int(budget / (M * p * 16))))
    g = primitive_root(p)
    a = np.array([pow(g, t, p) for t in range(p - 1)], dtype=np.int64)
    t = np.arange(p - 1)
    wts = np.exp(2j * np.pi * np.outer(np.arange(d), t) / d)
    E2 = np.exp(2j * np.pi * np.outer((a * a) % p, np.arange(p)) / p)
    G = np.zeros((M, M), dtype=complex)
    for lo in range(0, p, rows):
        hi = min(p, lo + rows)
        E1b = np.exp(2j * np.pi * np.outer(a, np.arange(lo, hi)) / p)
        Tb = np.empty((d, hi - lo, p), dtype=complex)
        for j in range(d):
            Tb[j] = (wts[j][:, None] * E1b).T @ E2
        Pr = np.empty((M, (hi - lo) * p), dtype=complex)
        for i, J in enumerate(mss):
            acc = np.ones((hi - lo, p), dtype=complex)
            for j in J:
                acc = acc * Tb[j]
            Pr[i] = acc.ravel()
        G += Pr.conj() @ Pr.T                        # G[i,l] = Sum_xi conj(P_i) P_l
    return mss, np.conj(G) / p ** 2, mult            # conj -> F(J;K) = Sum P_J conj(P_K)


def run(n, pmax_mult=4.0, limit=None):
    lo, hi = n * n, int(pmax_mult * n * n)
    ps = [p for p in range(lo, hi + 1) if isprime(p) and (p - 1) % n == 0]
    if limit:
        ps = ps[:limit]
    print("=" * 104)
    print(f"n = {n}:  R_3 = d^-6 Sum_{{J,K}} m(J)m(K) F(J;K),  d = (p-1)/n,  "
          f"D_3 = {6*n**3 - 9*n**2 + 4*n}")
    print("=" * 104)
    print(f"{'p':>6} {'d':>5} {'#mset':>6} {'rel err':>8} {'Exc':>10} "
          f"{'delta=diag-D3':>14} {'/n^2':>7} {'/n^3':>7} {'offdiag':>12} {'/n^2':>8} "
          f"{'triv':>11} {'triv/|off|':>11}")
    D3 = 6 * n ** 3 - 9 * n ** 2 + 4 * n
    for p in ps:
        d = (p - 1) // n
        nms = math.comb(d + 2, 3)
        if nms > 900:
            print(f"{p:>6} {d:>5} {nms:>6}   (skipped: Gram too large)")
            continue
        g = primitive_root(p)
        R3d, _ = direct_R3(p, n, g)
        mss, G, mult = twist_gram(p, d, 3)
        W = np.outer(mult, mult)
        tot = float(np.real((W * G).sum())) / d ** 6
        diag = float(np.real((mult ** 2 * np.diag(G)).sum())) / d ** 6
        off = tot - diag
        triv = float((W * np.abs(G)).sum() - (mult ** 2 * np.abs(np.diag(G))).sum()) / d**6
        rel = abs(tot - R3d) / max(abs(R3d), 1)
        dl = diag - D3
        print(f"{p:>6} {d:>5} {nms:>6} {rel:>8.1e} {R3d - D3:>10.2f} "
              f"{dl:>14.3f} {dl/n**2:>7.3f} {dl/n**3:>7.3f} {off:>12.3f} "
              f"{off/n**2:>8.3f} {triv:>11.4g} {triv/max(abs(off),1e-9):>11.2f}")
        sys.stdout.flush()
    print()
    print("Column meanings.  'diag/d^6' is the paired twist mass; compare to D_3 above.")
    print("'offdiag/d^6' is the non-paired twist mass; compare to Exc = R_3 - D_3.")
    print("'|offdiag| triv' is the same sum with every term replaced by its modulus --")
    print("the triangle-inequality bound. The ratio triv/Exc is the CANCELLATION that")
    print("Conj:SA is really asking for.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=8)
    ap.add_argument("--limit", type=int, default=None)
    args = ap.parse_args()
    run(args.n, limit=args.limit)


if __name__ == "__main__":
    main()
