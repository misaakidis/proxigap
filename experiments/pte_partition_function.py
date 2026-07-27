#!/usr/bin/env python3
"""The PTE count is a partition function over mu_n, and a characteristic-polynomial moment.

DERIVATION.  eps_xi(x) = e_p(Q_xi(x)) for x in mu_n, Q_xi(x) = sum_{r<=w} xi_r x^r, U_xi = diag(eps).
The generating function for DISJOINT ordered pairs (A,B) weighted by syndrome is
prod_x (1 + z eps + w conj(eps)); at z = w = 1, orthogonality over xi gives

  (P)   #{(A,B) disjoint, p_r(A)=p_r(B) for r<=w}  =  p^-w sum_xi Z(xi),
        Z(xi) = prod_{x in mu_n} ( 1 + 2 cos(2 pi Q_xi(x) / p) )

and dropping disjointness, with det(I + U_xi) = prod_x (1 + eps_xi(x)),

  (D)   #{(A,B) any subsets, matching}  =  p^-w sum_xi |det(I + U_xi)|^2

(D) is a second moment of a characteristic polynomial -- the Keating-Snaith object -- for the
diagonal unitary built from the Weyl polynomial.  (P) is its ternary analogue: a partition function
whose sites are the points of mu_n and whose local weight is 1 + 2cos.

WHAT IT SETTLES.  Z(0) = 3^n, so the counting-threshold numerator is the ZERO MODE of the partition
function.  It also exposes a stated-identity error in THE_COUNTING_THRESHOLD_AND_WHAT_IS_LEFT.md:45,
which writes sum_a C(n,a)C(n-a,a) = 3^n.  That is false -- the equal-size sum is the CENTRAL
TRINOMIAL coefficient T_n ~ 3^n sqrt(3/(4 pi n)); the identity that gives 3^n allows unequal sizes.
The threshold VALUE is unaffected (the discrepancy is -(log n)/(2n) in the exponent).

WHAT IT DOES NOT BUY.  |Z(xi)| <= 3^n pointwise is the union bound already in hand, so (P) improves
nothing by itself; any gain needs cancellation in sum_{xi != 0} Z(xi), i.e. Conj:SA-type input.
Recorded because the data shows the xi != 0 part is NOT a small correction: at n=6, w=2, p=37 the
total is 9 while p^-w Z(0) = 0.53, so 94 percent of the count is carried off the zero mode.

Usage:  python3 experiments/pte_partition_function.py
"""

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


def run(n, w):
    p = next(q for q in range(n * n, 20 * n * n) if isprime(q) and (q - 1) % n == 0)
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    mus = [pow(h, t, p) for t in range(n)]
    pw = np.array([[pow(x, r, p) for x in mus] for r in range(1, w + 1)], dtype=np.int64)

    # brute force, ternary labellings
    T = 0
    for lab in itertools.product((0, 1, 2), repeat=n):
        A = [i for i, x in enumerate(lab) if x == 1]
        B = [i for i, x in enumerate(lab) if x == 2]
        if all((pw[r - 1][A].sum() - pw[r - 1][B].sum()) % p == 0 for r in range(1, w + 1)):
            T += 1
    # brute force, all subsets by syndrome
    syn = {}
    for k in range(n + 1):
        for A in itertools.combinations(range(n), k):
            key = tuple(int(pw[r][list(A)].sum() % p) for r in range(w)) if A else tuple([0] * w)
            syn[key] = syn.get(key, 0) + 1
    Rany = sum(v * v for v in syn.values())

    Zs = 0.0
    Ds = 0.0
    for xi in itertools.product(range(p), repeat=w):
        Q = (np.array(xi) @ pw) % p
        Zs += float(np.prod(1 + 2 * np.cos(2 * np.pi * Q / p)))
        Ds += abs(np.prod(1 + np.exp(2j * np.pi * Q / p))) ** 2
    Tn = sum(math.comb(n, a) * math.comb(n - a, a) for a in range(n // 2 + 1))
    print(f"n={n} w={w} p={p}:")
    print(f"   (P) disjoint : brute {T:>8}   xi-sum {Zs/p**w:>14.6f}   diff {abs(T-Zs/p**w):.2e}")
    print(f"   (D) any-size : brute {Rany:>8}   xi-sum {Ds/p**w:>14.6f}   diff {abs(Rany-Ds/p**w):.2e}")
    print(f"   Z(0) = 3^n = {3**n};   sum_a C(n,a)C(n-a,a) = T_n = {Tn}   "
          f"(ratio {Tn/3**n:.4f}, asymptotic sqrt(3/(4 pi n)) = {math.sqrt(3/(4*math.pi*n)):.4f})")
    print(f"   zero-mode share of the count: p^-w Z(0) = {3**n/p**w:.4f} of {T}  "
          f"-> {100*(1 - (3**n/p**w)/T):.1f} percent carried by xi != 0")
    sys.stdout.flush()


def trinomial_check():
    print()
    print("LEMMA  G_s = T_s (central trinomial), by swapping labels on the negative-weight points.")
    from collections import defaultdict
    for s in (2, 4, 8, 16):
        wts = [1] * (s // 2) + [-1] * (s // 2)
        dp = defaultdict(int)
        dp[0] = 1
        for wi in wts:
            nd = defaultdict(int)
            for d, c in dp.items():
                nd[d] += c
                nd[d + wi] += c
                nd[d - wi] += c
            dp = nd
        T = sum(math.comb(s, a) * math.comb(s - a, a) for a in range(s // 2 + 1))
        P = dp[0] / 3 ** s
        print(f"   s={s:>3}  G_s={dp[0]:>10}  T_s={T:>10}  {'OK' if dp[0]==T else 'MISMATCH'}   "
              f"P_s={P:.6f}   sqrt(3/(4 pi s))={math.sqrt(3/(4*math.pi*s)):.6f}   "
              f"{'>' if P > 1/3 else '='if abs(P-1/3)<1e-12 else '<'} 1/3")
    print("   => P_s > 1/3 iff s < 27/(4 pi) = 2.148, so only s=2, where P_2 = 1/3 EXACTLY.")


if __name__ == "__main__":
    for n, w in ((6, 2), (8, 2), (8, 3)):
        run(n, w)
    trinomial_check()
