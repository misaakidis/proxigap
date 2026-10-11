"""o026km -- Lagrange on the rotation pencil: interpolation across the chiral translates, inversion (the Newton polygon) at the configuration,
and the anatomy of the rotation zeros (framework section 150).

Setting (section 147).  For a seven-point configuration x = zeta^k (zeta = zeta_2n), with base y = zeta^(k-1), G(y t) = sum_d c_d t^d =
t^(-2N) P_y(t^4), deg P_y <= N; the configuration is s_0 = zeta^4 = zeta_(n/2), the chiral translates k -> k + 4m are s_m = zeta_(n/2)^(1+4m),
mu = min_d v(c_d) is the content and rho = v(G) - mu - 4N the rotation-zero term.

Claims.
  (1) [P] / [T] the pencil lives two levels down.  The coefficients c_d are the homogeneous components of a polynomial with coefficients in Z[i]
          at y in mu_(n/2)^N, so they lie in Z_2[zeta_(n/2)] = O_(n/4), as does s_0 = zeta_(n/2): G = P_y(zeta_(n/2)) with P_y over the level-n/4
          ring.  Checked: every nonzero c_d has d = 2 mod 4, |d| <= 2N, and depth = 0 mod 4 (multiples of the level-n/4 tick), on 33
          configurations at level 64 and 7 at level 128.
  (2) [P] Lagrange inversion: the Newton polygon of P_y(s_0 + w) gives the closeness c_i = v(rho_i - s_0) of each rotation zero to the
          configuration, and v(G) = v(lead) + sum_i c_i.  Generic: all seven at closeness 4 (a straight polygon, lambda = 4N).  [T] at level 64
          (33 configurations: the section-110 orbit base and 12 random lifts of it, the extremal [1,9,17,49,69,97,101], 19 random):
            19 generic; 9 with one zero escaped to 0 and one to infinity (closeness 0 and -8 or -24, rho = -8, the residue s (s+1)^5);
            5 with an approaching PAIR of equal closeness c in {20, 28, 32, 36, 36} and rho = 2(c - 4) in {32, 48, 56, 64}, all on octagons.
          The largest closeness is 36 = n/2 + 4, so rho <= 64 = n: lemma (U)'s equality case is a conjugate pair of rotation zeros at distance
          pi_(n/4) sqrt 2 from the configuration.  At level 128 (the content-bound violator (1,5,13,17,33,65,97) and lifts): the approach is
          (40, 8), unpaired, rho = 40; two escaped; the dilated extremal is generic.
  (3) [P] / [T] what the translates see.  The translate s_m is at distance 16 * 2^v2(m) from s_0, so a zero at closeness c_i contributes
          min(c_i, 16 * 2^v2(m)) - 4 at s_m: zeros closer than 16 are seen only by the configuration's own 2-adic sub-ball of translates, and the
          translation covariance of section 141 holds automatically to depth 16.  The predicted profile over all n/8 translates is exact on 32 of
          the 33 level-64 configurations; the remaining one has a closeness equal to a translate distance (an ultrametric tie).
  (4) [P] Lagrange interpolation: a fair share.  For N + 1 nodes s_j with delta_j = sum_(i != j) v(s_j - s_i) and any z of residue != 1,
          P(z) = sum_j P(s_j) prod (z - s_i)/(s_j - s_i) gives min_j (v(P(s_j)) - delta_j) <= v(P(z)) = mu, so among any N + 1 consecutive chiral
          translates at least one has rho <= delta - 4N, with delta = 16 a 2^(a-1) for N + 1 = 2^a nodes (192 for N = 7): an n-independent bound,
          164.  Checked on every window of 8 consecutive translates of the 33 level-64 configurations.
Runtime: about 80 s.
"""
import random
import sys
from fractions import Fraction as Fr
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def v2(x):
    return (x & -x).bit_length() - 1


def pencil(C, ks):
    n, N, m = C.n, len(ks), C.n.bit_length() - 1
    Gs = [C.G([k - 1 + a for k in ks]) for a in range(2 * n)]
    out = {}
    for d in range(-2 * N - 4, 2 * N + 5):
        s = [0] * n
        for a in range(2 * n):
            s = C.add(s, C.mul(C.mono(-a * d), Gs[a]))
        v = C.val(s)
        out[d] = (s, None if v is None else v - (m + 1) * n)
    return out, Gs


def newton(C, ks, co):
    n, N, m = C.n, len(ks), C.n.bit_length() - 1
    a = [co[4 * j - 2 * N][0] for j in range(N + 1)]
    pts = []
    for i in range(N + 1):
        b = [0] * n
        for j in range(i, N + 1):
            b = C.add(b, C.scal(comb(j, i), C.mul(a[j], C.mono(4 * (j - i)))))
        v = C.val(b)
        pts.append((i, None if v is None else v - (m + 1) * n))
    P = [(i, v) for i, v in pts if v is not None]
    hull = []
    for p in P:
        while len(hull) >= 2 and (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) >= (p[1] - hull[-2][1]) * (hull[-1][0] - hull[-2][0]):
            hull.pop()
        hull.append(p)
    roots = []
    for (i1, w1), (i2, w2) in zip(hull, hull[1:]):
        roots += [Fr(w1 - w2, i2 - i1)] * (i2 - i1)
    return pts, sorted(roots, reverse=True)


def octagon(ks, n):
    s = {k % n for k in ks}
    return any(all((c + j * n // 4) % n in s for j in range(4)) for c in range(1, n, 4))


def anatomy(n, ks):
    C, N = Cyc(n), len(ks)
    co, Gs = pencil(C, ks)
    nz = {d: v for d, (s, v) in co.items() if v is not None}
    assert all(d % 4 == 2 and abs(d) <= 2 * N and v % 4 == 0 for d, v in nz.items()), (ks, nz)
    mu = min(nz.values())
    pts, roots = newton(C, ks, co)
    vG = C.val(Gs[1])
    assert pts[0][1] == vG and len(roots) == N
    rho = vG - mu - 4 * N
    assert rho == sum(roots) - 4 * N + pts[-1][1] - mu
    D = [C.val(Gs[1 + 4 * m]) for m in range(n // 8)]
    lead = pts[-1][1] - mu
    pred = [rho] + [sum(min(c, 16 * 2 ** v2(m)) for c in roots) - 4 * N + lead for m in range(1, n // 8)]
    tie = any(c == 16 * 2 ** j for c in roots for j in range(8))
    profile_ok = [x - mu - 4 * N for x in D] == pred
    if not tie:
        assert profile_ok, (ks, D, pred)
    K = n // 8

    def delta(j, W):
        return sum(16 * 2 ** v2((i - j) % K) for i in W if i != j)
    for w in range(K):
        W = list(range(w, w + N + 1))
        assert min(D[j % K] - delta(j, W) for j in W) <= mu
    best = min(x - mu - 4 * N for x in D)
    return rho, tuple(r for r in roots if r != 4), profile_ok, tie, octagon(ks, n), best


def level64():
    rng = random.Random(7)
    base = [1, 5, 9, 17, 33, 37, 49]
    cases = [[1, 9, 17, 49, 69, 97, 101]]
    cases += [sorted(k + 64 * rng.randint(0, 1) for k in base) for _ in range(12)]
    cases += [sorted(k + 64 * rng.randint(0, 1) for k in rng.sample(range(1, 64, 4), 7)) for _ in range(20)]
    kinds, rhos, ties, best = {"generic": 0, "escaped": 0, "pair": 0}, [], 0, []
    for ks in cases:
        rho, off, ok, tie, octa, b = anatomy(64, ks)
        ties += tie
        best.append(b)
        rhos.append(rho)
        if not off:
            kinds["generic"] += 1
            assert rho == 0
        elif 0 in off:
            kinds["escaped"] += 1
            assert rho == -8 and len(off) == 2 and off[1] < 0
        else:
            kinds["pair"] += 1
            assert len(off) == 2 and off[0] == off[1] and rho == 2 * (off[0] - 4) and octa, (ks, off)
            assert off[0] <= 64 // 2 + 4
    assert kinds == {"generic": 19, "escaped": 9, "pair": 5} and ties == 1, (kinds, ties)
    assert sorted(r for r in rhos if r > 0) == [32, 48, 56, 64, 64] and max(rhos) == 64
    return kinds, sorted(set(rhos)), max(best)


def level128():
    rng = random.Random(128)
    base = [1, 5, 13, 17, 33, 65, 97]
    cases = [base] + [sorted(k + 128 * rng.randint(0, 1) for k in base) for _ in range(5)] + [[2 * k - 1 for k in [1, 9, 17, 49, 69, 97, 101]]]
    out = []
    for ks in cases:
        C = Cyc(128)
        co, Gs = pencil(C, ks)
        assert all(d % 4 == 2 and abs(d) <= 14 and v % 4 == 0 for d, (s, v) in co.items() if v is not None)
        mu = min(v for d, (s, v) in co.items() if v is not None)
        pts, roots = newton(C, ks, co)
        out.append((C.val(Gs[1]) - mu - 28, tuple(str(r) for r in roots if r != 4)))
    assert out == [(40, ("40", "8"))] * 1 + [out[1]] + [(40, ("40", "8"))] * 3 + [out[5], (0, ())], out
    assert out[1] == out[5] == (-8, ("0", "-8"))
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    kinds, rhos, best = level64()
    print(f"(1)-(4) level 64: {kinds}, rho values {rhos}, approaching zeros come in equal pairs at closeness <= n/2 + 4; "
          f"translate profile exact off ties; Lagrange fair share holds (deepest least-rho translate {best} <= 164)")
    print(f"(2) level 128: {level128()}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
