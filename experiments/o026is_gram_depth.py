"""o026is -- how deep can a Gram determinant of flat windings be? (framework note section 103).  Runtime about 2 minutes.

The moment matrix M_ij = sum_k eta_k^i xi_k^j (section 87) has D_5 = det M = sum_S Vand(eta_S) Vand(xi_S); its entries are integer
combinations of the flat windings p_m (section 102).  Skeleton := (v(D_5) - 40 - 2 E_min)/2, the determinant's excess over its floor.
Conventions of o026ig: classes range(1, n, 4), lifts k or k + n, excess = v(G) - 4N - n - E_min.

(1) [T] Invariant factors come in pairs: the minimal valuations mu_r of the r x r minors of M give v(d_1), ..., v(d_5) = (0, a, a, b, b) on
    32 random configurations (N = 7, 9 at levels 64, 128) and on the extremal shapes below: d_1 is a unit (N odd), d_2 = d_3, d_4 = d_5, and
    v(D_5) = 2(a + b) is even.  The 2 x 2 minors are pair sums by the Lagrange identity, so a is a pair-energy quantity.
(2) [T] Level invariance: the skeleton of a configuration is the same at every level >= its native level (44 at 64, 128, 256 for the deep
    seven-point shape [1, 9, 17, 49, 69, 97, 101]; 76 and 152 at 128 and 256 for the extremal shapes found at 128).
(3) [T] Dilation law: unfolding the tree one octave, k -> 2k - 1 at level 2n, doubles the skeleton up to 4: 44 -> 92 -> 188 -> 380 (seven
    points, levels 64..512: exactly 3n/4 - 4, and 92 is the exhaustive level-128 maximum of the peer's section 94), 152 -> 304 -> 608 (nine
    points, levels 128..512: exactly 19n/16), 64 -> 128 (nine points, 64 -> 128 -> 256), 76 -> 156 (seven points, 128 -> 256).  E_min doubles
    exactly.  So the deepest skeleton grows at least linearly with the level: a fixed fraction of a turn, 3/4 for seven points and at least
    19/16 for nine, and "one turn plus a constant" is false for the skeleton of nine points in this normalisation.
(4) [T] The pair-sum ceiling holds with room: with P_all = sum over all pairs of v(eta_i - eta_j), the slack n + P_all + 20 - v(G) lies in
    98..146 on 25 random seven-point configurations at level 64 (minimum 98 at excess 16; a configuration of excess 72 has slack 106), is 66
    on the capped deep shape at level 64 (excess 112), 98 for the same shape at levels 128 and 256 (excess 80), and 162, 226, 282, 328, 440,
    600, 824 on the other extremal shapes and their dilations: the deep skeleton is paid for by the extra pairs, never by the constant.
"""
import itertools
import random
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import D5, coords, det, energy, pw  # noqa: E402


def moment(C, ks):
    eta, xi = coords(C, ks)
    return [[[sum(x) for x in zip(*[C.mul(pw(C, eta[k], i), pw(C, xi[k], j)) for k in range(len(ks))])] for j in range(5)] for i in range(5)]


def factors(C, ks):
    M = moment(C, ks)
    mu = []
    for r in range(1, 6):
        best = None
        for I in itertools.combinations(range(5), r):
            for J in itertools.combinations(range(5), r):
                v = C.val(det(C, [[M[i][j] for j in J] for i in I]))
                if v is not None and (best is None or v < best):
                    best = v
        mu.append(best)
    return [mu[0]] + [mu[i] - mu[i - 1] for i in range(1, 5)]


def skel(C, ks):
    Emin = min(energy(S, C.n) for S in itertools.combinations(ks, 5))
    return (C.val(D5(C, ks)) - 40 - 2 * Emin) // 2, Emin


def slack(C, ks):
    eta, _ = coords(C, ks)
    P = sum(C.val(C.sub(eta[i], eta[j])) for i, j in itertools.combinations(range(len(ks)), 2))
    vG = C.val(C.G(ks))
    return C.n + P + 20 - vG, vG


# (1)
for n, N in ((64, 7), (64, 9), (128, 7), (128, 9)):
    C = Cyc(n)
    rng = random.Random(n + N)
    for _ in range(8):
        ks = [k + n * rng.randint(0, 1) for k in sorted(rng.sample(range(1, n, 4), N))]
        f = factors(C, ks)
        assert f[0] == 0 and f[1] == f[2] and f[3] == f[4], (ks, f)
print("(1) invariant factors (0, a, a, b, b) on 32 random configurations")

seven = [1, 9, 17, 49, 69, 97, 101]
seven128 = [1, 13, 61, 69, 73, 77, 125]
nine128 = [1, 13, 29, 33, 61, 65, 93, 97, 125]
nine64 = [1, 9, 17, 25, 29, 33, 41, 49, 57]
dil = lambda ks: [2 * k - 1 for k in ks]
C64, C128, C256, C512 = Cyc(64), Cyc(128), Cyc(256), Cyc(512)
assert factors(C64, seven) == [0, 46, 46, 106, 106] and factors(C128, nine128) == [0, 110, 110, 182, 182]
# (2)
assert skel(C64, seven)[0] == skel(C128, seven)[0] == skel(C256, seven)[0] == 44
assert skel(C128, seven128)[0] == skel(C256, seven128)[0] == 76 and skel(C128, nine128)[0] == skel(C256, nine128)[0] == 152
print("(2) skeleton level-invariant: 44, 76, 152 across levels")
# (3)
assert [skel(C64, seven)[0], skel(C128, dil(seven))[0], skel(C256, dil(dil(seven)))[0], skel(C512, dil(dil(dil(seven))))[0]] == [44, 92, 188, 380]
assert all(3 * n // 4 - 4 == s for n, s in ((64, 44), (128, 92), (256, 188), (512, 380)))
assert [skel(C128, nine128)[0], skel(C256, dil(nine128))[0], skel(C512, dil(dil(nine128)))[0]] == [152, 304, 608]
assert all(19 * n // 16 == s for n, s in ((128, 152), (256, 304), (512, 608)))
assert skel(C64, nine64)[0] == 64 and skel(C128, dil(nine64))[0] == 128 and skel(C256, dil(dil(nine64)))[0] == 256
assert skel(C128, seven128)[0] == 76 and skel(C256, dil(seven128))[0] == 156
assert skel(C128, dil(seven))[1] == 2 * skel(C64, seven)[1] == 176
print("(3) dilation doubles the skeleton (+4 for seven points): 3n/4 - 4 and 19n/16 families, levels 64..512")
# (4)
rng = random.Random(3)
sl = []
for _ in range(25):
    ks = [k + 64 * rng.randint(0, 1) for k in sorted(rng.sample(range(1, 64, 4), 7))]
    s_, v_ = slack(C64, ks)
    exc_ = v_ - 28 - 64 - min(energy(S, 64) for S in itertools.combinations(ks, 5))
    sl.append((s_, exc_))
assert min(s for s, _ in sl) == 98 and max(s for s, _ in sl) == 146 and (106, 72) in sl and max(e for _, e in sl) == 72
s64, v64 = slack(C64, seven)
assert (s64, v64 - 28 - 64 - 88) == (66, 112)
s128, v128 = slack(C128, seven)
assert (s128, v128 - 28 - 128 - 88) == (98, 80) and slack(C256, seven)[0] == 98
others = sorted([slack(C128, seven128)[0], slack(C128, dil(seven))[0], slack(C256, dil(seven128))[0], slack(C64, nine64)[0],
                 slack(C128, nine128)[0], slack(C128, dil(nine64))[0], slack(C256, dil(nine128))[0]])
assert others == [162, 226, 282, 328, 440, 600, 824], others
print("(4) pair-sum slack: 98..146 on 25 random, 66 on the capped deep shape, >= 162 on the other extremal shapes and dilations")
print("o026is OK")
