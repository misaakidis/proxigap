#!/usr/bin/env python3
"""Exact audit for section 21 of notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md.

Three classical devices adapted to the records e_j(T) of a pair-free set T of
2-power roots of unity (N=2d, valuation normalised by v(1-zeta)=1):

  1. Euclid's algorithm on the even and odd parts (Routh-Hurwitz, Orlando).
     With e_0=1 the Hurwitz determinant of order n-1 built from e_0..e_n is
         Delta_{n-1}(e) = +- prod_{i<k} (x_i + x_k),
     checked over F_97 and F_193 on random root sets; and for pair-free T
         v(prod_{i<k}(x_i+x_k)) = sum_{i<k} 2^v_2(t_i-t_k) =: D(T),
     checked exactly in Z[zeta] for every pair-free T with |T| <= 5 at N=16.
     Hence Delta_{n-1}(e) is nonzero of valuation exactly D(T), unconditionally.
  2. Consequence asserted on the same sets: some permutation term of the
     Hurwitz determinant has valuation <= D(T) (the records cannot all be deep).
  3. Parity descent (the lowest 2-adic layer decides).  For integer weights
     w_v on the lines Q*zeta^v, let a be the j-th smallest 2-adic valuation,
     U the lines below it, G the lines at it, j'=j-|U|, c = sum_U v_2 + j' a.
     If binom(|G|, j') is odd then v(Phi_j(w)) = c*d exactly; checked on
     seeded random weights at d=8.

Stdlib only; about a second; run from experiments/.  None of this proves nonvanishing.
"""
import random
from itertools import combinations, permutations, product
from math import comb

from binary_carry_proof_audit import records, shift, valuation


def ring_mul(a, b):
    d = len(a)
    out = [0] * d
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                q, s = divmod(i + j, d)
                out[s] += (-x * y) if q else x * y
    return out


def root(t, N):
    d = N // 2
    out = [0] * d
    out[t % d] = -1 if (t % N) >= d else 1
    return out


def hurwitz(e, n):
    """Hurwitz matrix entries H[i][k] = e_{2k-i}, 1-based, order n-1."""
    get = lambda m: e[m] if 0 <= m <= n else None
    return [[get(2 * k - i) for k in range(1, n)] for i in range(1, n)]


def det_mod(m, p):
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


def orlando_mod_p(p, rng, trials):
    checks = 0
    for _ in range(trials):
        n = rng.randrange(2, 8)
        xs = rng.sample(range(1, p), n)
        e = [1]
        for x in xs:
            e = [((e[k] if k < len(e) else 0) +
                  (x * e[k - 1] if k else 0)) % p for k in range(len(e) + 1)]
        H = [[(v if v is not None else 0) for v in row] for row in hurwitz(e, n)]
        want = 1
        for a, b in combinations(xs, 2):
            want = want * (a + b) % p
        got = det_mod(H, p)
        assert got in (want, (-want) % p)
        checks += 1
    return checks


def depth_identity(N, max_size):
    d = N // 2
    sets = terms_ok = 0
    for n in range(2, max_size + 1):
        for V in combinations(range(d), n):
            for s in product((0, 1), repeat=n):
                T = [v + d * b for v, b in zip(V, s)]
                prod = [1] + [0] * (d - 1)
                D = 0
                for ti, tk in combinations(T, 2):
                    prod = ring_mul(prod, [a + b for a, b in
                                           zip(root(ti, N), root(tk, N))])
                    diff = (ti - tk) % N
                    D += diff & -diff
                assert valuation(prod) == D, (T, D)
                rec = records(T, N)
                vals = [valuation(r) for r in rec]
                H = hurwitz(list(range(n + 1)), n)
                best = min(
                    sum(vals[H[i][perm[i]]] for i in range(n - 1))
                    for perm in permutations(range(n - 1))
                    if all(H[i][perm[i]] is not None for i in range(n - 1)))
                assert best <= D, (T, best, D)
                terms_ok += 1
                sets += 1
    return sets


def parity_layer(d, rng, trials):
    hits = 0
    for _ in range(trials):
        n = rng.randrange(2, d + 1)
        lines = sorted(rng.sample(range(d), n))
        w = [rng.choice((-1, 1)) * rng.choice((1, 3, 5)) * 2 ** rng.randrange(4)
             for _ in lines]
        v2 = [(abs(x) & -abs(x)).bit_length() - 1 for x in w]
        out = [[1] + [0] * (d - 1)] + [[0] * d for _ in range(n)]
        for idx, (v, x) in enumerate(zip(lines, w)):
            for k in range(idx + 1, 0, -1):
                out[k] = [a + x * b for a, b in zip(out[k], shift(out[k - 1], v))]
        order = sorted(v2)
        for j in range(1, n + 1):
            a = order[j - 1]
            below = [x for x in v2 if x < a]
            g = sum(1 for x in v2 if x == a)
            jp = j - len(below)
            if comb(g, jp) % 2:
                c = sum(below) + jp * a
                assert valuation(out[j]) == c * d
                hits += 1
    return hits


def main():
    rng = random.Random(20261112)
    o = orlando_mod_p(97, rng, 300) + orlando_mod_p(193, rng, 300)
    print(f"Orlando identity over F_97, F_193: {o} root sets")
    s = depth_identity(16, 5)
    print(f"depth identity and term bound: {s} pair-free sets at N=16")
    h = parity_layer(8, rng, 2000)
    print(f"parity layer: {h} weighted records with exact valuation")
    print("classical devices: all assertions passed")


if __name__ == '__main__':
    main()
