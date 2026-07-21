#!/usr/bin/env python3
"""
gas_window_invariant.py -- the surviving arithmetic invariant behind the window gas.

For a window gas element delta = 1_A - 1_B (A,B disjoint s-subsets), the cyclotomic syndrome
    S_j(delta) = sum_{i in A} zeta^{ij} - sum_{i in B} zeta^{ij}  in Z[zeta_n],  j=1..w,
is NONZERO for some j (char-0 vacuity).  delta is a mod-p gas element iff the fixed prime p (via
zeta -> g) divides ALL S_j, i.e. p | N(I_delta), I_delta = (S_1,...,S_w).  Bad primes are exactly
the prime factors of the syndrome norms.  We (1) find the explicit p=17 window element at n=16,
(2) compute N(S_j) for it exactly (negacyclic det in Z[x]/(x^{n/2}+1)), confirming 17 | some norm,
and (3) exhibit the size, to classify case (i)/(ii)/(iii).
"""
import itertools
from math import gcd
from functools import reduce


def negacyclic_det(coeffs, h):
    M = [[0] * h for _ in range(h)]
    for j in range(h):
        for i in range(h):
            idx = i - j
            M[i][j] = coeffs[idx] if idx >= 0 else -coeffs[idx + h]
    sign = 1; prev = 1
    for k in range(h - 1):
        if M[k][k] == 0:
            piv = next((r for r in range(k + 1, h) if M[r][k] != 0), None)
            if piv is None:
                return 0
            M[k], M[piv] = M[piv], M[k]; sign = -sign
        for i in range(k + 1, h):
            for j in range(k + 1, h):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[h - 1][h - 1]


def norm_Sj(A, B, n, j):
    """N(sum_{i in A} zeta^{ij} - sum_{i in B} zeta^{ij}) in Z[zeta_n], n=2^v, Phi=x^{n/2}+1."""
    h = n // 2; c = [0] * h
    for i in A:
        e = (i * j) % n; c[e % h] += 1 if e < h else -1
    for i in B:
        e = (i * j) % n; c[e % h] -= 1 if e < h else -1
    return negacyclic_det(c, h)


def mu_gen(p, n):
    for g in range(2, p):
        hh = pow(g, (p - 1) // n, p)
        if hh != 1 and all(pow(hh, n // q, p) != 1 for q in [2]):
            return hh


def coset_exchange(A, B, n, d0):
    step = n // d0
    for T in (set(A) - set(B), set(B) - set(A)):
        for r in set(t % step for t in T):
            if not {r + step * a for a in range(d0)} <= T:
                return False
    return True


def find_window_gas(n, p, w, s):
    g = mu_gen(p, n); gp = [pow(g, i, p) for i in range(n)]
    d0 = 1
    while d0 <= w:
        d0 *= 2
    from collections import defaultdict
    B = defaultdict(list)
    for M in itertools.combinations(range(n), s):
        key = tuple(sum(pow(gp[i], jj, p) for i in M) % p for jj in range(1, w + 1))
        B[key].append(M)
    out = []
    for v in B.values():
        if len(v) < 2:
            continue
        for A, C in itertools.combinations(v, 2):
            if not (set(A) & set(C)) and not coset_exchange(A, C, n, d0):
                out.append((A, C))
    return out, d0


def main():
    n, p, w, s = 16, 17, 4, 6
    gas, d0 = find_window_gas(n, p, w, s)
    print(f"n={n} p={p} (mu_n = F_p^*? index={(p-1)//n}) w={w} s={s} d0={d0}: {len(gas)} window gas pairs")
    if gas:
        A, Bset = gas[0]
        print(f"  example: A={A}  B={Bset}  (disjoint, |A\\B|={len(set(A)-set(Bset))})")
        norms = [norm_Sj(A, Bset, n, j) for j in range(1, w + 1)]
        print(f"  cyclotomic syndrome norms N(S_j), j=1..{w}: {norms}")
        print(f"  gcd of norms = {reduce(gcd, [abs(x) for x in norms if x])}, "
              f"do all vanish over C? {all(x == 0 for x in norms)}")
        g = reduce(gcd, [abs(x) for x in norms if x])
        print(f"  => p={p} divides gcd(N(S_j))? {g % p == 0};  gcd = {g} = prime factorization {factor(g)}")
        print(f"  (char-0 vacuity: NOT all S_j vanish, so I_delta != 0; p | N(I_delta) is the accident)")


def factor(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1; m //= d
        d += 1
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


if __name__ == "__main__":
    main()
