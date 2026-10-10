"""o026io -- gluing tan and cot a second time, hole to pole: the doubled angle (framework note section 99).  Runtime about 40 s.

(1) [P] The half-sum and half-difference of tan and cot are the cosecant and cotangent of the doubled angle:
    (tan t + cot t)/2 = csc 2t,  (cot t - tan t)/2 = cot 2t,  and csc^2 2t - cot^2 2t = tan t cot t = 1 is their Pythagorean identity.
    Doubling identifies t = 0 with t = pi/2 (hole with pole); the doubly glued chart is sin 2t = 2/(tan t + cot t), the dihedral harmonic of
    section 96, smooth where W = min(|tan|, |cot|) has its kink.  AM-GM reads csc 2t = AM(tan, cot) >= GM = 1 with equality on the diagonal.
(2) [P] Jensen: the mean of log2|sin 2t| over the circle is exactly -1 (one bit down), and the area of the glued chart over a quarter turn is 1.
    The accident zone {|sin 2t| < eps} has angular measure 2 asin(eps) = 2 eps + eps^3/3 + ... per half turn (linear in the threshold, like the fold-plane cross).
(3) [T] In the fold plane sin 2phi = 2TD/N(Z) (section 55): on 8 configurations (N = 7) at level 64 the 2-part of Norm(2TD) over Norm(N(Z)) is
    exactly 2^(n + excess), and the mean over the n embeddings of log2|sigma(sin 2phi)| equals 1 + excess/n + (log2 odd(Norm 2TD) - log2 odd(Norm N))/n
    exactly (product formula); the odd parts dominate the archimedean mean, which ranged from -1.2 to +1.6 bits.
"""
import math
import random
import sys
from mpmath import mp, mpf, pi, tan, cot, sin, log, quad
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords  # noqa: E402
from o026hr_global_norms import norm  # noqa: E402
mp.dps = 25

# (1)
for th in (mpf('0.3'), mpf('0.785'), mpf('1.1'), mpf('2.5')):
    assert abs((tan(th) + cot(th)) / 2 - 1 / sin(2 * th)) < 1e-20
    assert abs((cot(th) - tan(th)) / 2 - cot(2 * th)) < 1e-20
    assert abs(((tan(th) + cot(th)) / 2) ** 2 - ((cot(th) - tan(th)) / 2) ** 2 - 1) < 1e-20
    assert (tan(th) + cot(th)) / 2 >= 1 or (tan(th) + cot(th)) / 2 <= -1
print("(1) (tan+cot)/2 = csc 2t, (cot-tan)/2 = cot 2t, Pythagoras = tan cot = 1, AM-GM")

# (2)
mean = quad(lambda t: log(abs(sin(2 * t))) / log(2), [0, pi / 2]) / (pi / 2)
assert abs(mean + 1) < 1e-15
assert abs(quad(lambda t: sin(2 * t), [0, pi / 2]) - 1) < 1e-20
for k in range(2, 8):
    eps = mpf(2) ** -k
    from mpmath import asin
    meas = 2 * asin(eps)          # {|sin 2t| < eps} on a half turn of t: two zeros of 2t, each of width 2 asin(eps) in 2t
    assert eps ** 3 / 4 < meas - 2 * eps < eps ** 3 / 2
print("(2) Jensen mean log2|sin 2t| = -1; quarter-turn area 1; accident zone measure 2 asin eps per half turn")


# (3)
def legs(C, ks):
    N, d = len(ks), C.mono(4)
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2t)
    T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
    D = C.sub(C.mul(A1, B2), C.mul(A2, B1))
    w = C.val(q1) + C.val(q2t)
    return T, D, w, C.sub(C.mul(T, T), C.mul(d, C.mul(D, D)))


def klein(k, n):
    return min((s * k + j * n // 2) % (2 * n) for s in (1, -1) for j in range(4))


v2 = lambda a: (a & -a).bit_length() - 1
n = 64
C = Cyc(n)
chir = list(range(1, 2 * n, 4))
classes = sorted(set(klein(k, n) for k in chir))
rng = random.Random(9)
means = []
for _ in range(8):
    cls = rng.sample(classes, 7)
    ks = [rng.choice([k for k in chir if klein(k, n) == c]) for c in cls]
    T, D, w, NZ = legs(C, ks)
    exc = C.val(T) + C.val(D) - 2 * w
    Nn, Nd = abs(norm(C, C.scal(2, C.mul(T, D)))), abs(norm(C, NZ))
    assert v2(Nn) - v2(Nd) == n + exc, ks
    mean_bits = (math.log2(Nn) - math.log2(Nd)) / n
    pred = 1 + exc / n + (math.log2(Nn >> v2(Nn)) - math.log2(Nd >> v2(Nd))) / n
    assert abs(mean_bits - pred) < 1e-9
    means.append(mean_bits)
assert min(means) < -1 and max(means) > 1.5
print("(3) 2-part of Norm(2TD)/Norm(N) = 2^(n + excess) exactly; orbit mean of log2|sin 2phi| = 1 + exc/n + odd/n, range %.2f..%.2f" % (min(means), max(means)))
print("o026io OK")
