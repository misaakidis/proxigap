#!/usr/bin/env python3
"""Conj:SA as a resultant-gcd statement about two CONSECUTIVE cyclotomics.

A collision pair (A,B) of multisets in mu_n is exactly a sparse polynomial

    f(T) = sum_{a in A} T^a - sum_{b in B} T^b        (6 terms, coefficients +-1)

with, writing zeta for a primitive n-th root of unity in F_p (p = 1 mod n),

    e1(A) = e1(B)   <=>   f(zeta)   = 0  in F_p     <=>   p | Res(Phi_n,   f)
    p2(A) = p2(B)   <=>   f(zeta^2) = 0  in F_p     <=>   p | Res(Phi_{n/2}, f)

because p2 sums the SQUARES, and zeta^2 is a primitive (n/2)-th root.  So

    a collision at p   <=>   p | gcd( Res(Phi_n, f), Res(Phi_{n/2}, f) ) ,

i.e. Conj:SA is the statement that the resultants of a sparse +-1 polynomial against
two CONSECUTIVE LEVELS OF THE FRI TOWER are essentially coprime -- with the total
number of large common prime factors, over all f, bounded by O(n^3).

Z-relations (the D_3 term) are exactly Res = 0.  This script measures the gcd for
actual collision pairs.  For n = 2^v, Phi_n(T) = T^{n/2} + 1, so Z[zeta_n] is
Z[T]/(T^{n/2}+1) and the norm is the determinant of a NEGACYCLIC matrix -- exact
integer arithmetic, no sympy needed.

Usage: python3 experiments/resultant_gcd_probe.py [n]
"""
import sys, os
from math import gcd
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime, mu


def negacyclic_det(c, m):
    """det of multiplication-by-f on Z[T]/(T^m+1), f = sum c[i] T^i.  Bareiss, exact."""
    A = [[(c[i - j] if i - j >= 0 else -c[i - j + m]) for j in range(m)] for i in range(m)]
    prev, sign = 1, 1
    for k in range(m - 1):
        if A[k][k] == 0:
            for r in range(k + 1, m):
                if A[r][k] != 0:
                    A[k], A[r] = A[r], A[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, m):
            for j in range(k + 1, m):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[m - 1][m - 1]


def res_phi(f, n):
    """Res(Phi_n, f) for n = 2^v (Phi_n = T^{n/2}+1); f is a dict exp -> coeff."""
    m = n // 2
    c = [0] * m
    for e, s in f.items():
        e %= n
        c[e if e < m else e - m] += s if e < m else -s
    return negacyclic_det(c, m)


def collision_pairs(n, p):
    U = mu(n, p).tolist()
    d = defaultdict(list)
    for i in range(n):
        for j in range(i, n):
            sij, qij = U[i] + U[j], U[i] ** 2 + U[j] ** 2
            for k in range(j, n):
                d[((sij + U[k]) % p, (qij + U[k] ** 2) % p)].append((i, j, k))
    return [v for v in d.values() if len(v) > 1]


def poly_of(A, B):
    f = defaultdict(int)
    for a in A:
        f[a] += 1
    for b in B:
        f[b] -= 1
    return {e: s for e, s in f.items() if s}


def main(n=32, per_prime=4):
    W = [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]
    print(f"n={n}, Phi_n = T^{n//2}+1, window {len(W)} primes")
    tally = defaultdict(int)
    for p in W:
        coll = collision_pairs(n, p)
        if not coll:
            continue
        print(f"\np={p}: {len(coll)} colliding fibres")
        for v in coll[:per_prime]:
            f = poly_of(v[0], v[1])
            Rn, Rh = res_phi(f, n), res_phi(f, n // 2)
            g = gcd(abs(Rn), abs(Rh))
            odd = g // p if g % p == 0 else None
            two = 0
            r = odd
            while r and r % 2 == 0:
                r //= 2
                two += 1
            print(f"  A={v[0]} B={v[1]}")
            print(f"    Res(Phi_{n},f)={Rn}   Res(Phi_{n//2},f)={Rh}")
            print(f"    gcd={g}  = 2^{two} * {r} * p" if odd else f"    gcd={g}  (p does NOT divide!)")
            tally['ok' if odd else 'bad'] += 1
            tally['odd_cofactor_gt1'] += (odd is not None and r != 1)
    print(f"\nsummary: {dict(tally)}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 32)
