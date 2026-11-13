#!/usr/bin/env python3
"""Audit for section 12 of notes/DYADIC_QUADRATURE_RIGIDITY_20261113.md.

Refutation of the positive quadrature conjecture (BC section 33.4, DQ
section 4) at N = 64, on a set whose middle coefficient is provably nonzero.

T is the sixth complete section drawn with seed 7 at N = 64 (one point of
each antipodal pair, fair coins, rejecting sets inside an open half circle):
    T = (0,1,5,6,7,10,11,12,13,14,15,17,23,24,26,27,28,34,35,36,40,41,
         48,50,51,52,53,54,57,61,62,63).
n = 32, middle index j = 16, K = 16.

Claims asserted:

  1. e_16(T) != 0 exactly (integer vector in Z[zeta_64]).  This is also a
     theorem: complete sections have v(e_j) = d - 2^(v_2(j)) (BC section 4).
  2. For every odd dilation a (all 32 Galois conjugates), with
     G(phi) = prod sin((phi - theta_t)/2) and sigma the sign of its mean,
     there is a real trigonometric polynomial q of degree 16 with mean -1
     and q > 0 on the closed set S = {sigma G >= 0}.  Hence no positive
     measure carried by S integrates every trigonometric polynomial of
     degree <= 16 exactly (integrate q), and the positive quadrature
     criterion cannot certify e_16(T) at any conjugate.
     q is found by linear programming on 4096 points; positivity on S is
     then VERIFIED on each arc of S by sampling 4001 points and subtracting
     the Bernstein bound K * (sum of |coefficients|) * h / 2.  The smallest
     verified lower bound over the 32 conjugates is above 6.
  3. Conjugates a and 64 - a give the same margin (complex conjugation).
  4. The two-place dichotomy fails at N = 32.  For each of the three
     pair-free sets of size 14 below and j = 7 (the middle):
     e_7 != 0 exactly; the 2-adic valuation v_(1-zeta)(e_7) is 22, 24, 24,
     at least d = 16, so the first 2-adic digit vanishes (the class set is
     in the carry regime); and every one of the 16 conjugates has a
     verified dual polynomial (degree 7, mean -1, positive on S).  Neither
     the first 2-adic digit nor positive quadrature certifies these
     coefficients.  They were found among 200 seeded carry-regime instances
     at N = 32, of which positive quadrature certified 196 (scratch run).

Scratch runs quoted in the note (by the LP of BC 33 on grids 2048, and for
this section also 4096 and 8192): six seeded complete sections at N = 64 have
2, 12, 6, 8, 12 and 0 certified conjugates out of 32; at N = 32 they have
10, 4, 4, 2, 8, 4 out of 16.

Runtime: about ten seconds.  Requires numpy and scipy.
"""
import math
import sys

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import binary_carry_coincidence_audit as base  # noqa: E402

N, K = 64, 16
T = (0, 1, 5, 6, 7, 10, 11, 12, 13, 14, 15, 17, 23, 24, 26, 27, 28, 34, 35,
     36, 40, 41, 48, 50, 51, 52, 53, 54, 57, 61, 62, 63)
KS = np.arange(1, K + 1)


CARRY_SETS = (
    (0, 1, 2, 3, 4, 6, 10, 21, 24, 25, 27, 28, 29, 30),
    (1, 2, 3, 4, 7, 9, 10, 12, 14, 15, 16, 22, 24, 27),
    (1, 3, 11, 12, 15, 16, 18, 20, 22, 23, 24, 25, 26, 30),
)


def valuation(x):
    """v_(1-zeta) of a nonzero element of Z[t]/(t^d+1), exactly."""
    d, v = len(x), 0
    x = list(x)
    while True:
        two_y0 = x[0] - sum(x[1:])
        if two_y0 % 2:
            return v
        y = [two_y0 // 2]
        for i in range(1, d):
            y.append(y[-1] + x[i])
        x, v = y, v + 1


def G_of(theta, phi):
    return np.prod(np.sin((phi[:, None] - theta[None, :]) / 2), axis=1)


def dual(theta, sg, grid=4096, K=K):
    KS = np.arange(1, K + 1)
    phi = np.arange(grid) * 2 * math.pi / grid
    idx = np.where(sg * G_of(theta, phi) >= -1e-15)[0]
    p = phi[idx]
    M = np.hstack([np.cos(np.outer(p, KS)), np.sin(np.outer(p, KS))])
    A_ub = np.hstack([-M, np.ones((len(idx), 1))])
    c = np.zeros(2 * K + 1)
    c[-1] = -1
    r = linprog(c, A_ub=A_ub, b_ub=-np.ones(len(idx)),
                bounds=[(-50, 50)] * (2 * K) + [(None, None)], method="highs")
    assert r.status == 0
    return r.x[:K], r.x[K:2 * K]


def verified_lower_bound(theta, sg, a, b, m=4000):
    K = len(a)
    KS = np.arange(1, K + 1)
    pts = np.sort(np.mod(theta, 2 * math.pi))
    lip = K * (np.abs(a).sum() + np.abs(b).sum())
    worst = np.inf
    for i in range(len(pts)):
        lo = pts[i]
        hi = pts[(i + 1) % len(pts)] + (2 * math.pi if i == len(pts) - 1 else 0)
        if sg * G_of(theta, np.array([(lo + hi) / 2]))[0] <= 0:
            continue
        x = np.linspace(lo, hi, m + 1)
        q = -1 + np.cos(np.outer(x, KS)) @ a + np.sin(np.outer(x, KS)) @ b
        worst = min(worst, q.min() - lip * (hi - lo) / m / 2)
    return worst


def main():
    assert len(T) == 32 and len({t % 32 for t in T}) == 32
    assert not base.in_semicircle(N, list(T))
    e = base.esym(N, list(T), K)
    assert any(e[K])
    print("1. e_16(T) != 0 in Z[zeta_64] (and by the complete-section law)")

    margins = {}
    fine = (np.arange(8192) + 0.5) * 2 * math.pi / 8192
    for a in range(1, N, 2):
        theta = np.array(sorted((a * t) % N for t in T)) * 2 * math.pi / N
        sg = 1 if G_of(theta, fine).mean() > 0 else -1
        ca, cb = dual(theta, sg)
        lb = verified_lower_bound(theta, sg, ca, cb)
        assert lb > 0, (a, lb)
        margins[a] = lb
    assert min(margins.values()) > 6
    print(f"2. all 32 conjugates: q of degree 16, mean -1, q >= "
          f"{min(margins.values()):.3f} on S (verified); no positive "
          f"quadrature certificate exists at any conjugate")
    for a in range(1, 32, 2):
        assert abs(margins[a] - margins[N - a]) < 1e-6
    print("3. margins agree for a and 64 - a")

    fine = (np.arange(8192) + 0.5) * 2 * math.pi / 8192
    for T32 in CARRY_SETS:
        assert len({t % 16 for t in T32}) == 14
        e = base.esym(32, list(T32), 7)[7]
        assert any(e)
        v = valuation(e)
        assert v >= 16, v
        worst = np.inf
        for a in range(1, 32, 2):
            theta = np.array(sorted((a * t) % 32 for t in T32)) * 2 * math.pi / 32
            sg = 1 if G_of(theta, fine).mean() > 0 else -1
            ca, cb = dual(theta, sg, K=7)
            worst = min(worst, verified_lower_bound(theta, sg, ca, cb))
        assert worst > 0, (T32, worst)
        print(f"4. N=32 {T32}: e_7 != 0, valuation {v} >= d = 16, verified "
              f"dual at all 16 conjugates (min margin {worst:.3f})")
    print("PASS")


if __name__ == "__main__":
    main()
