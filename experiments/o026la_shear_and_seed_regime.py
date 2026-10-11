"""o026la -- an antipodal pair is a perpendicular shear of the fold plane, a quarter-turn pair is a near-shear, the square class is the
second-order regime of a seed at the shallowest Pell tie, and the square-class rule at level 128 (mod + fold plane note
MOD_FOLD_PLANE_20261011.md, section M3).

Conventions of o026gi / o026ks / o026kv.  h = 2 - eta^2 (the hole factor of a point), N(q) = q sigma(q), G- = q~2 sigma(q1) - sigma(q~2) q1.

Claims.
  (1) [P] An antipodal pair is a perpendicular shear.  The pair's Pell factor (Y - eta)(Y + eta) = Y^2 - eta^2 = h mod (Y^2 - 2) is a scalar,
          and e1, e2, e3 change by 0, -eta^2, -eta^2 e1, so exactly
              q1(x, -x, r) = h q1(r),   q~2(x, -x, r) = h (q~2(r) + h q1(r)),   sigma(h) = -h,
          hence G(x, -x, r) = -h^2 G(r) (section 116) and G-(x, -x, r) = -h^2 (G-(r) + 2h N(q1(r))).  Since sigma h = -h the shear direction
          h q1 is perpendicular to q1 (<q1, h q1> = 0): the inner product (certificate) does not move, the cross product (anti-certificate)
          moves by the hole norm.  Two antipodal pairs on three points: G = 0 and G- != 0, the exact zero is a vector on the odd axis.
          Checked exactly at level 64.
  (2) [P] A quarter-turn pair is a near-shear.  (Y - eta)(Y - eta(+-ix)) = (2 + -i eta xi) - (eta +- i xi) Y mod (Y^2 - 2), and
          eta +- i xi = (1 +- i)(x -+ i/x) has depth n/2 + 2 while the scalar part has depth 4 (as h does): an antipodal-type scalar plus a
          Y-term of relative depth n/2 - 2.  Checked at levels 64 and 128 on all chiral x.
  (3) [T] The seed regime (scratch seedexp.py: 2-D Laurent expansion of G(a, -a u, b, -b w, r) by the DFT over u, w in mu_16, Hasse expansion
          at the exact zero u = w = 1; 40 seeds at level 64).  The zeroth order vanishes.  In the square class the two first-order terms
          tie and cancel down to (or below) the second-order depth: [113, 97, 81, 9, 25, 57, 53] has first orders (196, 196), second order 212,
          v(G) = 212.  The same regime occurs off the square class: [53, 5, 13, 121, 33, 25, 1] has (180, 180), 204, v(G) = 204 and excT = 28.
          What separates them is the Pell tie w = v(G) - n - excT: 80 against 112.  The square class is the second-order regime at the
          shallowest Pell tie.  A first-order-led seed: [41, 73, 25, 61, 1, 5, 97], v(G) = 172 = its first order.
  (4) [T] Level 128 (scratch two128v.py: 500 two-pair sets without octagon, pair offsets of v2 = 3, 4): at the minimal tie offset -60 = -(n/2 - 4)
          pairs offset by v2 = 4 = log2(n/8) are square in 9 of 9 (excT 124, 140, 148), v2 = 3 splits between 108 = n - 20 (7) and the square
          class (132, 140; 4), and (section M2) v2 = 2 sits at n - 12.  The largest excT, 148 = n + 20, equals the level-64 maximum 84 = n + 20.
          Named rows re-checked here.
  (5) [T] At level 64 (lift 0, scratch census64.py) the largest floor excess of each family is attained in the square class: 48 (two pairs,
          no octagon; tied by one ramified row), 72 (octagon), 112 (the three-pair orbit).  Rows in o026kv.
Runtime: about 10 s.  The prize is not proved.
"""
import itertools
import sys
import time
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ks_hole_fold_plane import pell, tau  # noqa: E402
from o026kv_square_class_rule import data  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def claim1(C, x, r):
    n = C.n
    eta = C.add(C.mono(x), C.mono(-x))
    h = C.sub(C.scal(2, C.mono(0)), C.mul(eta, eta))
    ks = [x, x + n] + r
    q1, q2 = pell(C, ks)
    Q1, Q2 = pell(C, r)
    qt, Qt = C.add(q2, C.scal(len(ks) - 1, q1)), C.add(Q2, C.scal(len(r) - 1, Q1))
    assert q1 == C.mul(h, Q1) and qt == C.mul(h, C.add(Qt, C.mul(h, Q1))) and tau(C, h) == C.scal(-1, h), ("claim 1", x, r)
    Gm = C.sub(C.mul(qt, tau(C, q1)), C.mul(tau(C, qt), q1))
    Gmr = C.sub(C.mul(Qt, tau(C, Q1)), C.mul(tau(C, Qt), Q1))
    assert Gm == C.scal(-1, C.mul(C.mul(h, h), C.add(Gmr, C.scal(2, C.mul(h, C.mul(Q1, tau(C, Q1))))))), ("claim 1 G-", x, r)
    assert C.G(ks) == C.scal(-1, C.mul(C.mul(h, h), C.G(r))) if len(r) >= 5 else C.val(C.G(ks)) is None


def expansion(C, ks):
    n, N2 = C.n, 2 * C.n
    cs = [k % n for k in ks]
    (i1, j1), (i2, j2) = [(i, j) for i, j in itertools.combinations(range(7), 2) if (cs[j] - cs[i]) % n == n // 2]
    a, b = ks[i1], ks[i2]
    rest = [ks[t] for t in range(7) if t not in (i1, j1, i2, j2)]
    ua, ub, step = (ks[j1] - a - n) % N2, (ks[j2] - b - n) % N2, N2 // 16
    vals = {(p, q): C.G([a, (a + n + p * step) % N2, b, (b + n + q * step) % N2] + rest) for p in range(16) for q in range(16)}
    coef = {}
    for e in range(-4, 5):
        for f in range(-4, 5):
            s = [0] * n
            for (p, q), g in vals.items():
                s = C.add(s, C.mul(C.mono((-(e * p + f * q) * step) % N2), g))
            coef[(e, f)] = [c // 256 for c in s]
    U, W = C.sub(C.mono(ua), C.mono(0)), C.sub(C.mono(ub), C.mono(0))
    depth = {}
    for j in range(4):
        for k in range(4 - j):
            h = [0] * n
            for (e, f), c in coef.items():
                m = comb(e + 4, j) * comb(f + 4, k)
                if m:
                    h = C.add(h, C.scal(m, c))
            for _ in range(j):
                h = C.mul(h, U)
            for _ in range(k):
                h = C.mul(h, W)
            depth[(j, k)] = C.val(h)
    return depth


if __name__ == "__main__":
    t0 = time.time()
    C64, C128 = Cyc(64), Cyc(128)
    # (1) perpendicular shear
    for x, r in ((5, [1, 13, 41, 57, 85]), (9, [1, 17, 21, 33, 53]), (13, [5, 25, 45, 73, 117])):
        claim1(C64, x, r)
    claim1(C64, 5, [13, 77, 1, 33, 117])      # two antipodal pairs on three points: G = 0
    ks = [5, 69, 13, 77, 1, 33, 117]
    q1, q2 = pell(C64, ks)
    qt = C64.add(q2, C64.scal(6, q1))
    assert C64.val(C64.G(ks)) is None and C64.val(C64.sub(C64.mul(qt, tau(C64, q1)), C64.mul(tau(C64, qt), q1))) is not None
    print(f"(1) antipodal pair: q1 -> h q1, q~2 -> h(q~2 + h q1), sigma h = -h, G -> -h^2 G, G- -> -h^2(G- + 2h N(q1)); exact zero has G- != 0 [{time.time() - t0:.0f} s]")
    # (2) near-shear
    for C in (C64, C128):
        n = C.n
        for k in range(1, 2 * n, 4):
            x, xi = C.mono(k), C.mono(-k)
            eta, ixi = C.add(x, xi), C.mul(C.mono(n // 2), C.sub(x, xi))
            for s in (1, -1):
                c1 = C.add(eta, C.scal(s, ixi))
                c0 = C.add(C.scal(2, C.mono(0)), C.scal(s, C.mul(eta, ixi)))
                assert C.val(c1) == n // 2 + 2 and C.val(c0) == 4, (n, k, s)
    print(f"(2) quarter-turn pair: Y-term of depth n/2 + 2 over a scalar of depth 4 (levels 64, 128, both orientations) [{time.time() - t0:.0f} s]")
    # (3) the seed regime
    for ks, exp1, exp2, vG, excT in (([113, 97, 81, 9, 25, 57, 53], (196, 196), 212, 212, 68),
                                     ([53, 5, 13, 121, 33, 25, 1], (180, 180), 204, 204, 28),
                                     ([41, 73, 25, 61, 1, 5, 97], (188, 172), 196, 172, 28)):
        d = expansion(C64, ks)
        assert d[(0, 0)] is None and (d[(1, 0)], d[(0, 1)]) == exp1 and min(d[(2, 0)], d[(1, 1)], d[(0, 2)]) == exp2, (ks, d)
        assert C64.val(C64.G(ks)) == vG and data(C64, ks)[1] == excT, ks
    print(f"(3) seeds: square row first orders (196, 196) -> G at second order 212, Pell tie 80; non-square (180, 180) -> 204, tie 112; "
          f"first-order-led 172 [{time.time() - t0:.0f} s]")
    # (4) level 128
    def poff(ks):
        cs = [k % 128 for k in ks]
        prs = [p for p in itertools.combinations(cs, 2) if (p[1] - p[0]) % 128 == 64]
        return v2((prs[0][0] - prs[1][0]) % 64)
    for ks, off, ex in (([5, 69, 53, 117, 37, 61, 85], 4, 148), ([17, 209, 33, 97, 233, 65, 177], 4, 140), ([97, 33, 113, 49, 93, 81, 65], 4, 124),
                        ([45, 109, 101, 37, 13, 69, 21], 3, 108), ([109, 45, 37, 101, 77, 5, 57], 3, 132)):
        assert poff(ks) == off and data(C128, ks) == (-60, ex), (ks, poff(ks), data(C128, ks))
    print(f"(4) level 128 at offset -60: v2 = 4 -> 148 = n + 20, 140, 124 (square); v2 = 3 -> 108 = n - 20 or 132 [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
