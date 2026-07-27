#!/usr/bin/env python3
"""The twist-spectrum entry IS a character sum over the matching variety — verified.

Fourier inversion in xi turns the definition inside out. With
T_j(xi) = Sum_{a in F_p^x} rho^j(a) e_p(xi_1 a + xi_2 a^2),

    F(J;K) = p^-2 Sum_{xi in F_p^2} Prod_{j in J} T_j(xi) * conj( Prod_{j in K} T_j(xi) )
           = Sum_{(a,b) in V}  rho( Prod_i a_i^{J_i} / Prod_i b_i^{K_i} )                (*)

    V = { (a,b) in (F_p^x)^{2k} :  Sum a_i = Sum b_i ,  Sum a_i^2 = Sum b_i^2 }

because summing e_p(xi_1 (Sum a - Sum b) + xi_2 (Sum a^2 - Sum b^2)) over xi gives exactly
p^2 * [the two matching conditions]. So dim V = 2k-2 and |V| ~ p^{2k-2}, and the whole
(V) checkpoint is the question of how much cancellation the multiplicative character
chi_{J,K} = rho(Prod a^J / Prod b^K) produces on V.

WHY THIS MATTERS. Square-root cancellation on V is p^{(2k-2)/2} = p^{k-1}. The k = 3..8
ladder measures p^{k-1+1/2} instead — square-root cancellation on a variety of dimension
2k-1, one MORE than V has. Stating the object as (*) is what makes that a question one
can attack (which stratum of V carries the extra half-power?) rather than a number.

This script verifies (*) exactly, both sides computed independently, so the reading above
rests on an identity and not on a picture.

Usage:
    python3 experiments/v_matching_variety_identity.py --p 31 43 --d 3 --k 2 3
"""

import argparse
import itertools
import sys
from collections import defaultdict

import numpy as np


def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def spectral_side(p, d, k, mss):
    """F(J;K) from the definition: products of twist tables summed over xi."""
    g = primitive_root(p)
    a = np.array([pow(g, t, p) for t in range(p - 1)], dtype=np.int64)
    t = np.arange(p - 1)
    E1 = np.exp(2j * np.pi * np.outer(a, np.arange(p)) / p)
    E2 = np.exp(2j * np.pi * np.outer((a * a) % p, np.arange(p)) / p)
    T = [((np.exp(2j * np.pi * j * t / d)[:, None] * E1).T @ E2).ravel() for j in range(d)]
    P = {}
    for J in mss:
        acc = np.ones(p * p, dtype=complex)
        for j in J:
            acc = acc * T[j]
        P[J] = acc
    return {(J, K): np.vdot(P[K], P[J]) / p ** 2 for J in mss for K in mss}


def variety_side(p, d, k, mss):
    """F(J;K) from (*): a character sum over the matching variety, built by a hash join."""
    g = primitive_root(p)
    dlog = [0] * p
    x = 1
    for e in range(p - 1):
        dlog[x] = e
        x = x * g % p
    # For each multiset J, bucket k-tuples by (Sum a, Sum a^2) carrying chi_J(a).
    tup = list(itertools.product(range(1, p), repeat=k))
    sums = np.array([(sum(v) % p, sum(y * y for y in v) % p) for v in tup])
    key = sums[:, 0] * p + sums[:, 1]
    logs = np.array([[dlog[y] for y in v] for v in tup])          # (N, k)
    out = {}
    charv = {}
    for J in mss:
        e = (logs @ np.array(J)) % d                              # exponent of rho on each tuple
        charv[J] = np.exp(2j * np.pi * e / d)
    order = np.argsort(key, kind="stable")
    key_s = key[order]
    bounds = np.searchsorted(key_s, np.unique(key_s), side="left")
    bounds = np.append(bounds, len(key_s))
    uniq = np.unique(key_s)
    for J in mss:
        cJ = charv[J][order]
        for K in mss:
            cK = charv[K][order].conj()
            tot = 0j
            for i in range(len(uniq)):
                lo, hi = bounds[i], bounds[i + 1]
                tot += cJ[lo:hi].sum() * cK[lo:hi].sum()
            out[(J, K)] = tot
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--p", type=int, nargs="+", default=[31, 43])
    ap.add_argument("--d", type=int, default=3)
    ap.add_argument("--k", type=int, nargs="+", default=[2, 3])
    args = ap.parse_args()
    print("=" * 88)
    print("Verifying   F(J;K)  =  Sum_{(a,b) in V} rho(Prod a^J / Prod b^K)")
    print("            V = {Sum a = Sum b, Sum a^2 = Sum b^2} in (F_p^x)^{2k},  dim 2k-2")
    print("=" * 88)
    for k in args.k:
        for p in args.p:
            for d in [args.d]:
                mss = list(itertools.combinations_with_replacement(range(d), k))
                A = spectral_side(p, d, k, mss)
                B = variety_side(p, d, k, mss)
                err = max(abs(A[key] - B[key]) for key in A)
                scale = max(abs(v) for v in A.values())
                print(f"  p = {p:>4}  d = {d}  k = {k}  "
                      f"{len(mss)**2:>5} entries   max |spectral - variety| = {err:.3e}   "
                      f"(scale {scale:.4g},  relative {err/scale:.2e})   "
                      f"{'OK' if err < 1e-6 * max(scale, 1) else '*** MISMATCH ***'}")
                sys.stdout.flush()
    print("\nSo the (V) checkpoint is: how much does the multiplicative character")
    print("chi_{J,K} cancel on the matching variety V?  sqrt cancellation on V is p^{k-1};")
    print("the measured law p^{k-1+1/2} is sqrt cancellation on dim 2k-1, one above dim V.")


if __name__ == "__main__":
    main()
