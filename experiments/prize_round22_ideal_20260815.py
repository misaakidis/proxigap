#!/usr/bin/env python3
"""PRIZE ROUND 22 -- the ideal of the divisor image, with its kill criterion.

Round 21 (U2) reduced the prize to 2*sigma coordinates: with K_0 = ker A ^ ker B
the jointly-explained sector, the kernels K_gamma descend to a partial spread of
q+1 pages of dimension sigma inside V = F^{t+1}/K_0, dim V <= 2 sigma, and

    B = #{ gamma : Kbar_gamma meets the image of Div_t in V }.

Round 19 (S3) proved no EQUIDISTRIBUTION statement about that image can be
strong enough. Round 21 therefore registered the only remaining shape: an
ALGEBRAIC INVARIANT -- a polynomial vanishing on the image of Div_t but not on a
spread page.

KILL CRITERION (pre-registered, Round 21 sec.5): if the image's ideal is
generated only in degrees at or above the counting threshold -- i.e. the minimal
vanishing degree is what a GENERIC point set of the same size would force -- then
there is no invariant and the route is dead.

This script measures, at reachable cells:
  (a) the number of DISTINCT image points (the concentration of Div_t in the
      pencil coordinates -- the quantity B is bounded by);
  (b) the minimal degree d of a nonzero form vanishing on the image, against
      (c) the same for a uniformly random point set of identical size (the
      generic baseline), and
  (d) the aligned subfamily (U a union of antipodal pairs), which by Round 20 T3
      has Lambda_o = 0 and must therefore lie in a proper subspace.

Run:  python3 experiments/prize_round22_ideal_20260815.py
"""

import functools
import itertools
from math import comb

import numpy as np

print = functools.partial(print, flush=True)


def mu(n, q):
    for a in range(2, q):
        w = pow(a, (q - 1) // n, q)
        if all(pow(w, d, q) != 1 for d in range(1, n)):
            return [pow(w, i, q) for i in range(n)]
    raise ValueError


def rank_mod(rows, q):
    """Rank over GF(q) of a list of rows (lists)."""
    M = [r[:] for r in rows]
    R = len(M)
    C = len(M[0]) if R else 0
    r = 0
    for c in range(C):
        piv = next((i for i in range(r, R) if M[i][c] % q), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], q - 2, q)
        M[r] = [(v * inv) % q for v in M[r]]
        for i in range(R):
            if i != r and M[i][c] % q:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[r][j]) % q for j in range(C)]
        r += 1
        if r == R:
            break
    return r


def monomials(nv, d):
    """All exponent tuples of total degree <= d in nv variables."""
    out = []
    for tot in range(d + 1):
        for c in itertools.combinations_with_replacement(range(nv), tot):
            e = [0] * nv
            for i in c:
                e[i] += 1
            out.append(tuple(e))
    return out


def min_vanishing_degree(pts, q, dmax=12):
    """Least d with a nonzero form of degree <= d vanishing on all pts."""
    nv = len(pts[0])
    for d in range(1, dmax + 1):
        mons = monomials(nv, d)
        if len(mons) > len(pts) + 1:
            return d, len(mons), "counting-forced"
        rows = []
        for p in pts:
            row = []
            for e in mons:
                acc = 1
                for i in range(nv):
                    if e[i]:
                        acc = acc * pow(int(p[i]), e[i], q) % q
                row.append(acc % q)
            rows.append(row)
        if rank_mod(rows, q) < len(mons):
            return d, len(mons), "GENUINE"
    return None, None, "none <= dmax"


def image_of_divisors(q, n, k, sigma, u, v, aligned_only=False):
    """{ (coeffs t..t+sigma-1 of Lambda_U * u, same for v) : |U| = t }."""
    dom = mu(n, q)
    t = n - k - sigma
    L = n - k
    pts = []
    idxs = range(n)
    for U in itertools.combinations(idxs, t):
        if aligned_only:
            S = set(U)
            if not all(((i + n // 2) % n) in S for i in S):
                continue
        lam = [1]
        for i in U:
            new = lam + [0]
            for d_ in range(len(lam)):
                new[d_ + 1] = (new[d_ + 1] - dom[i] * lam[d_]) % q
            lam = new                      # prod (1 - x X), reversed locator
        pt = []
        for w in (u, v):
            for j in range(sigma):
                acc = 0
                for r in range(min(t, t + j) + 1):
                    if t + j - r < L and r < len(lam):
                        acc = (acc + lam[r] * w[t + j - r]) % q
                pt.append(acc)
        pts.append(tuple(pt))
    return pts


def run(q, n, k, sigma, trials=2, seed=17):
    t = n - k - sigma
    L = n - k
    nv = 2 * sigma
    print(f"CELL q={q} n={n} k={k} sigma={sigma} t={t} L={L};  "
          f"|Div_t| = C({n},{t}) = {comb(n,t)};  ambient V = F^{nv}")
    rng = np.random.default_rng(seed)
    for tr in range(trials):
        u = [int(x) for x in rng.integers(0, q, L)]
        v = [int(x) for x in rng.integers(0, q, L)]
        pts = image_of_divisors(q, n, k, sigma, u, v)
        dist = set(pts)
        nz = [p for p in dist if any(p)]
        d, nm, kind = min_vanishing_degree(nz, q)
        rnd = [tuple(int(x) for x in rng.integers(0, q, nv)) for _ in nz]
        d2, nm2, kind2 = min_vanishing_degree(rnd, q)
        print(f"  pair #{tr}: distinct images {len(dist)} / {len(pts)}  "
              f"(nonzero {len(nz)});  min vanishing degree = {d} [{kind}]  "
              f"vs random baseline {d2} [{kind2}]")
    al = image_of_divisors(q, n, k, sigma, u, v, aligned_only=True)
    if al:
        r = rank_mod([list(p) for p in al], q)
        print(f"  aligned subfamily (antipodal unions): {len(al)} points, "
              f"spanning rank {r} of {nv}  -> "
              f"{'lies in a PROPER subspace' if r < nv else 'spans V'}")
    print()


if __name__ == "__main__":
    print("PRIZE ROUND 22 -- the ideal of the divisor image")
    print()
    run(97, 16, 4, 2)
    run(97, 16, 6, 2)
    run(97, 16, 4, 3)
    print("KILL CRITERION: 'GENUINE' means a form exists BELOW the counting")
    print("threshold, i.e. a real invariant; 'counting-forced' means the form")
    print("exists only because there are more monomials than points, which any")
    print("point set of that size has.  Only 'GENUINE' keeps the route alive.")
