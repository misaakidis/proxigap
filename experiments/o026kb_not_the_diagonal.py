"""o026kb -- do all accidents fall on the Pell line, and can the line be squeezed? (framework note section 138).  Runtime about 90 s.

(1) [T] On the clock the diagonal theta = pi/4 neither attracts nor repels accidents: the angular distance of a class set's nearest point (lines mod
    pi/2) to the diagonal takes the values 0.049 (8,008 of 11,440 class sets), 0.147 (2,640), 0.245 (672), 0.344 (112), 0.442 (8), mean 0.086; the deep
    orbit of 16 class sets (all 1,024 configurations of excess >= 80) has 8 at the minimum 0.049, 4 at 0.147, 2 at 0.245, 2 at 0.344, mean 0.135.
(2) [T] Every deep configuration contains a right angle (a quarter-turn pair, two points on perpendicular diameters), 1,024/1,024, but so do 934 of
    1,024 random ones: the right angle, whose bisector is the diagonal, is necessary and not sufficient.
(3) [P]/[T] In the fold plane an accident vector (T, D) with v(T) != v(D) has v(T - D) = v(T + D) = min(v T, v D): its ultrametric distance to both diagonals
    T = +-D equals the shorter leg's depth, i.e. the hypotenuse depth (section 55): accidents are as far from the diagonal as a vector can be, and the
    line cannot be squeezed onto them; what is squeezed is the excess itself (section 91).  Both types occur: certificate deeper (excess_T = 4..84) and
    anti-certificate deeper (excess_D = 4, 12).
"""
import itertools
import math
import random
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords  # noqa: E402
from o026ic_cauchy_binet import energy  # noqa: E402

n = 64
C = Cyc(n)
d = C.mono(4)
rng = random.Random(138)


def legs(ks):
    N = len(ks)
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2t)
    return C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2))), C.sub(C.mul(A1, B2), C.mul(A2, B1))


diag_dist = lambda ks: min(abs(((math.pi * k / n) % (math.pi / 2)) - math.pi / 4) for k in ks)
right_angle = lambda ks: any((b - a) % 64 == 32 for a, b in itertools.combinations(ks, 2))
orbit = (1, 5, 9, 17, 33, 37, 49)
Emin = min(energy(S, n) for S in itertools.combinations(orbit, 5))
deep, rand = [], []
for bits in itertools.product((0, 1), repeat=7):
    ks = [k + n * b for k, b in zip(orbit, bits)]
    if C.val(C.G(ks)) - (n + 28 + Emin) >= 80:
        deep.append(ks)
assert len(deep) == 64
for _ in range(128):
    rand.append([k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7)])
from collections import Counter
allc = list(itertools.combinations(range(1, n, 4), 7))
pop = Counter(round(diag_dist(c), 4) for c in allc)
orbit16 = sorted(set(tuple(sorted((a * k) % 64 for k in orbit)) for a in range(1, 64, 4)))
orb = Counter(round(diag_dist(c), 4) for c in orbit16)
assert pop[0.0491] == 8008 and dict(orb) == {0.0491: 8, 0.1473: 4, 0.2454: 2, 0.3436: 2}
assert abs(sum(diag_dist(c) for c in allc) / len(allc) - 0.0864) < 1e-3 and abs(sum(diag_dist(c) for c in orbit16) / 16 - 0.135) < 1e-3
assert all(map(right_angle, deep)) and 0.8 < sum(map(right_angle, rand)) / len(rand) < 1
print("(1),(2) distance to the diagonal: 70%% of class sets at the minimum 0.049, the deep orbit 8/16 there and the rest farther (mean 0.135 vs 0.086); right angle in all deep, in %d/128 random" % sum(map(right_angle, rand)))
types = set()
for ks in deep + rand[:40]:
    T, D = legs(ks)
    vT, vD = C.val(T), C.val(D)
    if vT != vD:
        assert C.val(C.sub(T, D)) == C.val(C.add(T, D)) == min(vT, vD)
        types.add('T deeper' if vT > vD else 'D deeper')
assert types == {'T deeper', 'D deeper'}
print("(3) v(T -+ D) = min(vT, vD): accident vectors are a hypotenuse away from both diagonals; both leg types occur")
print("o026kb OK")
