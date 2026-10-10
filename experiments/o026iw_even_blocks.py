"""o026iw -- the paired invariant factors are 2-adic even blocks of a sum-of-squares form, and the certificate's dilation identity
(framework note section 107).  Runtime about 90 s.  Conventions of o026ig (classes range(1, n, 4)).

(1) [T] The pairing (0, a, a, b, b) of section 103 is general: the 5 x 5 Hankel moment matrix H_ij = sum_k u_k^(i+j) of seven random 1-units
    of K = Q_2(zeta_32) (indices 0 mod 4 in Cyc(64)) has invariant factors (0, a, a, b, b) in 6/6 trials, and so does the Hankel matrix of
    2cos(pi k/n) at seven random odd (non-chiral) k, 6/6; the chiral Hankel matrix too, 6/6 (the peer's observation of section 94-106).
(2) [P] Reason: q(v) = v^T H v = sum_k (sum_i v_i u_k^i)^2 is a sum of N squares, hence q(v) = L(v)^2 mod 2 with L(v) = sum_i v_i s_i, s_i the
    moments, because (x + y)^2 = x^2 + y^2 mod 2.  Checked exactly on 200 random integer vectors v at level 64: v(q(v) - L(v)^2) >= n = v(2).
    For N odd, L = sum_i v_i mod pi, so H mod pi has rank one: the unit block d_1.  On ker L the form is divisible by 2, i.e. even, and an even
    symmetric form over a ring with residue field F_2 has alternating reductions on its scaled components, which have even rank: the remaining
    invariant factors pair.  The deep factor b is the scale of a hyperbolic plane of the moment form.
(3) [T] Dilation identity for the certificate: for ks at level n and 2k - 1 at level 2n, v(G_dil) = 2 v(G) - 4N exactly in 12/12 five-point,
    11/12 seven-point (one case +8) and 12/12 nine-point random configurations (n = 64 -> 128, lift k < n).  For five points it is the lemma
    v(G_5) = n + E + 20 with E doubling: 2(n + E + 20) - 20.
"""
import itertools
import random
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import det, pw  # noqa: E402


def factors_of(C, M):
    mu = []
    for r in range(1, len(M) + 1):
        best = None
        for I in itertools.combinations(range(len(M)), r):
            for J in itertools.combinations(range(len(M)), r):
                v = C.val(det(C, [[M[i][j] for j in J] for i in I]))
                if v is not None and (best is None or v < best):
                    best = v
        mu.append(best)
    return [mu[0]] + [mu[i] - mu[i - 1] for i in range(1, len(M))]


def hankel(C, vals, size=5):
    return [[[sum(x) for x in zip(*[pw(C, v, i + j) for v in vals])] for j in range(size)] for i in range(size)]


n = 64
C = Cyc(n)
rng = random.Random(7)
tab = Counter()
units_sets = []
for trial in range(6):
    units = []
    for _ in range(7):
        u = [rng.randint(-3, 3) if e % 4 == 0 else 0 for e in range(n)]
        u[0] |= 1
        units.append(u)
    units_sets.append(units)
    f = factors_of(C, hankel(C, units))
    tab["units"] += f[0] == 0 and f[1] == f[2] and f[3] == f[4]
    ks = rng.sample(range(1, 2 * n, 2), 7)
    f = factors_of(C, hankel(C, [C.add(C.mono(k), C.mono(-k)) for k in ks]))
    tab["cos odd"] += f[0] == 0 and f[1] == f[2] and f[3] == f[4]
    ks = sorted(k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7))
    f = factors_of(C, hankel(C, [C.add(C.mono(k), C.mono(-k)) for k in ks]))
    tab["chiral"] += f[0] == 0 and f[1] == f[2] and f[3] == f[4]
assert dict(tab) == {"units": 6, "cos odd": 6, "chiral": 6}, tab
print("(1) invariant factors (0, a, a, b, b) for random 1-units, random odd cosines and chiral cosines: 6/6 each")

# (2)
for units in units_sets[:2]:
    H = hankel(C, units)
    s = [[sum(x) for x in zip(*[pw(C, u, i) for u in units])] for i in range(5)]
    for _ in range(100):
        v = [rng.randint(-5, 5) for _ in range(5)]
        q = [0] * n
        for i in range(5):
            for j in range(5):
                q = C.add(q, C.scal(v[i] * v[j], H[i][j]))
        L = [0] * n
        for i in range(5):
            L = C.add(L, C.scal(v[i], s[i]))
        diff = C.sub(q, C.mul(L, L))
        assert C.val(diff) is None or C.val(diff) >= n, (v, C.val(diff))
        assert all(x == 0 for x in C.sub(L, C.scal(sum(v), C.mono(0)))) or C.val(C.sub(L, C.scal(sum(v), C.mono(0)))) >= 1
print("(2) q(v) = L(v)^2 mod 2 on 200 vectors; L = sum v_i mod pi: rank one mod pi, even on the kernel")

# (3)
C2 = Cyc(2 * n)
res = Counter()
for N in (5, 7, 9):
    for _ in range(12):
        ks = sorted(rng.sample(range(1, n, 4), N))
        res[(N, C2.val(C2.G([2 * k - 1 for k in ks])) - (2 * C.val(C.G(ks)) - 4 * N))] += 1
assert dict(res) == {(5, 0): 12, (7, 0): 11, (7, 8): 1, (9, 0): 12}, res
print("(3) v(G_dil) = 2 v(G) - 4N: 35/36 exact, one seven-point case +8")
print("o026iw OK")
