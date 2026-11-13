#!/usr/bin/env python3
"""Audit for section 14 of notes/DYADIC_QUADRATURE_RIGIDITY_20261113.md.

The FRI fold at challenge z on the smooth domain mu_N over a split prime:
    fold_z(e)(x^2) = (e(x) + e(-x))/2 + z (e(x) - e(-x))/(2x).

Claims asserted (exact arithmetic over F_97, N = 16, and F_193, N = 32):

  1. Kernel.  fold_z(e) = 0 iff e(x) = lam(x^2) (x - z) for some function lam
     on mu_(N/2).
  2. Kill value.  On a fibre {x, -x} with error (c1, c2) != (0, 0), the
     folded error vanishes at exactly one z in F_p u {inf}:
         kappa = x (c2 + c1)/(c2 - c1)   (inf if c1 = c2),
     a Moebius image of the ratio c2/c1.  A single (c2 = 0) has kappa = -x,
     a point of the domain.
  3. Drop count.  For a fixed codeword H and residual r = u - H, the number
     of erroneous fibres of fold_z(r) is (erroneous fibres of r) minus
     #{fibres with kappa = z}.  Hence:
       (a) if r has no fibre with both points wrong (pair-free support), the
           count drops by at most one, and only for z in mu_N;
       (b) the challenges z at which the count drops by at least m number at
           most F/m, F the number of erroneous fibres.
  4. Codeword switching.  (a) and (b) are relative to one H.  An explicit
     instance (N = 16, k = 4, F_97) where fold_z(u) is closer to
     RS[8, 2] than fold_z(H) for the codeword H nearest to u, at a challenge
     outside mu_16, so the fold's bad challenges are not bounded by the
     kill values of any single residual.

Runtime: a few seconds.  Stdlib only.
"""
import itertools
import random

CASES = {16: 97, 32: 193}


def root(N, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // N, p)
        if pow(z, N // 2, p) == p - 1:
            return z


def fold(e, dom, z, p):
    """e: dict x -> value on mu_N. Returns dict y -> folded value."""
    inv2 = pow(2, p - 2, p)
    out = {}
    for x in dom:
        y = x * x % p
        if y in out:
            continue
        mx = (-x) % p
        a = (e[x] + e[mx]) * inv2 % p
        b = (e[x] - e[mx]) * inv2 * pow(x, p - 2, p) % p
        out[y] = (a + z * b) % p
    return out


def evalpoly(c, x, p):
    return sum(ci * pow(x, i, p) for i, ci in enumerate(c)) % p


def dist_to_rs(word, pts, k, p):
    """Exact distance from word (dict) to RS[pts, k] by brute force over
    k-subsets (interpolate, count disagreements)."""
    best = len(pts)
    for S in itertools.combinations(pts, k):
        # Lagrange interpolation through S
        def val(x):
            tot = 0
            for i, xi in enumerate(S):
                num, den = 1, 1
                for j, xj in enumerate(S):
                    if j != i:
                        num = num * (x - xj) % p
                        den = den * (xi - xj) % p
                tot = (tot + word[xi] * num * pow(den, p - 2, p)) % p
            return tot
        d = sum(1 for x in pts if val(x) != word[x])
        best = min(best, d)
    return best


def main():
    rng = random.Random(14)
    for N, p in CASES.items():
        zeta = root(N, p)
        dom = [pow(zeta, i, p) for i in range(N)]
        domset = set(dom)
        # 1. kernel
        for _ in range(50):
            z = rng.randrange(p)
            lam = {x * x % p: rng.randrange(p) for x in dom}
            e = {x: lam[x * x % p] * (x - z) % p for x in dom}
            assert all(v == 0 for v in fold(e, dom, z, p).values())
            e2 = dict(e)
            x0 = rng.choice(dom)
            e2[x0] = (e2[x0] + 1) % p
            assert any(v for v in fold(e2, dom, z, p).values())
        # 2. kill values
        for _ in range(300):
            x = rng.choice(dom)
            c1, c2 = rng.randrange(p), rng.randrange(p)
            if c1 == c2:
                continue
            kappa = x * (c2 + c1) * pow(c2 - c1, p - 2, p) % p
            e = {y: 0 for y in dom}
            e[x], e[(-x) % p] = c1, c2
            zeros = [z for z in range(p) if fold(e, dom, z, p)[x * x % p] == 0]
            assert zeros == [kappa], (x, c1, c2, zeros, kappa)
            if c2 == 0:
                assert kappa == (-x) % p and kappa in domset
        # 3. drop count, pair-free residuals and general residuals
        for _ in range(60):
            F = rng.randint(1, N // 2)
            fibres = rng.sample(sorted({x * x % p for x in dom}), F)
            rep = {y: next(x for x in dom if x * x % p == y) for y in fibres}
            pair_free = rng.random() < 0.5
            r = {x: 0 for x in dom}
            for y in fibres:
                x = rep[y] if rng.random() < 0.5 else (-rep[y]) % p
                r[x] = rng.randrange(1, p)
                if not pair_free:
                    r[(-x) % p] = rng.randrange(p)
            nz = {y for y in fibres if r[rep[y]] or r[(-rep[y]) % p]}
            drops = {}
            for z in range(p):
                fz = fold(r, dom, z, p)
                d = len(nz) - sum(1 for y in nz if fz[y])
                if d:
                    drops[z] = d
            if pair_free:
                assert all(d == 1 and z in domset for z, d in drops.items())
            for m in range(1, len(nz) + 1):
                assert sum(1 for d in drops.values() if d >= m) <= len(nz) // m
    print("1-3. kernel = lam(x^2)(x - z); one kill value per fibre, -x for a "
          "single; pair-free residuals drop by <= 1 and only at domain "
          "challenges; drop >= m at <= F/m challenges")

    # 4. codeword switching (N = 16, k = 4 over F_97; folded code RS[8,2])
    N, p, k = 16, 97, 4
    zeta = root(N, p)
    dom = [pow(zeta, i, p) for i in range(N)]
    half = sorted({x * x % p for x in dom})
    found = None
    for trial in range(4000):
        H = [rng.randrange(p) for _ in range(k)]
        G = [rng.randrange(p) for _ in range(k)]
        # u agrees with H on the even-index half of each... mix two codewords
        u = {x: evalpoly(H, x, p) for x in dom}
        for x in rng.sample(dom, 6):
            u[x] = evalpoly(G, x, p)
        Hw = {x: evalpoly(H, x, p) for x in dom}
        dH = sum(1 for x in dom if u[x] != Hw[x])
        z = rng.randrange(p)
        if pow(z, N, p) == 1:
            continue
        fu, fH = fold(u, dom, z, p), fold(Hw, dom, z, p)
        d_fixed = sum(1 for y in half if fu[y] != fH[y])
        d_best = dist_to_rs(fu, half, k // 2, p)
        if d_best < d_fixed:
            found = (trial, z, dH, d_fixed, d_best)
            break
    assert found
    print(f"4. codeword switching: at z = {found[1]} (not in mu_16), "
          f"fold_z(u) is at distance {found[4]} from RS[8,2] but {found[3]} "
          f"from fold_z(H), H nearest to u at distance {found[2]}")
    print("PASS")


if __name__ == "__main__":
    main()
