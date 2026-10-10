"""o026ir -- FFT winding and the center of gravity of the polygon, across octaves (framework note section 102).  Runtime about 60 s.

Winding the polygon {zeta_2n^k : k in ks} at frequency m sends each point to zeta^(mk); the center of gravity of the wound polygon is
c_m = p_m / N with p_m = sum_k zeta^(mk) the m-th power sum, i.e. the DFT of the polygon's indicator.  Newton's identities make the
elementary symmetric functions e_1..e_N (the Pell coordinates) polynomials in p_1..p_N: the certificate sees the first N windings only.

(1) [P] Newton: e_j recovered from p_1..p_j exactly (one configuration, N = 7, in Z[zeta_128]).
(2) [P]/[T] For odd N every winding is a 2-adic unit (sum of an odd number of units), antiperiodic p_{m+n} = -p_m, and archimedean never
    zero (Lam-Leung: a vanishing sum of 2-power roots of unity pairs antipodes, impossible for odd N); checked for all m < 2n on ten
    seven-point polygons at level 64 (min |p_m| = 0.24).  The 2-adic FFT of a chiral polygon is flat: no winding is ever deep.
(3) [P]/[T] Across octaves p_{2m} - p_m^2 = -2 e_2(wound polygon), so v(p_{2m} - p_m^2) = n + v(e_2): exactly one turn when C(N,2) is odd
    (N = 7: 630/630 cases), more than a turn when it is even (N = 5: all cases).  The center of gravity of the folded polygon is the square
    of the unfolded one to one turn, the digit map of section 101.
(4) [P]/[T] The octave track |c_{2^j}|: the lifts (k vs k + n/2) stop mattering from j = 2; the saturated polygon (all n/8 classes) is balanced
    at every octave j >= 2; hence for N = n/8 - 1 (2n = 2^M) the center of gravity at 2 <= j <= M - 3 is exactly 1/N in modulus (minus
    the missing point; at j = M - 3 the points sit at +-zeta_8 and it is |n_1 - n_5|/N = 1/N), and at j >= M - 2 all points coincide at i,
    then -1 (|c| = 1).  Checked on ten polygons
    at level 64 (N = 7, M = 7) and five at level 128 (N = 15, M = 8).
"""
import cmath
import itertools
import random
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def klein(k, n):
    return min((s * k + j * n // 2) % (2 * n) for s in (1, -1) for j in range(4))


def sample(C, N, rng):
    n = C.n
    chir = list(range(1, 2 * n, 4))
    classes = sorted(set(klein(k, n) for k in chir))
    cls = rng.sample(classes, N)
    return [rng.choice([k for k in chir if klein(k, n) == c]) for c in cls]


def psum(C, ks, m):
    return [sum(x) for x in zip(*[C.mono(m * k) for k in ks])]


def esym(C, ks):
    e = [C.mono(0)] + [[0] * C.n for _ in ks]
    for k in ks:
        x = C.mono(k)
        for r in range(len(ks), 0, -1):
            e[r] = C.add(e[r], C.mul(x, e[r - 1]))
    return e


n = 64
C = Cyc(n)
rng = random.Random(17)
# (1)
ks = sample(C, 7, rng)
e = esym(C, ks)
p = [None] + [psum(C, ks, m) for m in range(1, 8)]
newton = [C.mono(0)]
for j in range(1, 8):                      # j e_j = sum_{i=1}^{j} (-1)^(i-1) e_{j-i} p_i
    acc = [0] * n
    for i in range(1, j + 1):
        term = C.mul(newton[j - i], p[i])
        acc = C.add(acc, term) if i % 2 == 1 else C.sub(acc, term)
    assert all(a % j == 0 for a in acc)
    newton.append([a // j for a in acc])
    assert newton[j] == e[j]
print("(1) Newton: the Pell coordinates e_1..e_7 are polynomials in the first seven windings")

# (2), (3), (4) at level 64
z = lambda e, nn: cmath.exp(1j * cmath.pi * e / nn)
fro = Counter()
minabs = 9.0
for _ in range(10):
    ks = sample(C, 7, rng)
    N, M = 7, (2 * n).bit_length() - 1
    for m in range(1, 2 * n):
        pm = psum(C, ks, m)
        assert C.val(pm) == 0
        assert psum(C, ks, m + n) == [-x for x in pm]
        minabs = min(minabs, abs(sum(z(m * k, n) for k in ks)))
    for m in range(1, n):
        pm, p2 = psum(C, ks, m), psum(C, ks, 2 * m)
        gap = C.val(C.sub(p2, C.mul(pm, pm))) - n
        e2 = [0] * n
        for a, b in itertools.combinations(ks, 2):
            e2 = C.add(e2, C.mono(m * (a + b)))
        assert gap == C.val(e2)
        fro[gap] += 1
    track = [abs(sum(z(2 ** j * k, n) for k in ks)) / N for j in range(M)]
    assert all(abs(t - 1 / N) < 1e-9 for t in track[2:M - 2]) and all(abs(t - 1) < 1e-9 for t in track[M - 2:])
    # lifts stop mattering from j = 2, matter at j = 0, 1
    ks2 = ks[:]
    ks2[0] = (ks2[0] + n // 2) % (2 * n)
    for j in range(2, M):
        assert abs(sum(z(2 ** j * k, n) for k in ks) - sum(z(2 ** j * k, n) for k in ks2)) < 1e-9
    assert abs(sum(z(k, n) for k in ks) - sum(z(k, n) for k in ks2)) > 1e-3
assert minabs > 0.2 and dict(fro) == {0: 630}
print("(2) all windings units, antiperiodic, never zero (min |p_m| = %.2f)" % minabs)
print("(3) v(p_2m - p_m^2) = n + v(e_2): exactly one turn in 630/630 for N = 7")
rng5 = random.Random(5)
for _ in range(5):
    ks = sample(C, 5, rng5)
    for m in (1, 3, 5, 7):
        assert C.val(C.sub(psum(C, ks, 2 * m), C.mul(psum(C, ks, m), psum(C, ks, m)))) > n
print("    more than a turn for N = 5 (C(5,2) even)")
# (4) at level 128, N = 15 = n/8 - 1
n2 = 128
C2 = Cyc(n2)
rng2 = random.Random(23)
for _ in range(5):
    ks = sample(C2, 15, rng2)
    M2 = (2 * n2).bit_length() - 1
    track = [abs(sum(z(2 ** j * k, n2) for k in ks)) / 15 for j in range(M2)]
    assert all(abs(t - 1 / 15) < 1e-9 for t in track[2:M2 - 2]) and all(abs(t - 1) < 1e-9 for t in track[M2 - 2:])
print("(4) octave track: |c_{2^j}| = 1/N for 2 <= j <= M-3 and 1 from M-2 on, at levels 64 (N=7) and 128 (N=15)")
print("o026ir OK")
