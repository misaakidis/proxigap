#!/usr/bin/env python3
"""Exact audit for section 19 of notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md.

One fold step on a smooth domain at a split prime (F_97, zeta=8 of order 16,
and F_193, zeta of order 32).  Claims checked on seeded random instances:

  1. Syndrome interleave: s_{2i}(f) = 2 s'_i(f_e), s_{2i-1}(f) = 2 s'_i(f_o).
  2. Fold of a locator: Q(X)Q(-X) = (-1)^s G(Q)(X^2), and the Jacobian of G in
     coefficient coordinates is +-2^s e_s prod_{i<k}(x_i+x_k); it vanishes
     exactly at an antipodal pair.
  3. Kill challenge: a single error at x leaves the folded pencil at z=-x only.
  4. Blindness: m folds send EVERY degree-s locator on the domain to (Y-1)^s.
  5. Layer expansion: every subset E of the domain is uniquely a tower of
     pair-free layers, Lambda_E(X) = prod_i f_{S_i}(X^(2^i)).

Stdlib only; runs in about a second.  These are algebraic identities with
proofs in the note; the run is regression evidence, not a counting bound.
"""
import random
from itertools import combinations


def order_element(p, N):
    for g in range(2, p):
        z = pow(g, (p - 1) // N, p)
        if pow(z, N // 2, p) == p - 1:
            return z
    raise ValueError


def poly_from_roots(roots, p):
    out = [1]
    for r in roots:
        nxt = [0] * (len(out) + 1)
        for i, c in enumerate(out):
            nxt[i + 1] = (nxt[i + 1] + c) % p
            nxt[i] = (nxt[i] - r * c) % p
        out = nxt
    return out


def mul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % p
    return out


def fold(Q, p):
    """G(Q)(Y) with Q(X)Q(-X) = (-1)^s G(Q)(X^2); Q monic of degree s."""
    s = len(Q) - 1
    prod = mul(Q, [(-1) ** i * c % p for i, c in enumerate(Q)], p)
    assert all(c == 0 for c in prod[1::2])
    sign = (-1) ** s
    return [sign * c % p for c in prod[0::2]]


def det(m, p):
    m = [row[:] for row in m]
    n = len(m)
    d = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if m[r][c]), None)
        if piv is None:
            return 0
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            d = -d
        d = d * m[c][c] % p
        inv = pow(m[c][c], p - 2, p)
        for r in range(c + 1, n):
            f = m[r][c] * inv % p
            if f:
                m[r] = [(x - f * y) % p for x, y in zip(m[r], m[c])]
    return d % p


def elem(roots, p):
    """e_0..e_s of the roots."""
    Q = poly_from_roots([(-r) % p for r in roots], p)
    return Q[::-1]


def jacobian_fold(roots, p):
    """det of d(e(x^2))/d(e(x)) by the chain rule through root coordinates."""
    s = len(roots)

    def de(xs):
        cols = []
        for i in range(s):
            rest = elem(xs[:i] + xs[i + 1:], p)
            cols.append([rest[j - 1] for j in range(1, s + 1)])
        return [[cols[i][j] for i in range(s)] for j in range(s)]

    sq = [x * x % p for x in roots]
    top = det(de(sq), p)
    for x in roots:
        top = top * 2 * x % p
    bottom = det(de(roots), p)
    return top * pow(bottom, p - 2, p) % p


def layers(E, N):
    """Pair-free layers S_0, S_1, ... of an exponent set E in Z/N."""
    out = []
    while N >= 1 and E:
        d = N // 2
        if N == 1:
            out.append(sorted(E))
            break
        singles = sorted(t for t in E if (t + d) % N not in E)
        pairs = sorted({t % d for t in E if (t + d) % N in E})
        out.append(singles)
        E, N = set(pairs), d
    return out


def audit(p, N, rng, trials):
    zeta = order_element(p, N)
    d = N // 2
    D = [pow(zeta, t, p) for t in range(N)]
    Dp = [pow(zeta, 2 * t, p) for t in range(d)]
    inv2 = pow(2, p - 2, p)
    m = N.bit_length() - 1
    checks = 0
    for _ in range(trials):
        f = [rng.randrange(p) for _ in range(N)]
        fe = [(f[t] + f[t + d]) * inv2 % p for t in range(d)]
        fo = [(f[t] - f[t + d]) * inv2 * pow(D[t], p - 2, p) % p
              for t in range(d)]
        for i in range(1, d):
            se = sum(fe[t] * pow(Dp[t], i, p) for t in range(d)) % p
            so = sum(fo[t] * pow(Dp[t], i, p) for t in range(d)) % p
            s_even = sum(f[t] * pow(D[t], 2 * i, p) for t in range(N)) % p
            s_odd = sum(f[t] * pow(D[t], 2 * i - 1, p) for t in range(N)) % p
            assert s_even == 2 * se % p and s_odd == 2 * so % p
            checks += 2

        s = rng.randrange(2, min(7, d))
        E = rng.sample(range(N), s)
        roots = [D[t] for t in E]
        Q = poly_from_roots(roots, p)
        assert fold(Q, p) == poly_from_roots([r * r % p for r in roots], p)
        expect = pow(2, s, p) * elem(roots, p)[s] % p
        for a, b in combinations(roots, 2):
            expect = expect * (a + b) % p
        got = jacobian_fold(roots, p)
        assert got in (expect, (-expect) % p)
        has_pair = any((a + b) % p == 0 for a, b in combinations(roots, 2))
        assert (got == 0) == has_pair
        G = Q
        for _ in range(m):
            G = fold(G, p)
        assert G == poly_from_roots([1] * s, p)
        checks += 3

        t = rng.randrange(N)
        e = rng.randrange(1, p)
        eu = e * inv2 % p
        ew = e * inv2 * pow(D[t], p - 2, p) % p
        kills = [z for z in range(p) if (eu + z * ew) % p == 0]
        assert kills == [(-D[t]) % p]
        checks += 1

        E = set(rng.sample(range(N), rng.randrange(1, N)))
        lam = poly_from_roots([D[t] for t in E], p)
        rebuilt, level, size = [1], N, 0
        for i, S in enumerate(layers(set(E), N)):
            dd = level // 2
            assert level == 1 or len({t % dd for t in S}) == len(S)
            step = N // level
            factor = poly_from_roots([pow(zeta, step * t, p) for t in S], p)
            spread = [0] * ((len(factor) - 1) * step + 1)
            spread[::step] = factor
            rebuilt = mul(rebuilt, spread, p)
            size += step * len(S)
            level = dd
        assert rebuilt == lam and size == len(E)
        checks += 1
    return checks


def main():
    rng = random.Random(20261112)
    total = 0
    for p, N in ((97, 16), (193, 32)):
        c = audit(p, N, rng, 200)
        print(f"p={p} N={N}: {c} exact identities")
        total += c
    print(f"fold step: {total} assertions passed")


if __name__ == '__main__':
    main()
