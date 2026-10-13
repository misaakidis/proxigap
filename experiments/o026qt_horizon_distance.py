"""o026qt -- the horizon seen from the sampling point: the accident at level n is the 2-adic distance of the zeros on the horizon circle to
the sampling point beyond the circle's radius, Galois symmetry of the sampling lattice makes it one distance per orbit, it is read on the
Taylor polygon of the series at the sampling point, and (W*) upward is a bound on every Hasse derivative at the sampling point
(framework section 215).

Setting (section 200).  g_k(pi) = Psi((1 + pi)^k) in Z[[pi]], sampling point pi_n = zeta_2n - 1 with v_n(pi_n) = 1 in level units
(v_n(2) = n).  Weierstrass: g = P U with deg P = j0 (the carry-free order) and U a unit, so v_n(g(pi_n)) = sum over the j0 zeros alpha of
v_n(pi_n - alpha).  A zero inside the circle (v(alpha) > 1) counts 1, a zero beyond it (v(alpha) < 1) counts v(alpha), a zero on the
horizon (v(alpha) = 1) counts 1 + (v(pi_n - alpha) - 1).  Hence
        v_n(G) = tropical(n) + acc(n),   tropical(n) = min_j (n v2(c_j) + j),   acc(n) = sum over horizon zeros of (v(pi_n - alpha) - 1) >= 0.
The Taylor expansion H(sigma) = g(pi_n (1 + sigma)) = sum_i h_i sigma^i, h_i = D^(i)g(pi_n) pi_n^i (Hasse derivatives), has zeros
sigma = alpha/pi_n - 1 with v(sigma) = v(pi_n - alpha) - 1, so the negative-slope segments of its Newton polygon are exactly the horizon
zeros with residue 1 and their distances d = 1 + (-slope) to the sampling point.

Claims.
  (1) [P] identities: acc = v(G) - tropical = sum over the negative-slope segments of H of length x (-slope); the flat part of H's polygon
          sits at height tropical; v(h_j0) = j0 exactly.  [T] on the sixteen lift patterns of the last four points of the section 110 orbit
          (1, 5, 9, 17, 33, 37, 49) at 64, with M = 600 terms of the series (truncation error of valuation >= 600).
  (2) [T] Galois uniformity: on each of the four accident patterns the polygon of H has ONE negative segment, of length 64 = the whole horizon
          cluster, with slope -1/4, -1/4, -3/8, -1/2 (acc = 16, 16, 24, 32): every zero of the horizon orbit sits at the same distance
          5/4, 5/4, 11/8, 3/2 from the sampling point; the other twelve patterns have no negative segment (acc = 0).
  (3) [P] per orbit, acc_O = (|O|/n) (v_n(x_alpha^n + 1) - n) with x_alpha = 1 + alpha: the accident is the depth to which the virtual
          point x_alpha, folded down to level 1, approximates -1 beyond one turn; v(x_alpha^(2^t) + 1) = 2^t exactly for 2^t < n, so the
          virtual point and a real sampling point are indistinguishable before the last fold (no harness needed: (1 + alpha)^m + 1 =
          2 + alpha^m + ... with v(alpha^m) = m < n = v(2)).
  (4) [T] on all sixty-four edge choices of the orbit's three squares at 64: 0 <= acc <= L/2 where L is the length of the horizon segment of
          g's own polygon (L in {0, 64}); acc > 0 iff L > 0 (a horizon cluster of rise 1 always has residue 1); the maximum acc = 32 = L/2 is
          attained.  acc here is v(G) - tropical; the negative values of o026ob are the tropical losses, zeros beyond the circle.
  (5) [T] the Hasse form of (W*) upward: v(D^(i) g(pi_n)) >= v(G) - 3i/2 for every i >= 1 on the sixteen patterns, with equality at i = 64
          on the acc = 32 pattern; equivalently the first slope of H's polygon is >= -1/2.
  (6) [P] the accident on the mod-4 layer, without roots.  Let P_O in Z_2[T] be the minimal polynomial of a horizon orbit of size n (monic,
          P_O = T^n mod 2) and Psi_2n(T) = (1 + T)^n + 1 = T^n + 2(1 + T^(n/2)) mod 4 the sampling polynomial.  R = P_O - Psi_2n has degree
          < n, so acc_O = v_n(R(pi_n)) - n = min_(j<n) (n v2(r_j) + j) - n EXACTLY (distinct positions mod n, no ties).  Writing
          P_O = T^n + 2A(T) mod 4: acc_O = ord_T((A + 1 + T^(n/2)) mod 2) whenever that order is below n (else acc_O >= n); in particular
          acc_O <= n/2 unless A = 1 + T^(n/2) mod (2, T^(n/2 + 1)), i.e. unless the horizon factor imitates the sampling polynomial modulo 4 up to the half turn.  Multiplying
          the slope factors modulo 4, the halved mod-4 layer of g divided by its mod-2 unit, Q = g_1 / U_0 mod (2, T^j0), is the sum of the
          factors' A_i shifted to T^(j0 - L_i), so the accident is read on the series itself.  [T] on the sixteen patterns: ord Q = 132 on all
          (= j0 - 32 on the plain patterns from the 96-zero cluster at level 32, = j0 - 64 on the accident patterns from the horizon orbit's
          odd constant term, = j0 - L on the loss patterns with L = 80, 88, 96 the cluster beyond the circle, section 210's first-turn
          position j1* = j0 - L); and Q T^(n - j0) = 1 + T^acc + ... on the acc = 16, 24 patterns, = 1 + T^60 + ... on the acc = 32 pattern
          (no odd coefficient below the half turn and an even one at it, the saturated case).  On the accident and the loss patterns the
          level-32 cluster has 64 zeros against 96 on the plain ones: the lift moves 32 zeros from the fold's circle to the horizon or beyond it.
Runtime: about 5 min.
"""
import itertools
import sys
import time
from fractions import Fraction
from math import comb

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026nl_one_power_series import formula, polygon, series, true_depth  # noqa: E402


def lower_hull(pts):
    hull = []
    for p in pts:
        while len(hull) >= 2 and (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) >= (p[1] - hull[-2][1]) * (hull[-1][0] - hull[-2][0]):
            hull.pop()
        hull.append(p)
    return [(x2 - x1, Fraction(y2 - y1, x2 - x1)) for (x1, y1), (x2, y2) in zip(hull, hull[1:])]


def taylor(ks, n, M=600):
    """Newton polygon of H(sigma) = g(pi_n (1 + sigma)) for i <= j0 + 2, in level units."""
    c = series(ks, M)
    jmin, j0, segs = polygon(c)
    C = Cyc(n)
    pi = C.sub(C.mono(1), C.mono(0))
    PW = [C.mono(0)]
    for _ in range(1, M):
        PW.append(C.mul(pi, PW[-1]))
    PW = np.array(PW, dtype=object)
    pts = []
    for i in range(j0 + 3):
        w = np.array([c[j] * comb(j, i) for j in range(M)], dtype=object)
        v = C.val(list(w.dot(PW)))
        assert v is not None
        pts.append((i, v))
    vG = pts[0][1]
    neg = [(L, -s) for L, s in lower_hull(pts) if s < 0]
    hasse = max(Fraction(vG - v, i) for i, v in pts[1:])
    trop, tie = formula(n, jmin, segs)
    L = sum(Lg for Lg, s in segs if s and n * s == 1)
    return dict(vG=vG, j0=j0, trop=trop, L=L, neg=neg, hasse=hasse, v_j0=pts[j0][1], pts=pts, c=c, segs=segs)


def clmul(a, b, m):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r & ((1 << m) - 1)


def inv_f2(u, deg):
    x, m = 1, 1
    while m < deg:
        m *= 2
        x = clmul(u, clmul(x, x, m), m)
    return x & ((1 << deg) - 1)


def ord_t(p):
    return (p & -p).bit_length() - 1 if p else None


def mod4_reading(c, j0, n):
    """ord Q and the order of Q T^(n - j0) - 1, with Q = g_1 / U_0 mod (2, T^j0)."""
    M = len(c)
    g0 = sum((c[j] & 1) << j for j in range(M))
    g1 = sum(((c[j] >> 1) & 1) << j for j in range(M))
    Q = clmul(g1, inv_f2(g0 >> j0, j0), j0)
    rel = Q ^ (1 << (j0 - n))
    return ord_t(Q), ord_t(rel) - (j0 - n)


def claims_1_2_5(n=64):
    base = [1, 5, 9, 17, 33, 37, 49]
    out = {}
    for lifts in itertools.product((0, 1), repeat=4):
        ks = base[:3] + [k + n * b for k, b in zip(base[3:], lifts)]
        r = taylor(ks, n)
        acc = r['vG'] - r['trop']
        oq, first = mod4_reading(r['c'], r['j0'], n)
        assert oq == 132, (ks, oq)
        L32 = sum(Lg for Lg, s in r['segs'] if s and n * s == 2)
        if acc in (16, 24):
            assert first == acc and L32 == 64, (ks, first, L32)
        elif acc == 32:
            assert first == 60 and L32 == 64, (ks, first, L32)
        elif r['L'] == 0 and r['j0'] == 164:
            assert first == 0 and L32 == 96, (ks, first, L32)
        else:
            assert first == n - r['j0'] + 132 < 0 and L32 == 64, (ks, first, L32)
        assert r['vG'] == true_depth(n, ks), (ks, r['vG'])
        assert r['v_j0'] == r['j0'], (ks, r['v_j0'], r['j0'])
        assert sum(L * d for L, d in r['neg']) == acc, (ks, r['neg'], acc)
        assert min(v for i, v in r['pts']) == r['trop'] or acc == 0, (ks, r['trop'])
        assert r['hasse'] <= Fraction(1, 2), (ks, r['hasse'])
        if acc:
            assert r['L'] == 64 and r['neg'] == [(64, Fraction(acc, 64))], (ks, r['neg'])
        else:
            assert r['neg'] == [] and r['L'] == 0, (ks, r['neg'], r['L'])
        out[lifts] = (acc, r['neg'], r['hasse'], oq, first)
    accs = sorted(v[0] for v in out.values())
    assert accs == [0] * 12 + [16, 16, 24, 32], accs
    assert max(v[2] for v in out.values()) == Fraction(1, 2)
    return out


def claim_4(n=64):
    base = [1, 5, 9, 17, 33, 37, 49]
    paired, rest = [1, 5, 17, 33, 37, 49], [9]
    hist = {}
    for bits in itertools.product((0, 1), repeat=6):
        ks = sorted(rest + [p + n * b for p, b in zip(paired, bits)])
        jmin, j0, segs = polygon(series(ks, 360))
        trop, tie = formula(n, jmin, segs)
        t = true_depth(n, ks)
        L = sum(Lg for Lg, s in segs if s and n * s == 1)
        acc = t - trop
        assert 0 <= acc <= Fraction(L, 2), (ks, acc, L)
        assert (acc > 0) == (L > 0) == tie, (ks, acc, L, tie)
        hist[(acc, L)] = hist.get((acc, L), 0) + 1
    assert hist == {(0, 0): 48, (16, 64): 8, (24, 64): 4, (32, 64): 4}, hist
    return hist


if __name__ == "__main__":
    t0 = time.time()
    out = claims_1_2_5()
    print("(1)(2)(5)(6) sixteen lift patterns at 64: acc, negative segments (length, distance beyond the circle), first slope of H, ord Q, order of Q T^(n-j0) - 1:")
    for k, v in out.items():
        print("   ", k, v[0], [(L, str(d)) for L, d in v[1]], str(v[2]), v[3], v[4])
    print("(4) sixty-four edge choices at 64, (acc, L) histogram:", claim_4())
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
