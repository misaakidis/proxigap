"""o026kf -- Fourier series on the polygon: shift and modulation, decimation and aliasing, and the truncated trigonometric moment problem
(framework note section 142).  Runtime about 4 minutes, one core.  Level 64; p_m = sum_k zeta^(mk) the windings (Fourier coefficients of the polygon).

(1) [P] Shift in time = modulation in frequency: p_m(ks + t) = zeta^(tm) p_m(ks) and e_j(ks + t) = zeta^(tj) e_j(ks) exactly (the translation covariance of
    section 141 at the level of the moments).
(2) [P] Decimation = aliasing: p_m(2k) = p_(2m)(k) exactly: the fold keeps the even harmonics and discards the odd ones (the carry of section 133).
(3) [P] Caratheodory-Toeplitz: with T_ij = p_(i-j), the 8 x 8 Toeplitz matrix of a seven-point polygon has determinant exactly zero (rank N) and
    det T_5 = sum_S Vand(x_S) Vand(x_S^-1) = sum_S |Vand(x_S)|^2, archimedeanly positive (0.234 at a test configuration).
(4) [T] Its 2-adic depth beyond the floor 2 E_min is at least twice the skeleton, with equality on 182 of 203 class sets (scratch) and excesses 8, 24, 40, 56, 72
    on 21 deep shapes (skeleton 36 or 44; the orbit at +56): skeleton <= (v(det T_5) - 2 E_min)/2, a squeeze from the conjugation side onto the quarter-turn
    Gram determinant of section 87.  The harness checks 60 random class sets and the three maximal ones.
"""
import cmath
import itertools
import random
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import D5, det, energy  # noqa: E402

n, M2 = 64, 128
C = Cyc(n)
rng = random.Random(142)
pm = lambda ks, m: [sum(x) for x in zip(*[C.mono((m * k) % M2) for k in ks])]


def esym(ks):
    e = [C.mono(0)] + [[0] * n for _ in range(7)]
    for k in ks:
        for r in range(7, 0, -1):
            e[r] = C.add(e[r], C.mul(C.mono(k), e[r - 1]))
    return e


def vand(co, S):
    r = C.mono(0)
    for i, j in itertools.combinations(S, 2):
        r = C.mul(r, C.sub(co[i], co[j]))
    return r


allc = list(itertools.combinations(range(1, n, 4), 7))
# (1), (2)
for _ in range(20):
    ks = sorted(rng.sample(range(1, n, 4), 7))
    t = rng.randrange(M2)
    kt = [(k + t) % M2 for k in ks]
    e0, et = esym(ks), esym(kt)
    assert all(pm(kt, m) == C.mul(C.mono((t * m) % M2), pm(ks, m)) for m in range(1, 8))
    assert all(et[j] == C.mul(C.mono((t * j) % M2), e0[j]) for j in range(1, 8))
    assert all(pm([(2 * k) % M2 for k in ks], m) == pm(ks, 2 * m) for m in range(M2))
print("(1),(2) shift = modulation, fold = aliasing to the even harmonics")
# (3), (4)
toep = lambda ks, size: [[pm(ks, i - j) for j in range(size)] for i in range(size)]
z = cmath.exp(1j * cmath.pi / n)
devs = set()
for cls in rng.sample(allc, 60) + [(1, 5, 9, 17, 33, 37, 49), (1, 5, 9, 13, 17, 33, 49), (1, 5, 9, 17, 21, 33, 49)]:
    ks = list(cls)
    assert all(c == 0 for c in det(C, toep(ks, 8)))
    d5 = det(C, toep(ks, 5))
    X, Xi = [C.mono(k) for k in ks], [C.mono(-k) for k in ks]
    sumsq = [0] * n
    for S in itertools.combinations(range(7), 5):
        sumsq = C.add(sumsq, C.mul(vand(X, S), vand(Xi, S)))
    assert d5 == sumsq
    val = sum(c * z ** e for e, c in enumerate(d5))
    assert val.real > 0 and abs(val.imag) < 1e-9
    Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
    skel = (C.val(D5(C, ks)) - 40 - 2 * Emin) // 2
    dev = C.val(d5) - 2 * Emin - 2 * skel
    assert dev >= 0 and dev % 8 == 0
    devs.add(dev)
assert 0 in devs and 56 in devs
print("(3),(4) det T_8 = 0, det T_5 = sum |Vand(x_S)|^2 > 0; v(det T_5) - 2 E_min - 2 skeleton in", sorted(devs), "(>= 0: the moment determinant squeezes the skeleton from above)")
print("o026kf OK")
