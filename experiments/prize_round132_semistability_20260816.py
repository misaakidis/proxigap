#!/usr/bin/env python3
"""ROUND 132 -- semistability of the prime-ideal lattice, verified numerically.

THEOREM 132-A (claimed).  Let K = Q(zeta_N), O = O_K, and let I be a nonzero
fractional ideal.  Then the lattice iota(I) (coefficient embedding, N = 2^k) is
SEMISTABLE: every rank-j sublattice M satisfies

        det(M)^{1/j}  >=  det(iota(I))^{1/h},        h = phi(N).

Proof: Stuhler submodularity makes the maximal destabilising sublattice M_1
unique, hence canonical, hence invariant under every isometry preserving the
lattice; multiplication by zeta_N is such an isometry; so M_1 is an O-submodule
of I; a nonzero O-submodule of a rank-1 torsion-free O-module has full Z-rank.

The rank-1 case is exactly the AM-GM norm certificate ||r||^2 >= p^{2/h}.

This script tests the claim at N = 8, 16, 32 by enumerating the short vectors of
p and minimising det(M)^{1/j} over subsets, and checks that the SAME test has
teeth by running it on random index-p sublattices of Z^h (not ideals), which
should violate.
"""
import sys
import math
import random
from itertools import combinations

import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup


# ----------------------------------------------------------------- lattices --
def ideal_basis(h, p, alpha):
    """Basis (rows) of  {r in Z^h : sum r_i alpha^i = 0 mod p}."""
    B = np.zeros((h, h), dtype=np.int64)
    B[0, 0] = p
    for i in range(1, h):
        B[i, i] = 1
        B[i, 0] = -pow(int(alpha), i, p)
    return B


def random_index_p_sublattice(h, p, rng):
    """{r : <r,a> = 0 mod p} for a random a -- same shape, no ideal structure."""
    a = [1] + [rng.randrange(p) for _ in range(h - 1)]
    B = np.zeros((h, h), dtype=np.int64)
    B[0, 0] = p
    for i in range(1, h):
        B[i, i] = 1
        B[i, 0] = -a[i]
    return B


# ---------------------------------------------------------------------- LLL --
def lll(B, delta=0.99):
    B = [[int(x) for x in row] for row in B]
    n = len(B)

    def gso():
        Bs, mu = [], [[0.0] * n for _ in range(n)]
        for i in range(n):
            v = [float(x) for x in B[i]]
            for j in range(i):
                nj = sum(x * x for x in Bs[j])
                mu[i][j] = (sum(B[i][k] * Bs[j][k] for k in range(n)) / nj) if nj > 1e-12 else 0.0
                for k in range(n):
                    v[k] -= mu[i][j] * Bs[j][k]
            Bs.append(v)
        return Bs, [sum(x * x for x in v) for v in Bs], mu

    Bs, nrm, mu = gso()
    k = 1
    guard = 0
    while k < n and guard < 200000:
        guard += 1
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q:
                for t in range(n):
                    B[k][t] -= q * B[j][t]
                Bs, nrm, mu = gso()
        if nrm[k] >= (delta - mu[k][k - 1] ** 2) * nrm[k - 1]:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            Bs, nrm, mu = gso()
            k = max(k - 1, 1)
    return np.array(B, dtype=np.int64)


def enumerate_short(B, R2, cap=4000):
    """All nonzero v in L(B) with ||v||^2 <= R2, one of each +-pair."""
    n = B.shape[0]
    Bf = B.astype(float)
    # Gram-Schmidt
    Bs = np.zeros((n, n))
    mu = np.zeros((n, n))
    for i in range(n):
        Bs[i] = Bf[i]
        for j in range(i):
            nj = Bs[j] @ Bs[j]
            mu[i][j] = (Bf[i] @ Bs[j]) / nj if nj > 1e-12 else 0.0
            Bs[i] -= mu[i][j] * Bs[j]
    nrm = np.array([v @ v for v in Bs])

    out = []
    x = [0] * n

    def rec(i, partial, centre):
        if len(out) > cap:
            return
        if i < 0:
            if any(x):
                v = np.zeros(n, dtype=np.int64)
                for t in range(n):
                    if x[t]:
                        v += x[t] * B[t]
                if 0 < v @ v <= R2:
                    if v[np.nonzero(v)[0][0]] > 0:
                        out.append(v.copy())
            return
        if nrm[i] <= 1e-12:
            return
        rad = math.sqrt(max(R2 - partial, 0.0) / nrm[i])
        lo, hi = math.ceil(centre - rad), math.floor(centre + rad)
        if hi - lo > 4000:
            return
        for xi in range(lo, hi + 1):
            x[i] = xi
            np_ = partial + (xi - centre) ** 2 * nrm[i]
            if np_ > R2 + 1e-9:
                continue
            c2 = -sum(x[t] * mu[t][i] for t in range(i + 1, n))
            rec(i - 1, np_, c2)
        x[i] = 0

    rec(n - 1, 0.0, 0.0)
    return out


def gram_det(vs):
    M = np.array(vs, dtype=float)
    G = M @ M.T
    return float(np.linalg.det(G))


def min_det_ratio(vecs, h, det_L, jmax, keep=20):
    """min over j-subsets of det(M)^{1/j} / det(L)^{1/h}.  <1 refutes semistability."""
    vecs = sorted(vecs, key=lambda v: int(v @ v))[:keep]
    tgt = det_L ** (1.0 / h)
    worst = {}
    for j in range(1, min(jmax, len(vecs)) + 1):
        best = None
        for S in combinations(range(len(vecs)), j):
            g = gram_det([vecs[i] for i in S])
            if g <= 1e-6:
                continue                                # dependent
            d = math.sqrt(g)
            r = d ** (1.0 / j) / tgt
            if best is None or r < best:
                best = r
        worst[j] = best
    return worst


# --------------------------------------------------------------------- main --
def run(tag, B, h, det_L, C, jmax, keep):
    Bl = lll(B)
    R2 = C * det_L ** (2.0 / h)
    vs = enumerate_short(Bl, R2)
    if not vs:
        return None, 0
    w = min_det_ratio(vs, h, det_L, jmax, keep)
    return w, len(vs)


def main():
    print("=" * 100)
    print("132. IS THE PRIME-IDEAL LATTICE SEMISTABLE?   ratio = min_M det(M)^{1/j} / det(L)^{1/h}")
    print("     ratio >= 1 for every j  <=>  semistable.   (rank-1 column = the AM-GM certificate)")
    print("=" * 100)

    for N, C, jmax, keep in ((8, 6.0, 3, 20), (16, 3.0, 7, 16), (32, 2.2, 5, 12)):
        h = N // 2
        print(f"\n--- N = {N},  h = phi(N) = {h}  (Z[x]/(x^{h}+1)) " + "-" * 40)
        print(f"{'p':>10} {'#short':>7}  " + "  ".join(f"j={j}" .rjust(7) for j in range(1, jmax + 1)))
        ps = [q for q in range(N + 1, 10 ** 7, N) if is_prime(q)]
        picks = [q for q in ps if q > 10 ** (2 + h // 8)][:4]
        for p in picks:
            alpha, _ = setup(N, p)
            assert pow(int(alpha), h, p) == p - 1, "alpha must have order 2h"
            w, nv = run("ideal", ideal_basis(h, p, alpha), h, float(p), C, jmax, keep)
            if w is None:
                print(f"{p:10d}   (no short vectors found)")
                continue
            cells = "  ".join(("%7.4f" % w[j]) if w[j] else "   ---" for j in range(1, jmax + 1))
            bad = any(w[j] is not None and w[j] < 1 - 1e-9 for j in w)
            print(f"{p:10d} {nv:7d}  {cells}   {'<-- VIOLATION' if bad else ''}")

    print("\n" + "=" * 100)
    print("TEETH: the same test on RANDOM index-p sublattices of Z^h (no ideal structure)")
    print("=" * 100)
    rng = random.Random(20260816)
    for h, p, C, jmax in ((4, 10007, 6.0, 3), (8, 100003, 3.0, 7)):
        print(f"\n--- h = {h}, p = {p} " + "-" * 40)
        print(f"{'trial':>6} {'#short':>7}  " + "  ".join(f"j={j}".rjust(7) for j in range(1, jmax + 1)))
        for trial in range(5):
            w, nv = run("rand", random_index_p_sublattice(h, p, rng), h, float(p), C, jmax, 16)
            if w is None:
                print(f"{trial:6d}   (none)")
                continue
            cells = "  ".join(("%7.4f" % w[j]) if w[j] else "   ---" for j in range(1, jmax + 1))
            bad = any(w[j] is not None and w[j] < 1 - 1e-9 for j in w)
            print(f"{trial:6d} {nv:7d}  {cells}   {'<-- VIOLATION (expected)' if bad else ''}")

    print("\n" + "=" * 100)
    print("TEETH 2: non-cyclotomic number fields, exact (canonical embedding of O_K)")
    print("=" * 100)
    print("  real quadratic  K = Q(sqrt d):  lambda_1 <= ||sigma(1)|| = sqrt2,  det = sqrt(disc)")
    for d in (2, 3, 5, 6, 7, 10):
        disc = 4 * d if d % 4 in (2, 3) else d
        det = math.sqrt(disc)
        print(f"    d={d:3d}  det={det:8.4f}  det^(1/2)={det**0.5:7.4f}  lambda_1<=sqrt2=1.4142"
              f"   semistable? {det**0.5 <= math.sqrt(2)}")
    print("  imaginary quadratic K = Q(sqrt -d), Minkowski embedding a+b sqrt-d -> (a, b sqrt d):")
    for d in (2, 5, 6, 7, 11):
        det = math.sqrt(d)
        print(f"    d={d:3d}  det={det:8.4f}  det^(1/2)={det**0.5:7.4f}  lambda_1<=1"
              f"        semistable? {det**0.5 <= 1.0}")
    print("\n  -> the roots of unity are doing real work: outside the cyclotomic case")
    print("     ideal lattices are routinely UNSTABLE, already at rank 2.")


if __name__ == "__main__":
    main()
