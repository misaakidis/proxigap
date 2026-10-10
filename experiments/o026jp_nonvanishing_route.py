"""o026jp -- the trivial uniform bound from the maximum modulus, and the status of the torsion-coset route to nonvanishing
(framework note section 126).  Runtime about 2 minutes.

(1) [P]/[T] The certificate Phi_N is one Laurent polynomial for all levels, so sup over the torus |Phi_N| is level-independent, and it is
    attained at the completely collapsed configuration on the diagonal (all points at zeta_8, tan = 1, where the Pell product P(sqrt 2) vanishes):
    Phi_N(zeta_8, ..., zeta_8) = -2^20, -3 2^27, -5 2^34, -25 2^39 for N = 5, 7, 9, 11 exactly, i.e. 2^20.00, 2^28.58, 2^36.32 (the peer's section
    127 finds the same numerically); all points at the hole i give G = 0.  With
    v_2(Norm G) = v(G) (ticks are bits of the norm) and |Norm G| <= sup^n over the n conjugates, every NONZERO certificate has
    v(G) <= n log2 sup|G|, i.e. excess <= (log2 sup - 1) n - 4N - E_min: a uniform bound of the shape excess <= alpha n with alpha ~ 19, 27.6,
    35.3, against the true 3n/4 - 4 (skeleton) + u.  The harness validates the complex-valued recursion against the exact certificate at
    torsion points, reproduces the suprema to 0.1 bit from below, and checks 2^v(G) <= prod |sigma G| on configurations.
(2) [T] Structural torsion cosets inside V(Phi_N): a coincidence x_a = x_b does NOT make the certificate vanish (N = 5 with a repeated point,
    N = 7 with one or two repeats: nonzero, 20/20 each), correcting the casual listing of coincidences among the zero families; an antipodal pair
    gives G_N(x, -x, rest) = -(2 - eta^2)^2 G_{N-2}(rest) (peer section 116), so {x_b = -x_a} lies in V(Phi_5) (G_3 = 0) and two antipodal pairs lie in
    V(Phi_7), while one antipodal pair with five generic points gives G_7 != 0 (20/20).  The antipodal cosets are inadmissible; the route to
    nonvanishing (framework section 24, toolkit, fold calculus XII) is Laurent's theorem plus an effective bound on the order of isolated torsion
    zeros, per N, with uniformity in N the open part.
"""
import cmath
import itertools
import math
import random
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def Gnum(xs):
    N = len(xs)

    def esym(vs):
        e = [1 + 0j, 0j, 0j, 0j]
        for v in vs:
            for r in (3, 2, 1):
                e[r] = e[r] + v * e[r - 1]
        return e

    def q12(vs):
        a, b = 0j, 1 + 0j
        for v in vs:
            a, b = b - v * a, 2 * a - v * b
        e = esym(vs)
        return e[1] * a + b, e[3] * a + e[2] * b
    q1, q2 = q12([x + 1 / x for x in xs])
    p1, p2 = q12([1j * (x - 1 / x) for x in xs])
    return q2 * p1 + p2 * q1 + 2 * (N - 1) * q1 * p1


n = 64
C = Cyc(n)
z = cmath.exp(1j * cmath.pi / n)
for ks in ([1, 5, 9, 17, 33, 37, 49], [1, 9, 21, 29, 45, 53, 61], [5, 9, 21, 29, 37]):
    exact = sum(c * z ** e for e, c in enumerate(C.G(ks)))
    assert abs(exact - Gnum([z ** k for k in ks])) < 1e-6 * abs(exact)
# the supremum is attained at the collapsed configuration on the diagonal (all points at zeta_8, tan = 1, where P(sqrt 2) = 0): exact values
exact_sup = {5: 2 ** 20, 7: 3 * 2 ** 27, 9: 5 * 2 ** 34, 11: 25 * 2 ** 39}
for N, val in exact_sup.items():
    g = C.G([n // 4] * N)
    assert g[0] == -val and all(c == 0 for c in g[1:]), (N, [c for c in g if c][:3])
    assert C.val(C.G([n // 2] * N)) is None                                        # all points at the hole i: G = 0
rng = random.Random(0)
sups = {N: math.log2(v) for N, v in exact_sup.items()}
for N in (5, 7, 9):
    best = 0.0
    for _ in range(4000):
        xs = [cmath.exp(2j * math.pi * rng.random()) for _ in range(N)]
        best = max(best, abs(Gnum(xs)))
    th, step = [math.pi / 4 + rng.gauss(0, 0.3) for _ in range(N)], 0.1
    for it in range(2000):
        cand = [t + rng.gauss(0, step) for t in th]
        v = abs(Gnum([cmath.exp(1j * t) for t in cand]))
        if v > best:
            best, th = v, cand
        if it % 500 == 499:
            step /= 2
    assert best <= exact_sup[N] * (1 + 1e-9) and math.log2(best) > sups[N] - 0.3, (N, math.log2(best))
# product formula: 2^v(G) <= prod |sigma G| = |Norm G|
for ks in ([1, 5, 9, 17, 33, 37, 49], [1, 9, 21, 29, 45, 53, 61]):
    g = C.G(ks)
    logn = sum(math.log2(abs(sum(c * (z ** a) ** e for e, c in enumerate(g)))) for a in range(1, 2 * n, 2))
    assert C.val(g) <= logn + 1e-6 and logn <= n * sups[7] + 1e-6
print("(1) sup|Phi_N| = |Phi_N(zeta_8 x N)| exactly: 2^%.2f, 2^%.2f, 2^%.2f; random torus points stay below; 2^v(G) <= |Norm G| <= sup^n" % (sups[5], sups[7], sups[9]))

# (2)
rng = random.Random(2)
for _ in range(20):
    pts = rng.sample(range(1, n, 4), 7)
    assert C.val(C.G(pts[:4] + pts[:1])) is not None                              # N = 5 with a repeated point: NOT zero
    assert C.val(C.G(pts[:6] + pts[:1])) is not None                              # N = 7 with one repeat: not zero
    assert C.val(C.G(pts[:5] + pts[:2])) is not None                              # N = 7 with two repeats: not zero
    x = rng.choice([k for k in range(1, n, 4) if k not in pts])
    assert C.val(C.G(pts[:3] + [x, x + n])) is None                               # N = 5 with an antipodal pair: G_3 = 0
    assert C.val(C.G(pts[:5] + [x, x + n])) is not None                           # N = 7, one antipodal pair: nonzero
    y = rng.choice([k for k in range(1, n, 4) if k not in pts and k != x])
    assert C.val(C.G(pts[:3] + [x, x + n, y, y + n])) is None                     # N = 7, two antipodal pairs: zero
print("(2) coincidences are NOT zeros of Phi_N (N = 5, 7, 20/20 each); the antipodal cosets are, as the factorisation predicts; one antipodal pair at N = 7 is nonzero")
print("o026jp OK")
