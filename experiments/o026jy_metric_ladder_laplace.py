"""o026jy -- the fold plane metric tensor, LS coupling, the oscillator ladder and the Laplace transform of the depth (framework note section 135).
Runtime about 2 minutes, one core.  Conventions of o026ig; K = Q_2(zeta_32) inside Cyc(64), d = zeta_32 the plane's -1, pi_K = d - 1 (4 ticks).

(1) [P]/[T] Metric tensor on (T, D): Q = T^2 - d D^2, g = diag(1, -d) = diag(1, -1) - pi_K e_D (x) e_D exactly; det g = -d a unit; anisotropic:
    v(Q) = 2 min(v T, v D) when the legs differ (ultrametric Pythagoras); Minkowski's null vectors T = +-D are one digit off null,
    v(Q(D, +-D)) = 4 + 2 v(D); modulo pi_K the form is the rank-one (T + D)^2: v(Q - (T + D)^2) >= 4 + 2 min(vT, vD).
(2) [T] LS coupling: G = q2 p1 + p2 q1 + 2(N-1) q1 p1 couples the eta side and the i xi side bilinearly (the certificate's recursion), and the
    hypotenuse N(Z) = T^2 - d D^2 is the Pythagorean identity of the two legs (section 55): J^2 = L^2 + S^2 + 2 L.S with T the coupling.
(3) [T] Oscillator ladder: over the full level-64 census (1,464,320 certificates, scratch adj_census.py) the unit part u is 0 on 1,341,440 and otherwise
    in {4, 12, 20, 28, 36, 52, 60, 68} = 8(m + 1/2), counts 61440, 38912, 12288, 9216, 512, 256, 128, 128: the ladder has quantum one byte (8 ticks) and
    zero point half a byte (4), the occupation is near 1/2 per rung at the bottom (0.63, 0.32) and not thermal above (cliff 36 -> 52).  The harness
    recomputes the orbit class set (u in {4, 52, 68}) and 30 random class sets x 128 lifts (u in 8(m + 1/2) or 0).
(4) [T] Laplace transform of the excess, Z(s) = <2^(-s exc/8)>: 0.4751, 0.6234, 1, 2.4633, 16.0448, 453.2 at s = 1, 0.5, 0, -0.5, -1, -1.5 over the full
    census; a geometric (fair-dart) tail of one bit per byte has its pole at s = -1, where the empirical Z is finite: the content bound (max excess 112)
    is the convergence of the Laplace transform at the fair-dart pole.  Tail ratios P(exc >= e + 8)/P(exc >= e) over the census lie in 0.10..0.80.
"""
import itertools
import random
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import D5, energy  # noqa: E402

n = 64
C = Cyc(n)
d = C.mono(4)
piK = C.sub(d, C.mono(0))
rng = random.Random(135)
randK = lambda: [rng.randint(-9, 9) if e % 4 == 0 else 0 for e in range(n)]
assert C.val(piK) == 4 and C.val(C.scal(-1, d)) == 0
for _ in range(200):
    T, D = randK(), randK()
    vT, vD = C.val(T), C.val(D)
    if vT is None or vD is None:
        continue
    Q = C.sub(C.mul(T, T), C.mul(d, C.mul(D, D)))
    mink = C.sub(C.mul(T, T), C.mul(D, D))
    assert C.sub(Q, mink) == C.scal(-1, C.mul(piK, C.mul(D, D)))                 # g = diag(1,-1) - pi_K e_D e_D exactly
    if vT != vD:
        assert C.val(Q) == 2 * min(vT, vD)
    for s in (1, -1):
        null = C.sub(C.mul(D, D), C.mul(d, C.mul(D, D)))                         # Q(D, +-D) = (1 - d) D^2
        assert C.val(null) == 4 + 2 * vD
    diff = C.sub(Q, C.mul(C.add(T, D), C.add(T, D)))
    assert C.val(diff) is None or C.val(diff) >= 4 + 2 * min(vT, vD)
print("(1) g = diag(1, -1) - pi_K e_D e_D exactly; anisotropic; light cone one digit off null; rank one mod pi_K")


# (2)
def qs(vs):
    a, b = [0] * n, C.mono(0)
    e = [C.mono(0)] + [[0] * n for _ in range(3)]
    for v in vs:
        a, b = C.sub(b, C.mul(v, a)), C.sub(C.scal(2, a), C.mul(v, b))
        for r in range(3, 0, -1):
            e[r] = C.add(e[r], C.mul(v, e[r - 1]))
    return C.add(C.mul(e[1], a), b), C.add(C.mul(e[3], a), C.mul(e[2], b))


I = C.mono(n // 2)
for _ in range(10):
    ks = sorted(rng.sample(range(1, n, 4), 7))
    q1, q2 = qs([C.add(C.mono(k), C.mono(-k)) for k in ks])
    p1, p2 = qs([C.mul(I, C.sub(C.mono(k), C.mono(-k))) for k in ks])
    assert C.G(ks) == C.add(C.add(C.mul(q2, p1), C.mul(p2, q1)), C.scal(12, C.mul(q1, p1)))
print("(2) G = q2 p1 + p2 q1 + 12 q1 p1: the bilinear coupling of the two Pell sides")


# (3)
def u_values(cls):
    Emin = min(energy(S, n) for S in itertools.combinations(cls, 5))
    skel = (C.val(D5(C, list(cls))) - 40 - 2 * Emin) // 2
    return Counter(C.val(C.G([k + n * b for k, b in zip(cls, bits)])) - (n + 28 + Emin) - skel for bits in itertools.product((0, 1), repeat=7))


orbit_u = u_values((1, 5, 9, 17, 33, 37, 49))
assert set(orbit_u) == {4, 36, 52, 60, 68}, dict(orbit_u)
allu = Counter()
for cls in rng.sample(list(itertools.combinations(range(1, n, 4), 7)), 30):
    allu.update(u_values(cls))
assert all(k == 0 or k % 8 == 4 for k in allu), dict(allu)
print("(3) ladder: u in 8(m + 1/2) or 0; orbit class set", dict(sorted(orbit_u.items())), "; 30 random class sets", dict(sorted(allu.items())))

# (4) cited census values
EXC = {0: 458752, 8: 196608, 16: 442368, 24: 172032, 32: 71680, 40: 32768, 48: 61440, 56: 6144, 64: 12288, 72: 9216, 80: 512, 96: 256, 104: 128, 112: 128}
tot = sum(EXC.values())
assert tot == 1464320
Z = lambda s: sum(c * 2 ** (-s * e / 8) for e, c in EXC.items()) / tot
assert abs(Z(-1) - 16.0448) < 1e-3 and abs(Z(1) - 0.4751) < 1e-3 and Z(0) == 1
cum = [sum(c for ee, c in EXC.items() if ee >= e) / tot for e in sorted(EXC)]
ratios = [cum[i + 1] / cum[i] for i in range(len(cum) - 1)]
assert 0.09 < min(ratios) and max(ratios) < 0.81
print("(4) Laplace transform Z(-1) = %.4f finite at the fair-dart pole; tail ratios per byte in [%.2f, %.2f]" % (Z(-1), min(ratios), max(ratios)))
print("o026jy OK")
