#!/usr/bin/env python3
"""
difference_set_checks.py -- verification for notes/difference_set_nonexistence.md.

Tests whether difference-set nonexistence machinery applies to our sporadics:
  (2) self-conjugacy of p mod n           -> impossible whenever n | p-1
  (4) multiplier group of a sporadic      -> measured trivial
  (3) Schmidt field descent hypothesis    -> X*conj(X) is not a rational integer
"""
import sys
sys.path.insert(0, '/home/marios/source/proxigap')
import experiments.rem_correlation as R
from math import gcd


def self_conjugate(p, n):
    """Least f with p^f = -1 mod n, else None.  Impossible when p = 1 mod n and n >= 3."""
    x = p % n
    for f in range(1, 2 * n + 2):
        if x == (-1) % n:
            return f
        x = x * p % n
    return None


def frobenius_trivial(n, p):
    """x^p == x on mu_n?  Always true when p = 1 mod n (Fermat) -- the multiplier is the identity."""
    return all(pow(int(x), p, p) == int(x) for x in R.mu(n, p))


def sporadics_m4(n, p):
    """All normalised (containing 1) 4-subsets of mu_n with e1 = e2 = 0, via the conic
    b^2+bc+c^2+b+c+1 = 0 of rem_extreme_value.md 13.1."""
    els = [int(x) for x in R.mu(n, p)]
    S = set(els)
    inv2 = (p + 1) // 2
    out = set()
    for b in els:
        for rt in set(R.sqrt_mod((-3 * b * b - 2 * b - 3) % p, p)):
            c = (-(b + 1) + rt) * inv2 % p
            d = (-1 - b - c) % p
            if c in S and d in S and len({1, b, c, d}) == 4:
                out.add(frozenset({1, b, c, d}))
    return out


def multiplier_group(M, n, p):
    """{t in (Z/n)^* : M^(t) is again a solution}, and which of those act as M^(t) = cM."""
    els = [int(x) for x in R.mu(n, p)]

    def pj(S, j):
        return sum(pow(x, j, p) for x in S) % p
    good, mult = [], []
    for t in range(1, n):
        if gcd(t, n) != 1:
            continue
        Mt = frozenset(pow(x, t, p) for x in M)
        if len(Mt) != 4:
            continue
        if pj(Mt, 1) == 0 and pj(Mt, 2) == 0:
            good.append(t)
            if any(frozenset((c * x) % p for x in M) == Mt for c in els):
                mult.append(t)
    return good, mult


def vanishing_spectrum(M, n, p):
    return sorted(j for j in range(n) if sum(pow(x, j, p) for x in M) % p == 0)


if __name__ == '__main__':
    from sympy import isprime
    print("(2) self-conjugacy -- p = 1 mod n forces p^f = 1, so p^f = -1 needs n | 2")
    for n in (16, 32, 64, 128):
        ps = [q for q in range(2, 4000) if isprime(q) and (q - 1) % n == 0][:6]
        print(f"    n={n:4d}: " + "  ".join(f"p={q}:{self_conjugate(q, n) or 'no'}" for q in ps))
    print("\n(4) Frobenius multiplier x -> x^p is the identity on mu_n:")
    for n, p in ((16, 97), (32, 641), (64, 193), (128, 641)):
        print(f"    n={n:4d} p={p:4d}: {frobenius_trivial(n, p)}")
    print("\n(4) multiplier group of genuine sporadics (m=4, n=128):")
    for p in (257, 641, 1409):
        n = 128
        els = [int(x) for x in R.mu(n, p)]
        i4 = [x for x in els if pow(x, 4, p) == 1 and pow(x, 2, p) != 1][0]
        char0 = {frozenset({x, (-x) % p, x * i4 % p, (-x * i4) % p}) for x in els}
        spor = [M for M in sporadics_m4(n, p) if M not in char0]
        if not spor:
            continue
        M = spor[0]
        good, mult = multiplier_group(M, n, p)
        print(f"    p={p:5d}: |S(M)|={len(vanishing_spectrum(M, n, p)):3d}  "
              f"solutions under t: {good}   true multipliers: {mult}")
