"""o026kh -- the harmonic formula of depth, with the fold as time, and how phases enter (framework note section 144).  Runtime about 60 s.
Level 64, Cyc(64): x = zeta_128, theta_k = pi k / n; fold plane legs T (certificate), D (anti-certificate), d = zeta_32 the plane's -1.

(1) [P] Depth of a harmonic: v(x^a - 1) = 2^v2(a) = 1/|a|_2 for every a != 0 mod 2n, and 2|sin(pi a/2n)| = |x^a - 1|: the coarser the harmonic, the deeper,
    one doubling of depth per rung of frequency.
(2) [P] Phases are trivial on the configuration side: Vand(eta_S) = prod_{i<j} (-4) sin((theta_i + theta_j)/2) sin((theta_i - theta_j)/2) exactly (real), so
    the committee sum of section 143 is a signed sum of sine products with no residual root-of-unity phase; the Pell product is
    P(sqrt2) = prod_k (-4) sin((pi/4 + theta_k)/2) sin((pi/4 - theta_k)/2), the sines of the half-angles to the diagonal.
(3) [T] Phase in the fold plane: with sin 2phi = 2TD/N(Z), v(sin 2phi) = n + excess (section 55), and the 2^j-th harmonic of the certificate's rotation
    (Z^(2^j) = par_j + zeta_n perp_j) has v(perp_j) - v(par_j) = j n + excess for j = 1, 2, 3 on 12 configurations: the phase gains one turn per fold and the
    excess is its fold-time-invariant part.
"""
import itertools
import math
import random
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords  # noqa: E402
from o026ic_cauchy_binet import coords  # noqa: E402

n, M2 = 64, 128
C = Cyc(n)
d = C.mono(4)
v2 = lambda a: (a & -a).bit_length() - 1
rng = random.Random(144)
th = math.pi / n
# (1)
assert all(C.val(C.sub(C.mono(a), C.mono(0))) == 2 ** v2(a) for a in range(1, M2))
assert all(abs(2 * abs(math.sin(th * a / 2)) - abs(math.e ** (1j * th * a) - 1)) < 1e-12 for a in range(1, M2))
print("(1) v(x^a - 1) = 2^v2(a) = 1/|a|_2; 2|sin(pi a/2n)| = |x^a - 1|")
# (2)
for _ in range(10):
    ks = sorted(rng.sample(range(1, n, 4), 5))
    V, P = 1.0, 1.0
    for i, j in itertools.combinations(range(5), 2):
        V *= 2 * math.cos(th * ks[i]) - 2 * math.cos(th * ks[j])
        P *= -4 * math.sin(th * (ks[i] + ks[j]) / 2) * math.sin(th * (ks[i] - ks[j]) / 2)
    assert abs(V - P) < 1e-9 * max(1, abs(V))
ks = sorted(rng.sample(range(1, n, 4), 7))
Pn, Sn = 1.0, 1.0
for k in ks:
    Pn *= math.sqrt(2) - 2 * math.cos(th * k)
    Sn *= -4 * math.sin((math.pi / 4 + th * k) / 2) * math.sin((math.pi / 4 - th * k) / 2)
assert abs(Pn - Sn) < 1e-9
print("(2) committee terms are exact sine products (no phase); the Pell product is the sines of the half-angles to the diagonal")


# (3)
def legs(ks):
    N = len(ks)
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2t)
    return C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2))), C.sub(C.mul(A1, B2), C.mul(A2, B1)), C.val(q1) + C.val(q2t)


for _ in range(12):
    ks = sorted(k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7))
    T, D, w = legs(ks)
    exc = C.val(T) + C.val(D) - 2 * w
    par, perp = C.add(C.mul(T, T), C.mul(d, C.mul(D, D))), C.scal(2, C.mul(T, D))
    assert C.val(perp) - C.val(C.sub(C.mul(T, T), C.mul(d, C.mul(D, D)))) == n + exc
    for j in range(1, 4):
        assert C.val(perp) - C.val(par) == j * n + exc
        par, perp = C.add(C.mul(par, par), C.mul(d, C.mul(perp, perp))), C.scal(2, C.mul(par, perp))
print("(3) v(sin 2phi) = n + excess; the 2^j-th harmonic of the rotation has depth j n + excess")
print("o026kh OK")
