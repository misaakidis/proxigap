"""o026nl -- one power series: the certificate along its exponent ray, whose zeros by radius give the depth at every level of the fold chain;
the twist-free law, the octave rule, the newborn losses, the lift law and the deaths are statements about where the zeros sit (framework
section 200).

Setting (sections 148, 194, 199).  For an integer exponent vector k (the configuration with chosen representatives), put
    g_k(pi) = Psi((1 + pi)^(k_1), ..., (1 + pi)^(k_N)) in Z[[pi]],   Psi = W/2 the real halved certificate (G = 2 i^N Psi).
The fold chain of the configuration at level n evaluates the same series at pi_t = zeta_2n^(2^t) - 1, v2(pi_t) = 1/m_t, m_t = n/2^t (the fold
squares the points; the integer exponents do not change).  Let j_min be the order of g at 0, j0 its first odd coefficient (the Weierstrass
degree, = the carry-free order ord D(q1 q2) of section 194) and let the Newton polygon of g on [j_min, j0] have segments (L, s): L zeros of
2-adic valuation s, i.e. at effective level m_rho = 1/s.

Claims.
  (1) [P] the zero count.  At level m (own units, v(pi_m) = 1),
              v_m(Psi) = j_min + sum over segments L min(1, m s),
          whenever no segment has m s = 1 (no zero on the evaluation circle); with a zero on the circle the right side is a lower bound.
          (The minimum of v2(c_j) + j/m over the polygon is attained at the vertex where the slope crosses 1/m, uniquely off ties.)
          [T] exact at level 64 on 20 random sets and 20 two-pair seeds, and at level 32 on the 14 folds that survive (the other 6 random
          folds and all 20 seed folds die, each on a zero of g on the circle); at level 64 on the 16 lift patterns of the section 110 orbit
          representative, with the true depth strictly deeper exactly at the ties.
  (2) [P] the twist-free law is "no zero beyond the circle": v(G) = n + j0 iff sum L min(1, n s) = sum L, i.e. (off ties) every zero has
          effective level below n.  [T] random sets and seeds at 64: all zeros at levels below 64.  The section 110 orbit representative at
          its 16 lift patterns of the last four points: 8 have every zero inside (depth 164 = j0, the law holds); the other 8 have one cluster
          of m zeros at level m, m in {64, 80, 88, 96}; m = 64 is a tie (the lift accidents: true depth 212, 220, 228, deeper than the formula),
          m = 80, 88, 96 lie beyond the circle and give the depth 196 at every such lift (the law's deficits 16, 24, 32 = m - 64).
  (3) [P] the fold never gains, and loses only beyond the next circle.  Off ties, v_m - v_(m/2) = sum over zeros with m_rho > m/2 of
          min(1, m/m_rho) - m/(2 m_rho), between 0 and 1/2 per zero; E_min is fold-invariant, so excess(X^2) <= excess(X) with the loss counted by
          the zeros between the two circles (and beyond).  [T] the newborn (345, 13, 309, 357, 397, 149, 341) at 256: one cluster of 152 zeros at
          level 152; depth 244 at 256 and 244 - (152 - 128) = 220 at 128, both exact (section 182's loss 24).
  (4) [P] deaths and seeds.  G vanishes at level m iff pi_m is a zero of g; the two-pair seed (117, 49, 109, 89, 57, 73, 41) at 64 has a
          cluster of 32 zeros at level 32, the level at which its fold dies.
Runtime: about 2 min.
"""
import itertools
import random
import sys
from collections import Counter
from fractions import Fraction
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
import o026mw_seed_mixed_transfer as mw  # noqa: E402


class Ser:
    def __init__(self, M):
        self.M = M

    def mono(self, k):
        if k >= 0:
            return [comb(k, j) for j in range(self.M)]
        return [(-1) ** j * comb(-k + j - 1, j) for j in range(self.M)]

    def add(self, a, b):
        return [x + y for x, y in zip(a, b)]

    def sub(self, a, b):
        return [x - y for x, y in zip(a, b)]

    def scal(self, c, a):
        return [c * x for x in a]

    def mul(self, a, b):
        M, r = self.M, [0] * self.M
        for i, x in enumerate(a):
            if x:
                for j in range(M - i):
                    if b[j]:
                        r[i + j] += x * b[j]
        return r


def pell(S, alph, sign):
    one, z = [1] + [0] * (S.M - 1), [0] * S.M
    a, b, e = z, one, [one, z, z, z]
    for v in alph:
        a, b = S.sub(b, S.mul(v, a)), S.sub(S.scal(2 * sign, a), S.mul(v, b))
        for r in (3, 2, 1):
            e[r] = S.add(e[r], S.mul(v, e[r - 1]))
    return S.add(S.mul(e[1], a), b), S.add(S.mul(e[3], a), S.mul(e[2], b))


def series(ks, M):
    S = Ser(M)
    N = len(ks)
    eta = [S.add(S.mono(k), S.mono(-k)) for k in ks]
    y = [S.sub(S.mono(k), S.mono(-k)) for k in ks]
    q1, q2 = pell(S, eta, 1)
    m1, m2 = pell(S, y, -1)
    W = S.sub(S.mul(S.add(q2, S.scal(N - 1, q1)), m1), S.mul(q1, S.sub(m2, S.scal(N - 1, m1))))
    assert all(c % 2 == 0 for c in W)
    return [c // 2 for c in W]


def polygon(c):
    v2 = lambda x: (x & -x).bit_length() - 1
    jmin = next(j for j, x in enumerate(c) if x)
    j0 = next(j for j, x in enumerate(c) if x & 1)
    hull = []
    for p in [(j, v2(c[j])) for j in range(jmin, j0 + 1) if c[j]]:
        while len(hull) >= 2 and (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) >= (p[1] - hull[-2][1]) * (hull[-1][0] - hull[-2][0]):
            hull.pop()
        hull.append(p)
    segs = [(x2 - x1, Fraction(y1 - y2, x2 - x1)) for (x1, y1), (x2, y2) in zip(hull, hull[1:])]
    return jmin, j0, segs


def formula(m, jmin, segs):
    return jmin + sum(L * min(Fraction(1), m * s) for L, s in segs), any(m * s == 1 for L, s in segs)


def true_depth(m, ks):
    C = Cyc(m)
    v = C.val(C.G([k % (2 * m) for k in ks]))
    return None if v is None else v - m


def claim_1_2():
    out = Counter()
    rng = random.Random(64)
    rand = [[k + 64 * rng.randint(0, 1) for k in rng.sample(range(1, 64, 4), 7)] for _ in range(20)]
    seeds = [r + list(pa) + list(pb) for r, pa, pb in mw.seeds(64, random.Random(65), 20)]
    for kind, src in (("random", rand), ("seed", seeds)):
        for ks in src:
            jmin, j0, segs = polygon(series(ks, 330))
            assert max(1 / s for L, s in segs if s) < 64
            for m in (64, 32):
                f, tie = formula(m, jmin, segs)
                t = true_depth(m, ks)
                if m == 64:
                    assert not tie and t == f == j0, (ks, m)
                elif t is not None:
                    assert (t == f) if not tie else (t >= f), (ks, m, t, f)
                    out[(kind, "fold exact" if not tie else "fold tie")] += 1
                else:
                    assert tie
                    out[(kind, "fold dies on a zero")] += 1
    base = [1, 5, 9, 17, 33, 37, 49]
    clusters = Counter()
    for lifts in itertools.product((0, 1), repeat=4):
        ks = base[:3] + [k + 64 * b for k, b in zip(base[3:], lifts)]
        jmin, j0, segs = polygon(series(ks, 360))
        f, tie = formula(64, jmin, segs)
        t = true_depth(64, ks)
        far = [L for L, s in segs if s and 64 * s <= 1]
        assert (t == f) if not tie else (t > f), (ks, t, f)
        if far:
            assert far[0] == 1 / [s for L, s in segs if s and 64 * s <= 1][0]
            clusters[(far[0], "tie" if tie else "beyond", t)] += 1
        else:
            assert t == j0
            clusters[("inside", t)] += 1
    assert dict(out) == {("random", "fold dies on a zero"): 6, ("random", "fold exact"): 14, ("seed", "fold dies on a zero"): 20}, out
    assert dict(clusters) == {("inside", 164): 8, (64, "tie", 212): 2, (64, "tie", 228): 1, (64, "tie", 220): 1,
                              (96, "beyond", 196): 1, (88, "beyond", 196): 1, (80, "beyond", 196): 2}, clusters
    return dict(out), dict(clusters)


def claim_3_4():
    ks = [345, 13, 309, 357, 397, 149, 341]
    jmin, j0, segs = polygon(series(ks, 330))
    assert (segs[-1][0], segs[-1][1]) == (152, Fraction(1, 152))
    assert formula(256, jmin, segs) == (244, False) and true_depth(256, ks) == 244
    assert formula(128, jmin, segs) == (220, False) and true_depth(128, ks) == 220
    seed = [117, 49, 109, 89, 57, 73, 41]
    jmin, j0, segs = polygon(series(seed, 330))
    assert (32, Fraction(1, 32)) in segs and true_depth(32, seed) is None
    return 24


if __name__ == "__main__":
    import time

    t0 = time.time()
    folds, clusters = claim_1_2()
    print(f"(1)(2) zero-count formula exact at 64 on 20 random sets and 20 seeds; their folds at 32: {folds}; orbit lifts by zero cluster: {clusters}")
    print(f"(3)(4) newborn loss {claim_3_4()} at 256 = 152 zeros at level 152 between the circles; the seed's fold dies on a cluster of 32 zeros at level 32")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
