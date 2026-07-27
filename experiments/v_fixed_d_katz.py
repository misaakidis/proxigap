#!/usr/bin/env python3
"""(V) at FIXED d, p -> infinity: the case where Katz/Deligne should actually close it.

THE DERIVATION.  With mu_n the subgroup of index d (so n = (p-1)/d) and 1_{mu_n} = (1/d) Sum_j
rho^j, the 2k-th moment is a point count on the matching variety pushed onto a subgroup:

    R_k  =  #{ (a,b) in mu_n^{2k} : Sum a = Sum b, Sum a^2 = Sum b^2 }
         =  d^{-2k} Sum_{J,K in (Z/d)^k}  F(J;K) ,      F(J;K) = Sum_{(a,b) in V} chi_{J,K}(a,b)

with V = {Sum a = Sum b, Sum a^2 = Sum b^2} in (F_p^x)^{2k}, dim V = 2k-2.  Split the sum:

    (J,K) = (0,0)      ->  F = |V| ~ p^{2k-2} ,      contributing  |V|/d^{2k}  =  N_k ,
    (J,K) != (0,0)     ->  chi_{J,K} is a NON-TRIVIAL multiplicative character on V, and
                           Deligne gives the generic saving  |F| = O_k( p^{2k-2-1/2} ) .

There are d^{2k} terms, so

    R_k  =  N_k  +  O_k( d^{2k} p^{2k-5/2} ) / d^{2k}  =  N_k + O_k( p^{2k-5/2} ) ,
    error / N_k  =  d^{2k} * p^{-1/2}   ->  0     for FIXED d, every k >= 2.

>>> So at fixed d the ONE square-root saving Deligne gives for free is already enough. No large
>>> monodromy, no joint independence, no equidistribution over a thin family is needed.  The
>>> difficulty at n ~ sqrt p is entirely that d ~ sqrt p there, and d^{2k} p^{-1/2} blows up.

Add the diagonal, which the annealed term does not see: b a rearrangement of a contributes
D_k = Sum_{a} (#orderings of its multiset), e.g. D_2 = 2n^2-n, D_3 = 6n^3-9n^2+4n.  (At k=2 the
matching variety IS the permutation locus, so R_2 = D_2 exactly and N_2 never appears.)

    PREDICTION TESTED HERE:   R_k  =  D_k + n^{2k}/p^2 + E ,     E = O(p^{2k-5/2}) ,
    i.e.  E / N_k  ->  0  like  p^{-1/2}  at fixed d.

Usage:
    python3 experiments/v_fixed_d_katz.py --d 3 --k 3 --pmax 1500
"""

import argparse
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


def diagonal(n, k):
    """D_k = Sum over ordered a in mu_n^k of (#distinct orderings of its multiset).

    Group by the partition of k: a multiset with multiplicities m_1..m_r over r distinct values
    occurs for  n(n-1)...(n-r+1) * (k! / prod m_i!)  ordered tuples, each of which admits
    k!/prod m_i! rearrangements.
    """
    from itertools import chain

    def partitions(k, maxpart=None):
        if maxpart is None:
            maxpart = k
        if k == 0:
            yield []
            return
        for first in range(min(k, maxpart), 0, -1):
            for rest in partitions(k - first, first):
                yield [first] + rest

    total = 0
    for part in partitions(k):
        r = len(part)
        ways = math.factorial(k) // math.prod(math.factorial(m) for m in part)
        # divide by the permutations of equal multiplicities to avoid double counting values
        from collections import Counter
        c = Counter(part)
        ways //= math.prod(math.factorial(v) for v in c.values())
        falling = math.prod(n - i for i in range(r))
        orderings = math.factorial(k) // math.prod(math.factorial(m) for m in part)
        total += ways * falling * orderings
    return total


def R_k(p, d, kmax):
    """R_k for k = 1..kmax, exactly, from P(xi) over the whole xi-plane."""
    g = primitive_root(p)
    h = pow(g, d, p)                                  # generator of the index-d subgroup
    n = (p - 1) // d
    mu = np.array([pow(h, t, p) for t in range(n)], dtype=np.int64)
    x = np.arange(p)
    E1 = np.exp(2j * np.pi * np.outer(mu, x) / p)
    E2 = np.exp(2j * np.pi * np.outer((mu * mu) % p, x) / p)
    P = E1.T @ E2
    a2 = np.abs(P) ** 2
    out, cur = {}, np.ones_like(a2)
    for k in range(1, kmax + 1):
        cur = cur * a2
        out[k] = float(cur.sum() / p ** 2)
    return out, n


def run(d, ks, pmax, ratio=1.45):
    ps, nxt = [], 30
    for p in range(11, pmax):
        if isprime(p) and (p - 1) % d == 0 and p >= nxt:
            ps.append(p)
            nxt = int(p * ratio)
    print("=" * 104)
    print(f"(V) at FIXED d = {d}, p -> infinity.   mu_n = the index-{d} subgroup, n = (p-1)/{d}.")
    print("Prediction: R_k = D_k + n^{2k}/p^2 + E with E/N_k -> 0 like p^{-1/2}.")
    print("=" * 104)
    for k in ks:
        print(f"\n--- k = {k} ---")
        print(f"{'p':>6} {'n':>6} {'R_k':>16} {'D_k':>16} {'N_k = n^2k/p^2':>17} "
              f"{'(D+N)/R':>9} {'E = R-D-N':>14} {'E/N_k':>10} {'E/p^{2k-5/2}':>13}")
        rows = []
        for p in ps:
            rk, n = R_k(p, d, k)
            R = rk[k]
            D = diagonal(n, k)
            N = n ** (2 * k) / p ** 2
            E = R - D - N
            rows.append((p, E / N))
            print(f"{p:>6} {n:>6} {R:>16.6g} {D:>16.6g} {N:>17.6g} "
                  f"{(D + N) / R:>9.5f} {E:>14.6g} {E / N:>10.5f} "
                  f"{E / p ** (2 * k - 2.5):>13.4g}")
            sys.stdout.flush()
        if len(rows) >= 3:
            lp = np.log(np.array([r[0] for r in rows], dtype=float))
            le = np.log(np.abs(np.array([r[1] for r in rows])) + 1e-300)
            slope = float(np.polyfit(lp, le, 1)[0])
            print(f"    |E|/N_k decays as p^{slope:+.3f}   "
                  f"(prediction: p^-0.500 from the one Deligne saving)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--d", type=int, default=3)
    ap.add_argument("--k", type=int, nargs="+", default=[3])
    ap.add_argument("--pmax", type=int, default=1500)
    args = ap.parse_args()
    run(args.d, args.k, args.pmax)


if __name__ == "__main__":
    main()
