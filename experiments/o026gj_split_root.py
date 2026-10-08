"""o026gj -- the anomaly as a split double root of the rotation polynomial (discussion note, section 43).

Shape of section 42 (sibling couples A, C an eighth turn apart, lone point x0 = zeta_16^q a, root couple B), with X on the exact coset
b x0^3 = 1.  Rotation polynomial (section 33.3): G(lam X) = lam^(-2N) p_X(lam^4), N = 7, deg p <= 7.  The coefficients 8 g_d are extracted exactly
by rotating X by zeta_32^j (j < 8); c_j are the Taylor coefficients of p_X at t = 1 (the coset point).

Claims [T] (exact in Z[zeta_2n]):
  (1) For H2 shapes ((q, m) = (9, 7), (3, 1)) at n = 128, 256: v(c_j) - v(c_2), j = 0..7, is [n/4 + 8, n/4 + 4, 0, -4, 8, 4, -16, -20].
      So the Newton polygon of p_X(1 + u) has an edge of length 2 and slope n/8 + 4 (two roots at 2-adic depth n/8 + 4 from the coset point)
      and an edge of length 5 and slope 4 (five roots at root level).
  (2) Control (q, m) = (9, 1), without H2: no deep pair (v(c_0) - v(c_2) = 4).
  (3) [P] given (1): chiral spins t sit at dyadic depths v(t - t*) = 2^k from the coset point, the pair sits at the non-dyadic depth n/8 + 4
      (n >= 64), so v(t - t_i) = min(v(t - t*), n/8 + 4) and p_X(t) != 0; this reproduces the coset law of section 42,
      tail = 2 min(l, n/8 + 4) - 8 = min(2l - 8, n/4).
  (4) [T] Complete at n = 128.  Galois sigma_c with c = 1 mod 16 fixes zeta_16, so it maps coset configurations of a shape to coset configurations
      of the same shape (kA -> c kA) and preserves every valuation; the coset configurations of a shape therefore form 4 classes (kA mod 16).
      Over all 32 shapes (q mod 16, m mod 8), the 4 classes and both bases of B (256 checks): c_0 != 0, and every root depth of p_X near the
      coset point is <= 4 or non-dyadic (deepest: 4 without H2, n/8 + 4 = 20 with H2).  Since odd-exponent spins sit at dyadic depths >= 8 from
      the coset point, no configuration of the coarsest anomaly family is a zero at n = 128.
Runtime: about 40 seconds.
"""
import random
import sys
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

N = 7


def profile(n, q, m, rng):
    C = Cyc(n)
    while True:
        kA = rng.randrange(1, 2 * n, 4)
        k0, kC = (kA + q * n // 8) % (2 * n), (kA + m * n // 4) % (2 * n)
        kB = (-3 * k0) % (2 * n)
        ks = [k % (2 * n) for k in (k0, kA, kA + n // 2, kC, kC + n // 2, kB, kB + n // 2)]
        if len({k % n for k in ks}) == 7:
            break
    step = 2 * n // 32
    Gs = [C.G([(k + j * step) % (2 * n) for k in ks]) for j in range(8)]
    g = []
    for d in range(8):
        acc = [0] * n
        for j in range(8):
            acc = C.add(acc, C.mul(C.mono(-(4 * d - 2 * N) * j * step), Gs[j]))
        g.append(acc)
    c = []
    for r in range(8):
        acc = [0] * n
        for d in range(8):
            acc = C.add(acc, C.scal(comb(d, r), g[d]))
        c.append(acc)
    v = [C.val(x) for x in c]
    return [x - v[2] for x in v]


def is_dyadic(d):
    return d > 0 and d & (d - 1) == 0


def complete_check(n):
    from fractions import Fraction

    def depths(v):
        pts = [(j, x) for j, x in enumerate(v) if x is not None]
        hull = []
        for p in pts:
            while len(hull) >= 2 and (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) >= (p[1] - hull[-2][1]) * (hull[-1][0] - hull[-2][0]):
                hull.pop()
            hull.append(p)
        out = []
        for (j1, v1), (j2, w2) in zip(hull, hull[1:]):
            out += [Fraction(v1 - w2, j2 - j1)] * (j2 - j1)
        return out

    dyadic = lambda d: d.denominator == 1 and d > 0 and (int(d) & (int(d) - 1)) == 0
    C = Cyc(n)
    rng = random.Random(1)
    checked, deepest = 0, {}
    for q in range(1, 16, 2):
        for m in range(1, 8, 2):
            for cls in (1, 5, 9, 13):
                for borient in (0, n // 2):
                    for _ in range(50):
                        kA = (cls + 16 * rng.randrange(2 * n // 16)) % (2 * n)
                        k0, kC = (kA + q * n // 8) % (2 * n), (kA + m * n // 4) % (2 * n)
                        kB = (-3 * k0 - borient) % (2 * n)
                        ks = [k % (2 * n) for k in (k0, kA, kA + n // 2, kC, kC + n // 2, kB, kB + n // 2)]
                        if len({k % n for k in ks}) == 7:
                            break
                    else:
                        continue
                    step = 2 * n // 32
                    Gs = [C.G([(k + j * step) % (2 * n) for k in ks]) for j in range(8)]
                    g = []
                    for d in range(8):
                        acc = [0] * n
                        for j in range(8):
                            acc = C.add(acc, C.mul(C.mono(-(4 * d - 2 * N) * j * step), Gs[j]))
                        g.append(acc)
                    v = []
                    for r in range(8):
                        acc = [0] * n
                        for d in range(8):
                            acc = C.add(acc, C.scal(comb(d, r), g[d]))
                        v.append(C.val(acc))
                    ds = depths(v)
                    assert v[0] is not None and all(d <= 4 or not dyadic(d) for d in ds), (q, m, cls, borient, v)
                    key = (q - m) % 4
                    deepest[key] = max(deepest.get(key, 0), max(ds))
                    checked += 1
    return checked, deepest


if __name__ == "__main__":
    rng = random.Random(7)
    for n in (128, 256):
        for q, m in ((9, 7), (3, 1)):
            prof = profile(n, q, m, rng)
            assert prof == [n // 4 + 8, n // 4 + 4, 0, -4, 8, 4, -16, -20], (n, q, m, prof)
            assert not is_dyadic(n // 8 + 4)
            print("n = %d (q, m) = (%d, %d): profile %s -> two roots at depth n/8 + 4 = %d (not a power of 2)" % (n, q, m, prof, n // 8 + 4))
            for ell in (8, 16, 32, 64, 128):  # claim (3): the coset law from the Newton profile
                if ell <= n // 2:
                    assert 2 * min(ell, n // 8 + 4) - 8 == min(2 * ell - 8, n // 4)
        prof = profile(n, 9, 1, rng)
        assert prof[0] - prof[2] == 4, prof
        print("n = %d (q, m) = (9, 1) [no H2]: profile %s, no deep pair" % (n, prof))
    checked, deepest = complete_check(128)
    assert checked == 256 and deepest == {0: 4, 2: 20}, (checked, deepest)
    print("(4) n = 128: all %d coset configurations (32 shapes x 4 Galois classes x 2 bases): c0 != 0, root depths <= 4 or non-dyadic;"
          " deepest %s by q - m mod 4" % (checked, deepest))
    print("all claims pass")
