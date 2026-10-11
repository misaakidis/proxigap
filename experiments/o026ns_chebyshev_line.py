"""o026ns -- the certificate on the Chebyshev line: along its ray a configuration is one integer polynomial in c = t^4 + t^(-4), the
collapse factors are proved, the depth at every level is the valuation of that polynomial at the backward orbit of the fixed point of
the fold c -> c^2 - 2, and conjecture H of section 202 is retracted (framework section 205).

Setting.  Psi_k(t) = Psi(t^(k_1), ..., t^(k_N)) in Z[t^(+-1)] for a chiral exponent vector k; its exponents are = 2 mod 4 and Psi_k(1/t) =
-Psi_k(t), so Psi_k(t) = (t^2 - t^(-2)) P_k(c) with P_k in Z[c], c = t^4 + t^(-4).  At level n the point is t = zeta_(2n), c_n = 2 cos(4 pi/n), a
uniformiser of Q(zeta_(n/2))^+ with v(c_n) = 8 in the own units of level n; the fold x -> x^2 is c -> c^2 - 2 and sends c_n to c_(n/2).

Claims.
  (1) [P] collapse at t = 1: the sine Pell coordinates are O(y^3) (every term of q1^-, q2^- has degree >= 3 in the letters y = x - 1/x), so
          Psi_k vanishes to order >= 3 at t = 1 along every ray and P_k(2) = 0: Psi_k(t) = t^(-6) (t^4 - 1)^3 P~_k(c), P~_k in Z[c].  Exact division
          on random chiral sets, N = 5, 7, 9, at 64 and 128; the order at t = 1 is exactly 3 on all of them (j_min = 3).
  (2) [P] collapse at the hole: if the residues 1 and 5 mod 8 both occur, some pair is antipodal at every primitive 8th root of unity and its
          Pell matrix (2 + eta_a eta_b) - (eta_a + eta_b) J vanishes there, on the cosine and on the sine side, so Psi_k has a double zero at
          each primitive 8th root and (c + 2) | P~_k.  (At five points the order of (t^4 + 1) is exactly 2 plus the number of depth-4
          chords, whose zeros are the same primitive 8th roots.)  If all k_a are congruent mod 8 this fails: Psi_k(zeta_8) != 0 on the clustered sets
          (1, 9, 17, 25, 33) and (1, 9, 17, 25, 33, 41, 49), exactly in Z[zeta_8].  The eight level-4 zeros of the five-point lemma are still
          there on the clustered sets, but not at c = -2.
  (3) [P] the depth is one Newton polygon: with P~_k = sum_e r_e c^e primitive,
              v(G) = n + 12 + 8 min_e (n v2(r_e)/8 + e)     off ties,     and     j0 = 12 + 8 ord_c(P~_k mod 2),
          exact on random admissible sets N = 5, 7, 9 at 64 and 128 (ties excluded).  Each zero of P~_k in the open unit disk is eight zeros
          of section 200's series; a zero at v(c) = 8/m sits at level m.
  (4) [X] conjecture H of section 202 ("no quarter-turn pair => every zero at level <= max(4, d)") is false.  (25, 57, 137, 149, 173, 225,
          233) at level 128 has finest chord d = 32, no quarter-turn pair, and a cluster of 56 zeros at level 56 > d (depth 164 at 128 and
          at 64, death at 32 where two chords become antipodal).  The lifts of the section 110 orbit to 128 have d = 32 and clusters at
          level 80, 88, 96 > 64 = n/2 (the transients of section 199): the fold 128 -> 64 loses there.  What survives [T]: on every set
          tested the zeros lie at level < n, and the fold n -> n/2 loses only on transients and newborns (sections 199, 200).
Runtime: about 2 min.
"""
import itertools
import random
import sys
from fractions import Fraction
from math import gcd

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026nl_one_power_series as nl  # noqa: E402
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


class ZL:
    def __init__(self, a, off):
        self.a = np.array(a, dtype=object)
        self.off = off

    @staticmethod
    def mono(e, c=1):
        return ZL([c], -e)

    def __add__(self, o):
        off = max(self.off, o.off)
        n = max(len(self.a) + off - self.off, len(o.a) + off - o.off)
        r = np.zeros(n, dtype=object)
        r[off - self.off: off - self.off + len(self.a)] += self.a
        r[off - o.off: off - o.off + len(o.a)] += o.a
        return ZL(r, off)

    def __sub__(self, o):
        return self + ZL(-o.a, o.off)

    def scal(self, c):
        return ZL(self.a * c, self.off)

    def __mul__(self, o):
        return ZL(np.convolve(self.a, o.a), self.off + o.off)


def pell(alph, sign):
    a, b = ZL([0], 0), ZL.mono(0)
    e = [ZL.mono(0), ZL([0], 0), ZL([0], 0), ZL([0], 0)]
    for v in alph:
        a, b = b - v * a, a.scal(2 * sign) - v * b
        for r in (3, 2, 1):
            e[r] = e[r] + v * e[r - 1]
    return e[1] * a + b, e[3] * a + e[2] * b


def psi_poly(ks):
    """Psi_k(t) * t^S as an integer list (index = exponent + S), with the shift S returned."""
    N = len(ks)
    etas = [ZL.mono(k) + ZL.mono(-k) for k in ks]
    ys = [ZL.mono(k) - ZL.mono(-k) for k in ks]
    q1, q2 = pell(etas, 1)
    m1, m2 = pell(ys, -1)
    W = (q2 + q1.scal(N - 1)) * m1 - q1 * (m2 - m1.scal(N - 1))
    coeffs = [int(c) for c in W.a]
    assert all(c % 2 == 0 for c in coeffs)
    coeffs = [c // 2 for c in coeffs]
    while coeffs and coeffs[0] == 0:
        coeffs.pop(0)
        W.off -= 1
    while coeffs and coeffs[-1] == 0:
        coeffs.pop()
    return coeffs, W.off  # coefficient of t^(i - off) is coeffs[i]


def divide(f, g):
    """exact division of integer polynomials (lists, low degree first); returns quotient or None."""
    f = list(f)
    if len(f) < len(g):
        return None
    q = [0] * (len(f) - len(g) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = f[i + len(g) - 1]
        if c % g[-1]:
            return None
        q[i] = c // g[-1]
        if q[i]:
            for j, gj in enumerate(g):
                f[i + j] -= q[i] * gj
    return q if not any(f) else None


def order(f, g):
    o = 0
    while True:
        h = divide(f, g)
        if h is None:
            return o, f
        f, o = h, o + 1


def to_chebyshev(coeffs, off, extra_shift):
    """coeffs of a Laurent polynomial in t that is symmetric and supported on exponents = 0 mod 4; returns the Z[c]-coefficients."""
    B = {}
    for i, c in enumerate(coeffs):
        if c:
            e = i - off + extra_shift
            assert e % 4 == 0, e
            B[e // 4] = c
    assert all(B.get(-i, 0) == B.get(i, 0) for i in B)
    deg = max(B)
    C = [{0: 2}, {1: 1}]  # C_i(c) = s^i + s^-i
    for i in range(2, deg + 1):
        d = {}
        for e, v in C[i - 1].items():
            d[e + 1] = d.get(e + 1, 0) + v
        for e, v in C[i - 2].items():
            d[e] = d.get(e, 0) - v
        C.append(d)
    R = {0: B.get(0, 0)}
    for i in range(1, deg + 1):
        for e, v in C[i].items():
            R[e] = R.get(e, 0) + v * B.get(i, 0)
    return {e: v for e, v in R.items() if v}


def admissible(ks, n):
    return len({k % n for k in ks}) == len(ks)


def sample(rng, N, n):
    while True:
        ks = sorted(rng.sample(range(1, 2 * n, 4), N))
        if admissible(ks, n):
            return ks


def poly_pow(g, k):
    r = [1]
    for _ in range(k):
        r = np.convolve(r, g).tolist()
    return [int(x) for x in r]


def claims_1_2_3(rng):
    T4m1 = poly_pow([-1, 0, 0, 0, 1], 3)  # (t^4 - 1)^3, low degree first
    T4p1 = [1, 0, 0, 0, 1]
    rows = 0
    for N, n in ((5, 64), (7, 64), (5, 128), (7, 128), (9, 64)):
        for _ in range(3):
            ks = sample(rng, N, n)
            f, off = psi_poly(ks)
            o1, _ = order(f, [-1, 1])
            assert o1 == 3, (ks, o1)                                   # claim 1: order exactly 3 at t = 1
            q = divide(f, T4m1)
            assert q is not None
            mixed = len({k % 8 for k in ks}) == 2
            o8, _ = order(f, T4p1)
            assert (o8 >= 2) == mixed, (ks, o8)                        # claim 2
            if N == 5:  # Psi_5 = chord product x H_5: the depth-4 chords also sit at the primitive 8th roots
                assert o8 == 2 * mixed + sum(1 for a, b in itertools.combinations(ks, 2) if v2(a - b) == 2), (ks, o8)
            # P~ = Psi / (t^-6 (t^4-1)^3): quotient q has exponents (i - off) + 6 (since the divisor carries t^-6 ... ) -- fix the shift:
            # Psi = t^-6 (t^4-1)^3 P~(c) and q = Psi / (t^4-1)^3 = t^-6 P~(c)  =>  P~(c) = q * t^6
            R = to_chebyshev(q, off, 6)
            g = 0
            for v in R.values():
                g = gcd(g, abs(int(v)))
            assert v2(g) == 0, "P~ not primitive"
            lam = min(e for e, v in R.items() if v % 2)
            jmin, j0, segs = nl.polygon(nl.series(ks, 4 * N + 5 * n // 2 + 120))
            assert j0 == 12 + 8 * lam and jmin == 3, (ks, j0, lam)       # claim 3, zero count
            cand = sorted((Fraction(v2(v) * n, 8) + e, e) for e, v in R.items())
            vmin = cand[0][0]
            tie = len(cand) > 1 and cand[1][0] == vmin
            C = Cyc(n)
            vG = C.val(C.G([k % (2 * n) for k in ks]))
            if not tie:
                assert vG == n + 12 + 8 * vmin, (ks, vG, vmin)           # claim 3, depth
                rows += 1
    assert rows >= 12
    # clustered sets: Psi(zeta_8) != 0 exactly, no factor (t^4 + 1), yet eight zeros at level 4
    for ks in ((1, 9, 17, 25, 33), (1, 9, 17, 25, 33, 41, 49)):
        f, off = psi_poly(ks)
        acc = [0] * 8
        for i, c in enumerate(f):
            acc[(i - off) % 8] += c
        red = [acc[i] - acc[i + 4] for i in range(4)]
        assert any(red) and divide(f, T4p1) is None, ks
        jmin, j0, segs = nl.polygon(nl.series(list(ks), 400))
        levels = {1 / s: L for L, s in segs if s}
        assert jmin == 3 and levels[1] == 3 and levels[2] == 6 and levels[4] >= 8, levels
        if len(ks) == 5:
            assert j0 == 20 + sum(2 ** v2(a - b) for a, b in itertools.combinations(ks, 2))
    print(f"claims 1-3: (t^4-1)^3 exact, order 3 at t = 1, (t^4+1)^2 iff both residues mod 8, depth = n + 12 + 8 min(n v2(r_e)/8 + e) on {rows} sets")


def claim_4():
    ks = [25, 57, 137, 149, 173, 225, 233]
    n = 128
    d = max(2 ** v2(a - b) for a, b in itertools.combinations(ks, 2))
    assert d == 32 and d <= n // 4                                   # no quarter-turn pair at 128
    jmin, j0, segs = nl.polygon(nl.series(ks, 500))
    levels = {1 / s: L for L, s in segs if s}
    assert levels[56] == 56 and max(levels) == 56 > d                # H fails
    assert nl.true_depth(128, ks) == 164 == nl.true_depth(64, ks) == j0  # the fold 128 -> 64 conserves
    assert nl.true_depth(32, ks) is None                             # two antipodal pairs at 32
    # the section 110 orbit's sixteen sign patterns (o026nl), read at level 128: d = 32, a cluster beyond 64
    base = [1, 5, 9, 17, 33, 37, 49]
    found = {}
    for lifts in itertools.product((0, 1), repeat=4):
        ks2 = base[:3] + [k + 64 * l for k, l in zip(base[3:], lifts)]
        d2 = max(2 ** v2(a - b) for a, b in itertools.combinations(ks2, 2))
        assert d2 == 32
        jmin, j0, segs = nl.polygon(nl.series(ks2, 420))
        top = max((1 / s for L, s in segs if s), default=0)
        if top > 64:
            found[top] = (ks2, j0, nl.true_depth(128, ks2), nl.true_depth(64, ks2))
    assert set(found) >= {80, 88, 96}, found
    for top, (ks2, j0, d128, d64) in found.items():
        assert d128 == j0 and d64 == j0 - (top - 64), (top, ks2, j0, d128, d64)  # loss at the fold = cluster beyond the circle
    print("claim 4: H refuted (56 zeros at level 56 with d = 32, no quarter-turn pair); orbit lifts at 128 lose exactly their cluster beyond 64")


if __name__ == "__main__":
    rng = random.Random(203)
    claims_1_2_3(rng)
    claim_4()
    print("o026ns: all claims hold. The prize is not proved.")
