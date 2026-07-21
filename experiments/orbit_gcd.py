#!/usr/bin/env python3
"""
orbit_gcd.py -- the contrapositive/gcd mechanism: measure gcd(g_1,...,g_k) over accident orbits.

Setup.  An accident at p is a non-diagonal tuple z=(a,b) in mu_n^6 with 𝔭|F_1(z) and 𝔭|F_2(z),
where F_1 = sum a_i - sum b_j, F_2 = sum a_i^2 - sum b_j^2 in Z[zeta_n] and 𝔭 is the degree-1
prime fixing the embedding mu_n -> F_p.  Writing z by its exponent vector, F_i(z) is a FIXED
algebraic integer independent of p, so
        g(z) := gcd( N(F_1(z)), N(F_2(z)) )   in Z          (N = absolute norm)
is a FIXED integer with  p | g(z).   [𝔭|F_i => p=N(𝔭) | N(F_i).]

Mechanism under test: if k accident orbits exist then p | gcd(g_1,...,g_k); if k independent
orbits provably had gcd < p ~ n^2, k would be bounded.  DECISIVE MEASUREMENT: what is
gcd(g_1,...,g_k)/p at primes with large K(p)?  ==1 means p is the only shared factor (orbits
"independent" apart from p); >>1 means the orbits share structure and the mechanism is dead.

Norms are computed exactly: for n=2^v, Phi_n(x)=x^h+1 with h=n/2, and N(f(zeta_n)) = det of
multiplication-by-f on Z[x]/(x^h+1) (a negacyclic h x h integer matrix).

Usage: python3 experiments/orbit_gcd.py
"""
import sys, itertools
from math import gcd
from functools import reduce
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from uline_energy import subgroup


def negacyclic_det(coeffs, h):
    """N(f(zeta)) for f given by coeffs (length h) in Z[x]/(x^h+1): det of the negacyclic
    multiplication matrix.  Exact integer Gaussian elimination over Fraction-free (Bareiss)."""
    # build matrix M[:,j] = x^j * f  reduced mod x^h+1
    M = [[0] * h for _ in range(h)]
    for j in range(h):
        for i in range(h):
            idx = i - j
            M[i][j] = coeffs[idx] if idx >= 0 else -coeffs[idx + h]
    # Bareiss fraction-free determinant (exact integers)
    sign = 1
    prev = 1
    for k in range(h - 1):
        if M[k][k] == 0:
            piv = next((r for r in range(k + 1, h) if M[r][k] != 0), None)
            if piv is None:
                return 0
            M[k], M[piv] = M[piv], M[k]
            sign = -sign
        for i in range(k + 1, h):
            for j in range(k + 1, h):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[h - 1][h - 1]


def norm_of_form(exps_a, exps_b, n, square=False):
    """N(F(z)) where F = sum zeta^{a_i} - sum zeta^{b_j} (or the squared-exponent version)."""
    h = n // 2
    c = [0] * h
    for e in exps_a:
        e = (2 * e) % n if square else e % n
        c[e % h] += 1 if e < h else -1        # zeta^{e} = -zeta^{e-h} for e>=h
    for e in exps_b:
        e = (2 * e) % n if square else e % n
        c[e % h] -= 1 if e < h else -1
    return negacyclic_det(c, h)


def accidents(p, n):
    """All non-diagonal solutions, as exponent 6-tuples (a-exps, b-exps)."""
    S = subgroup(p, n)[0]
    g = next(x for x in S if all(pow(x, n // q, p) != 1 for q in [2]))
    dlog = {}
    x = 1
    for e in range(n):
        dlog[x] = e
        x = x * g % p
    sq = [(y * y) % p for y in S]
    buckets = {}
    for t in itertools.combinations_with_replacement(range(n), 3):
        key = ((S[t[0]] + S[t[1]] + S[t[2]]) % p, (sq[t[0]] + sq[t[1]] + sq[t[2]]) % p)
        buckets.setdefault(key, []).append(t)
    out = []
    for v in buckets.values():
        if len(v) >= 2:
            for A, B in itertools.permutations(v, 2):
                out.append(([dlog[S[i]] for i in A], [dlog[S[i]] for i in B]))
    return out


def orbit_reps(acc, n):
    """Scaling orbit (a,b) -> (a+t, b+t) mod n; free, size n.  Canonical rep = lexicographic min."""
    seen = set()
    reps = []
    for (ea, eb) in acc:
        best = None
        for t in range(n):
            k = (tuple(sorted((e + t) % n for e in ea)), tuple(sorted((e + t) % n for e in eb)))
            if best is None or k < best:
                best = k
        if best not in seen:
            seen.add(best)
            reps.append(best)
    return reps


def main():
    cases = [(257, 16), (1249, 32), (1217, 32), (4481, 64)]
    print(f"{'p':>6} {'n':>4} {'K(orbits)':>10} {'typeA(F2=0)':>12} {'gcd(g_i)':>28} {'gcd/p':>10}")
    print("-" * 82)
    for (p, n) in cases:
        if (p - 1) % n:
            continue
        acc = accidents(p, n)
        reps = orbit_reps(acc, n)
        gs = []
        typeA = 0
        for (ea, eb) in reps:
            N1 = abs(norm_of_form(list(ea), list(eb), n, square=False))
            N2 = abs(norm_of_form(list(ea), list(eb), n, square=True))
            if N2 == 0:
                typeA += 1
            gs.append(gcd(N1, N2) if N2 else N1)
        G = reduce(gcd, gs)
        print(f"{p:>6} {n:>4} {len(reps):>10} {typeA:>12} {G:>28} {G // p if G % p == 0 else -1:>10}")
        assert all(gi % p == 0 for gi in gs), "p must divide every g_i"
    print("\n(p | every g_i by construction, so gcd >= p always; the informative number is gcd/p:")
    print(" ==1 => p is the ONLY shared factor; >>1 => orbits share structure.)")


if __name__ == "__main__":
    main()
