"""o026iq -- the squares are the perpendicular axes wrapped inside one another: squaring is the fold (framework note section 101).
Runtime about 20 s.

(1) [P] On the circle, squaring maps the 2^(k+1)-gon two-to-one onto the 2^k-gon: the two perpendicular axes {+-1}, {+-i} land on the two
    points {1, -1} of ONE axis, and the diagonals (the odd eighth roots) land on the perpendicular axis {+-i}; antipodes become one point.
(2) [P]/[T] In the fold plane L = K(zeta_n) with zeta_n^2 = d (the plane's -1), the perpendicular axis zeta_n K squares into the parallel
    axis with the twist d: Z = T + zeta_n D gives Z^2 = (T^2 + d D^2) + zeta_n (2 T D), and N(Z) = T^2 - (zeta_n D)^2 exactly as |x + iy|^2 =
    x^2 - (iy)^2.  Checked exactly on five seven-point certificates at level 64.
(3) [P]/[T] The rungs wrap: with pi = zeta_2n - 1 the uniformizer of L, pi^2 = (zeta_n - 1) - 2 pi, so v(pi^2 - (zeta_n - 1)) = n + 1 = one turn
    plus a tick: the square of a rung's uniformizer is the next rung's uniformizer up to one turn, for n = 8..128.  Likewise (1 + pi)^2 =
    1 + pi^2 + 2 pi: squaring a 1-unit moves digit j to digit 2j up to a turn (the Pascal digit matrix of section 76).
(4) [T] An accident is a perpendicular vector: on the same certificates v(T) - v(D) = excess > 0, Z^2 has its perpendicular component
    2TD deeper than its parallel component T^2 + dD^2 by exactly n + excess, and Z^4 by exactly 2n + excess (section 75): after one squaring the
    accident lies on the parallel axis, and each further squaring buries it one turn deeper.
"""
import cmath
import itertools
import random
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords  # noqa: E402

# (1)
for k in range(2, 7):
    m = 2 ** k
    pts = [cmath.exp(2j * cmath.pi * a / (2 * m)) for a in range(2 * m)]
    sq = [z * z for z in pts]
    for a in range(2 * m):
        assert abs(sq[a] - sq[(a + m) % (2 * m)]) < 1e-12          # antipodes identified
axes = [1, 1j, -1, -1j]
assert sorted(round((z * z).real) for z in axes) == [-1, -1, 1, 1] and all(abs((z * z).imag) < 1e-12 for z in axes)       # two axes -> two points of one axis
diag = [cmath.exp(1j * cmath.pi * (2 * a + 1) / 4) for a in range(4)]
assert all(abs(abs((z * z).imag) - 1) < 1e-12 and abs((z * z).real) < 1e-12 for z in diag)      # diagonals -> the other axis
print("(1) squaring: axes -> one axis, diagonals -> the other, antipodes -> one point, 2^(k+1)-gon -> 2^k-gon two-to-one")


# (2), (4)
def legs(C, ks):
    N, d = len(ks), C.mono(4)
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2t)
    T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
    D = C.sub(C.mul(A1, B2), C.mul(A2, B1))
    return T, D, C.val(q1) + C.val(q2t)


def klein(k, n):
    return min((s * k + j * n // 2) % (2 * n) for s in (1, -1) for j in range(4))


n = 64
C = Cyc(n)
d, zn = C.mono(4), C.mono(2)
chir = list(range(1, 2 * n, 4))
classes = sorted(set(klein(k, n) for k in chir))
rng = random.Random(13)
for _ in range(5):
    cls = rng.sample(classes, 7)
    ks = [rng.choice([k for k in chir if klein(k, n) == c]) for c in cls]
    T, D, w = legs(C, ks)
    Z = C.add(T, C.mul(zn, D))
    Z2 = C.mul(Z, Z)
    par = C.add(C.mul(T, T), C.mul(d, C.mul(D, D)))
    perp = C.scal(2, C.mul(T, D))
    assert Z2 == C.add(par, C.mul(zn, perp))
    assert C.mul(C.mul(zn, D), C.mul(zn, D)) == C.mul(d, C.mul(D, D))
    NZ = C.sub(C.mul(T, T), C.mul(C.mul(zn, D), C.mul(zn, D)))
    assert NZ == C.sub(C.mul(T, T), C.mul(d, C.mul(D, D)))
    exc = C.val(T) - C.val(D)
    assert exc > 0 and C.val(D) == w
    assert C.val(perp) - C.val(par) == n + exc, (ks, exc)
    Z4 = C.mul(Z2, Z2)
    par4, perp4 = C.sub(C.mul(par, par), C.scal(-1, C.mul(d, C.mul(perp, perp)))), C.scal(2, C.mul(par, perp))
    assert Z4 == C.add(par4, C.mul(zn, perp4))
    assert C.val(perp4) - C.val(par4) == 2 * n + exc, (ks, exc)
print("(2) Z^2 = (T^2 + d D^2) + zeta_n 2TD, (zeta_n D)^2 = d D^2, N(Z) = T^2 - (zeta_n D)^2 exactly")
print("(4) accident = perpendicular vector: Z^2 perpendicular deeper by n + excess, Z^4 by 2n + excess")

# (3)
for nn in (8, 16, 32, 64, 128):
    Cn = Cyc(nn)
    pi_ = Cn.sub(Cn.mono(1), Cn.mono(0))
    nxt = Cn.sub(Cn.mono(2), Cn.mono(0))
    assert Cn.val(Cn.sub(Cn.mul(pi_, pi_), nxt)) == nn + 1
    one_pi = Cn.mono(1)                                   # 1 + pi = zeta_2n
    assert Cn.val(Cn.sub(Cn.mul(one_pi, one_pi), Cn.add(Cn.mono(0), Cn.mul(pi_, pi_)))) == nn + 1
print("(3) pi^2 = next rung's uniformizer up to one turn + a tick, n = 8..128; (1+pi)^2 = 1 + pi^2 up to the same")
print("o026iq OK")
