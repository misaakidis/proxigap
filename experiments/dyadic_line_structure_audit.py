#!/usr/bin/env python3
"""Audit for section 18 of notes/DYADIC_QUADRATURE_RIGIDITY_20261113.md.

Bad challenges of one line (pencil) for RS[mu_16, 8] over F_p, with a = 3
recurrence checks and t = 5 errors (the horizon cell: C(16,5)/p^2 is 0.46
at p = 97).  A line is a pair of syndrome vectors (u, v) in F_p^8; an error
set T is bad at z if K_T(u + z v) = 0 and K_T v != 0, K_T the 3 x 8 matrix of
the recurrence with characteristic polynomial prod_{x in T}(X - x).

Claims asserted (exact, p = 97 and 193):

  1. Two-sunflower lines.  Take S_A = {2,4,7,8,10,15}, S_B = {5,6,7,8,11,13}
     and a codeword c supported on S_A u S_B (it vanishes on the six other
     points).  Splitting c = e_A - e_B with e_A on S_A, e_B on S_B gives
     equal syndromes.  Doing this twice gives u and v whose pencil has every
     5-subset of S_A and every 5-subset of S_B bad, at the 12 kill values
     z_x = -e_A^u(x)/e_A^v(x) (x in S_A) and likewise on S_B: at least 12
     distinct bad challenges, from error sets with trivial dihedral
     stabiliser.  The dimension count for a generic line allows 5-6.
  2. A one-sunflower line has exactly the kill values of its 6-set as bad
     challenges (6 of them, or fewer when two kill values coincide).

Scratch search quoted in the note (hill-climbing over lines built through
5 prescribed (T, z) incidences, 60 restarts x 150 steps): raw maximum of
free bad challenges 14 at p = 97 and 193 (two sunflowers plus two); after
removing stabiliser and sunflower structure, residual maximum 10 at p = 97
(final values 7-10 over 60 restarts) and 7 at p = 193 (final values 6-7
over 40 restarts).

Runtime: a few seconds.  Stdlib only.
"""
import random
from itertools import combinations

N, K_DEG, A, T_ERR = 16, 8, 3, 5
D = N - K_DEG


def gen(p):
    for b in range(2, p):
        g = pow(b, (p - 1) // N, p)
        if pow(g, N // 2, p) == p - 1:
            return g


def checks(T, xs, p):
    z = [1]
    for i in T:
        x = xs[i]
        nxt = [0] * (len(z) + 1)
        for d, c in enumerate(z):
            nxt[d] = (nxt[d] - x * c) % p
            nxt[d + 1] = (nxt[d + 1] + c) % p
        z = nxt
    return [[z[l - 1 - j] if 0 <= l - 1 - j < len(z) else 0
             for l in range(1, D + 1)] for j in range(A)]


def syndrome(e, xs, p):
    return [sum(e[i] * pow(xs[i], l, p) for i in range(N)) % p
            for l in range(1, D + 1)]


def bad_challenges(u, v, xs, p):
    out = {}
    for T in combinations(range(N), T_ERR):
        Km = checks(T, xs, p)
        a = [sum(r[i] * u[i] for i in range(D)) % p for r in Km]
        b = [sum(r[i] * v[i] for i in range(D)) % p for r in Km]
        nz = [i for i in range(A) if b[i]]
        if not nz:
            continue
        z = -a[nz[0]] * pow(b[nz[0]], p - 2, p) % p
        if all((a[i] + z * b[i]) % p == 0 for i in range(A)):
            out.setdefault(z, []).append(T)
    return out


def free(T):
    S = set(T)
    for s in (1, -1):
        for c in range(N):
            if (s, c) != (1, 0) and {(s * x + c) % N for x in S} == S:
                return False
    return True


def split_codeword(SA, SB, xs, p, rng):
    """e_A on SA, e_B on SB, e_A - e_B a codeword: return e_A."""
    outside = [i for i in range(N) if i not in SA | SB]
    while True:
        beta = rng.randrange(1, p)
        # c(X) = prod_{i outside}(X - x_i) (1 + beta X), degree 7 < 8
        poly = [1]
        for i in outside:
            x = xs[i]
            nxt = [0] * (len(poly) + 1)
            for d, c in enumerate(poly):
                nxt[d] = (nxt[d] - x * c) % p
                nxt[d + 1] = (nxt[d + 1] + c) % p
            poly = nxt
        poly = [(poly[d] + beta * (poly[d - 1] if d else 0)) % p
                for d in range(len(poly))] + [beta * poly[-1] % p]
        cw = [sum(c * pow(xs[i], d, p) for d, c in enumerate(poly)) % p
              for i in range(N)]
        if any(cw[i] == 0 for i in SA | SB):
            continue
        lam = {i: rng.randrange(2, p) for i in SA & SB}
        eA = [0] * N
        for i in SA:
            eA[i] = cw[i] * lam[i] % p if i in lam else cw[i]
        eB = [(eA[i] - cw[i]) % p for i in range(N)]
        assert all(eB[i] == 0 for i in range(N) if i not in SB)
        assert all(eB[i] for i in SB)
        return eA


def main():
    SA, SB = {2, 4, 7, 8, 10, 15}, {5, 6, 7, 8, 11, 13}
    for p in (97, 193):
        rng = random.Random(p)
        g = gen(p)
        xs = [pow(g, i, p) for i in range(N)]
        # 2. one sunflower
        eu = [rng.randrange(1, p) if i in SA else 0 for i in range(N)]
        ev = [rng.randrange(1, p) if i in SA else 0 for i in range(N)]
        bad = bad_challenges(syndrome(eu, xs, p), syndrome(ev, xs, p), xs, p)
        kill = {-eu[i] * pow(ev[i], p - 2, p) % p for i in SA}
        assert set(bad) == kill and len(kill) <= 6
        # 1. two sunflowers
        for _ in range(20):
            eAu = split_codeword(SA, SB, xs, p, rng)
            eAv = split_codeword(SA, SB, xs, p, rng)
            u, v = syndrome(eAu, xs, p), syndrome(eAv, xs, p)
            bad = bad_challenges(u, v, xs, p)
            subsets = {T for Ts in bad.values() for T in Ts}
            want = {tuple(sorted(set(S) - {x})) for S in (SA, SB) for x in S}
            if want <= subsets and len(bad) >= 12:
                break
        else:
            raise AssertionError("no two-sunflower line found")
        assert all(free(T) for T in want)
        print(f"p={p}: one sunflower gives exactly its {len(kill)} kill values; a two-sunflower "
              f"line has {len(bad)} distinct bad challenges, all 12 five-subsets "
              f"of S_A and S_B bad, every one with trivial dihedral stabiliser")
    print("PASS")


if __name__ == "__main__":
    main()
