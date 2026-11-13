#!/usr/bin/env python3
"""Audit for section 15 of notes/DYADIC_QUADRATURE_RIGIDITY_20261113.md.

The transfer operator of the doubling map x -> x^2 on mu_N, over a split
prime (exact arithmetic over F_97, N = 16, and F_193, N = 32).

Claims asserted:

  1. The FRI fold is a weighted transfer operator:
         fold_z(e)(y) = sum over x^2 = y of g_z(x) e(x),  g_z(x) = (x + z)/(2x).
     A single at x is killed exactly when the weight vanishes, z = -x.
  2. Iterating with geometric challenges z, z^2, z^4, ... telescopes:
         prod_i g_(z^(2^i))(x^(2^i)) = (1 - z^N) x / (N (x - z))   (x in mu_N),
     so the full fold of e is (1 - z^N)/N * sum_x e(x) x/(x - z): for e the
     values of a polynomial f of degree < N this is f(z).
  3. The unweighted operator (z = 0, averaging over fibres) maps x^k to
     y^(k/2) for k even and kills odd k, so it is nilpotent on mean-zero
     functions: L^(v+1) kills x^k when v = v_2(k).  Correlations between
     levels under the uniform measure vanish exactly except at resonant
     frequencies.
  4. Counting recursion.  For A in mu_N with image multiset under squaring,
     the even power sums of A are power sums of the image, and the odd ones
     see only the singles with signs.  For a fixed image the number of
     sign choices s with sum_y s_y w_y^j = 0 for every odd j <= h is
         2^|S| p^(-h') sum over xi in F_p^h' of prod_y cos(2 pi xi.v_y / p),
     h' the number of odd j <= h, v_y = (w_y^j)_j.  Checked against direct
     enumeration (the cosine sum is evaluated in floating point and
     rounded; the integer agrees exactly).
  5. Characteristic 0 (stand-in prime 998244353): at N = 16 the sets with
     p_1 = 0 are exactly the 2^8 pair-closed sets (Lam-Leung), so the odd
     factor is the indicator of "no singles" and the recursion is exact.

Runtime: a few seconds.  Stdlib only.
"""
import cmath
import itertools
import math
import random

CASES = {16: 97, 32: 193}


def root(N, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // N, p)
        if pow(z, N // 2, p) == p - 1:
            return z


def inv(a, p):
    return pow(a % p, p - 2, p)


def main():
    rng = random.Random(15)
    for N, p in CASES.items():
        zeta = root(N, p)
        dom = [pow(zeta, i, p) for i in range(N)]
        # 1. fold as weighted transfer operator
        for _ in range(100):
            z = rng.randrange(p)
            e = {x: rng.randrange(p) for x in dom}
            inv2 = inv(2, p)
            for x in dom:
                mx = (-x) % p
                fold = ((e[x] + e[mx]) * inv2
                        + z * (e[x] - e[mx]) * inv2 * inv(x, p)) % p
                g = lambda t: (t + z) * inv(2 * t, p) % p
                assert fold == (g(x) * e[x] + g(mx) * e[mx]) % p
        # 2. geometric challenges telescope to evaluation
        m = N.bit_length() - 1
        for _ in range(50):
            z = rng.randrange(p)
            if pow(z, N, p) == 1:
                continue
            f = [rng.randrange(p) for _ in range(N)]
            vals = {x: sum(c * pow(x, i, p) for i, c in enumerate(f)) % p
                    for x in dom}
            # iterate the fold
            cur, pts, zz = dict(vals), list(dom), z
            for _ in range(m):
                inv2 = inv(2, p)
                nxt = {}
                for x in pts:
                    y = x * x % p
                    if y in nxt:
                        continue
                    mx = (-x) % p
                    nxt[y] = ((cur[x] + cur[mx]) * inv2
                              + zz * (cur[x] - cur[mx]) * inv2 * inv(x, p)) % p
                cur, pts, zz = nxt, sorted(nxt), zz * zz % p
            assert list(cur.values()) == [sum(c * pow(z, i, p)
                                              for i, c in enumerate(f)) % p]
            for x in dom:
                w = 1
                for i in range(m):
                    xi, zi = pow(x, 2 ** i, p), pow(z, 2 ** i, p)
                    w = w * (xi + zi) * inv(2 * xi, p) % p
                assert w == (1 - pow(z, N, p)) * x * inv(N * (x - z), p) % p
        # 3. nilpotence of the unweighted operator on monomials
        inv2 = inv(2, p)
        for k in range(1, N):
            v = (k & -k).bit_length() - 1
            cur, pts = {x: pow(x, k, p) for x in dom}, list(dom)
            for step in range(v + 1):
                nxt = {}
                for x in pts:
                    y = x * x % p
                    if y not in nxt:
                        nxt[y] = (cur[x] + cur[(-x) % p]) * inv2 % p
                cur, pts = nxt, sorted(nxt)
                if step < v:
                    assert any(cur.values())
            assert not any(cur.values()), (k, v)
        # 4. Fourier formula for signed singles
        for _ in range(25):
            S = rng.sample(sorted({x * x % p for x in dom}), rng.randint(2, 7))
            w = {y: next(x for x in dom if x * x % p == y) for y in S}
            h = rng.choice((1, 3))
            odd = [j for j in range(1, h + 1, 2)]
            direct = 0
            for s in itertools.product((1, -1), repeat=len(S)):
                if all(sum(si * pow(w[y], j, p) for si, y in zip(s, S)) % p == 0
                       for j in odd):
                    direct += 1
            tot = 0.0
            for xi in itertools.product(range(p), repeat=len(odd)):
                prod = 1.0
                for y in S:
                    dot = sum(a * pow(w[y], j, p) for a, j in zip(xi, odd)) % p
                    prod *= math.cos(2 * math.pi * dot / p)
                tot += prod
            fourier = 2 ** len(S) * tot / p ** len(odd)
            assert abs(fourier - direct) < 1e-6, (direct, fourier)
    print("1. fold_z = transfer operator with weight (x+z)/(2x)")
    print("2. geometric challenges telescope to the Cauchy kernel: full "
          "fold = evaluation at z")
    print("3. unweighted operator nilpotent on mean-zero monomials")
    print("4. signed-singles count = 2^|S| p^-h' sum_xi prod cos(...)")

    # 5. characteristic 0 stand-in
    N, p = 16, 998244353
    zeta = root(N, p)
    dom = [pow(zeta, i, p) for i in range(N)]
    count = pairclosed = 0
    for mask in range(1 << N):
        A = [dom[i] for i in range(N) if mask >> i & 1]
        if sum(A) % p == 0:
            count += 1
            pairclosed += all(((mask >> i) & 1) == ((mask >> (i + 8)) & 1)
                              for i in range(8))
    assert count == pairclosed == 256
    print("5. N=16, large prime: p_1(A) = 0 exactly for the 256 pair-closed "
          "sets")
    print("PASS")


if __name__ == "__main__":
    main()
