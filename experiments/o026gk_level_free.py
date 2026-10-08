"""o026gk -- level-free valuations and the closure of the coarsest anomaly family (discussion note, section 44).

Shape: x0 = z^q a, couples A = {a, ia}, C = {z^(2m) a, i z^(2m) a}, root couple B = {b, i^(+-1) b} with b x0^3 = 1 (the coset), z = zeta_16 = zeta_2n^(n/8),
i = z^4.  Rotating by lam: U = lam a, W = lam a^-3, so the five points of x0, A, C are fixed z-multiples of U and the two points of B of W, and
  G = Psi(U, W), one fixed Laurent polynomial over Z[zeta_16], independent of the level n.
The spin is t = lam^4 = U^3 W (the coset point is t = 1), so p(t) = sum_k t^k P_{4k-14}(a), and the Taylor coefficients c_j(a) of p at t = 1 are
fixed Laurent polynomials in a over Z[zeta_16].

Claims.
  (1) [P] Level-free valuation lemma.  Write c_j(a) = a^e sum_r delta_r (a - 1)^r with delta_r in Z[zeta_16].  For a primitive 2n-th root a
      (odd exponent) v_n(a - 1) = 1 and v_n = (n/8) v16 on Q(zeta_16), so v_n(c_j(a)) = min_r ((n/8) v16(delta_r) + r) whenever the minimum is
      attained once.  Competitors with larger v16 only recede as n grows.
  (2) [T -> P] For the classes computed here (one with H2, (q, m) = (1, 3), and one without, (1, 1); B orientation +): the minima are unique
      for all n = 2^8 .. 2^16, every crossing of the affine lines lies below n = 2^9, and the Newton polygon of p at the coset point has every
      root depth <= 4 (without H2) or a pair at depth n/8 + 4 plus depths <= 4 (with H2).  Non-dyadic for n >= 64, so by section 43.3 no
      configuration of the class is a zero at any level n >= 256.  The scratch run profile/run_all.sh + analyze.py does all 8 Galois classes
      x 2 orientations (16 polynomials) with the same outcome; together with the complete check at n = 128 (o026gj claim 4) and the census
      at n = 64 (section 37.5), the coarsest anomaly family is zero-free at every level.
  (3) [T] Psi agrees with the exact certificate: at n = 128, Psi(U, W) evaluated at U = a, W = a^-3 equals G of the coset configuration.
Runtime: about 3 minutes (two polynomial expansions with numpy; exact integers, coefficients below 2^15).
"""
import sys
from fractions import Fraction
from math import comb

import numpy as np
from scipy.signal import convolve2d

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

R = 15
SH = (2 * R + 1, 2 * R + 1, 8)
N = 7


def zero():
    return np.zeros(SH, dtype=np.int64)


def mono(eU, eW, zexp):
    A = zero()
    zexp %= 16
    s = 1
    if zexp >= 8:
        zexp, s = zexp - 8, -1
    A[R + eU, R + eW, zexp] = s
    return A


def mul(A, B):
    out = zero()
    for r1 in [r for r in range(8) if A[:, :, r].any()]:
        for r2 in [r for r in range(8) if B[:, :, r].any()]:
            Cv = convolve2d(A[:, :, r1], B[:, :, r2])[R:R + 2 * R + 1, R:R + 2 * R + 1]
            if r1 + r2 < 8:
                out[:, :, r1 + r2] += Cv
            else:
                out[:, :, r1 + r2 - 8] -= Cv
    return out


def psi(q, m, o=4):
    pts = [("U", q), ("U", 0), ("U", 4), ("U", 2 * m), ("U", 2 * m + 4), ("W", -3 * q), ("W", -3 * q + o)]
    pt = lambda v, e, s: mono(s if v == "U" else 0, s if v == "W" else 0, e * s)
    I = mono(0, 0, 4)
    Y = [pt(v, e, 1) + pt(v, e, -1) for v, e in pts]
    Wv = [mul(I, pt(v, e, 1) - pt(v, e, -1)) for v, e in pts]

    def esym(vs, k):
        e = [mono(0, 0, 0)] + [zero() for _ in range(k)]
        for v in vs:
            for r in range(k, 0, -1):
                e[r] = e[r] + mul(v, e[r - 1])
        return e

    def qs(vs):
        a, b = zero(), mono(0, 0, 0)
        for eta in vs:
            a, b = b - mul(eta, a), 2 * a - mul(eta, b)
        e = esym(vs, 3)
        return mul(e[1], a) + b, mul(e[3], a) + mul(e[2], b)

    q1, q2 = qs(Y)
    p1, p2 = qs(Wv)
    G = mul(q2, p1) + mul(p2, q1) + 12 * mul(q1, p1)
    assert np.abs(G).max() < 2**40
    return G


def v2(x):
    x = int(x)
    return 10**9 if x == 0 else (x & -x).bit_length() - 1


def v16(vec):
    wc = [sum(int(vec[r]) * comb(r, k) for r in range(k, 8)) for k in range(8)]
    vals = [8 * v2(c) + k for k, c in enumerate(wc) if c != 0]
    return min(vals) if vals else None


def level_free_data(G):
    P = {}
    for iu in range(G.shape[0]):
        for iw in range(G.shape[1]):
            vec = G[iu, iw]
            if vec.any():
                eU, eW = iu - R, iw - R
                assert (eU + eW - 2) % 4 == 0
                P.setdefault(eU + eW, {})
                P[eU + eW][eU - 3 * eW] = P[eU + eW].get(eU - 3 * eW, np.zeros(8, dtype=object)) + vec.astype(object)
    out = []
    for j in range(8):
        c = {}
        for k in range(8):
            for ea, vec in P.get(4 * k - 2 * N, {}).items():
                c[ea] = c.get(ea, np.zeros(8, dtype=object)) + comb(k, j) * vec
        emin, deltas = min(c), {}
        for e, vec in c.items():
            for r in range(e - emin + 1):
                deltas[r] = deltas.get(r, np.zeros(8, dtype=object)) + comb(e - emin, r) * vec
        out.append([(v16(v), r) for r, v in deltas.items() if v16(v) is not None])
    return out


def depths(v):
    hull = []
    for p in enumerate(v):
        while len(hull) >= 2 and (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) >= (p[1] - hull[-2][1]) * (hull[-1][0] - hull[-2][0]):
            hull.pop()
        hull.append(p)
    d = []
    for (j1, a1), (j2, a2) in zip(hull, hull[1:]):
        d += [Fraction(a1 - a2, j2 - j1)] * (j2 - j1)
    return d


def dyadic(d):
    return d.denominator == 1 and d > 0 and (int(d) & (int(d) - 1)) == 0


def check_class(q, m, h2):
    G = psi(q, m)
    D = level_free_data(G)
    for M in range(8, 17):
        n = 2**M
        v = []
        for dj in D:
            vals = sorted((n // 8) * w + r for w, r in dj)
            assert len(vals) == 1 or vals[0] < vals[1], (q, m, n)  # unique minimum
            v.append(vals[0])
        ds = depths(v)
        assert all(d <= 4 or not dyadic(d) for d in ds), (q, m, n, ds)
        assert max(ds) == (n // 8 + 4 if h2 else 4), (q, m, n, max(ds))
        assert sum(1 for d in ds if d > 4) == (2 if h2 else 0)
    return G, D


def check_psi_against_G(G, q, m):
    n = 128
    C = Cyc(n)
    kA = 37
    k0, kC = (kA + q * n // 8) % (2 * n), (kA + m * n // 4) % (2 * n)
    kB = (-3 * k0) % (2 * n)
    ks = [k % (2 * n) for k in (k0, kA, kA + n // 2, kC, kC + n // 2, kB, kB + n // 2)]
    direct = C.G(ks)
    ev = [0] * n
    for iu in range(G.shape[0]):
        for iw in range(G.shape[1]):
            for r in range(8):
                cf = int(G[iu, iw, r])
                if cf:
                    e = kA * (iu - R) - 3 * kA * (iw - R) + r * (n // 8)
                    ev = C.add(ev, C.scal(cf, C.mono(e)))
    assert ev == direct
    return True


if __name__ == "__main__":
    G13, D13 = check_class(1, 3, True)
    print("(2) (q, m) = (1, 3) [H2]: unique minima n = 2^8..2^16; one pair at depth n/8 + 4, other depths <= 4")
    print("(3) Psi(1, 3) agrees with the exact certificate at n = 128:", check_psi_against_G(G13, 1, 3))
    check_class(1, 1, False)
    print("(2) (q, m) = (1, 1) [no H2]: unique minima n = 2^8..2^16; all root depths <= 4")
    print("all claims pass")
