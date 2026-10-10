"""o026jw -- the fold as the carry of the even and the odd; prime versus coprime (framework note section 133).  Runtime about 90 s, one core.
Conventions of o026ig; eta_k = zeta^k + zeta^-k, S_1 = sum over five-point committees of Vand(eta_S), Fold(S_1) = the same sum for the folded
configuration 2k (eta -> eta^2 - 2).

(1) [P] Chord level, no carry: eta_{2a} = eta_a^2 - 2 (Chebyshev), eta_{2a} - eta_{2b} = (eta_a - eta_b)(eta_a + eta_b) exactly, and for distinct classes
    v(eta_a + eta_b) = v(eta_a - eta_b) = 2^v2(a-b) + 2^v2(a+b) (the sum chord of two lifts of one class is zero); hence E(2k) = 2 E(k) exactly for
    every committee of distinct folded points.
(2) [T] Committee level, the carry: Fold(S_1) - S_1^2 is even, and splits as the cross term 2 sum_{S<T} V_S V_T, of depth exactly 2 v(S_1) + n on all
    40 class sets (one turn: the 2), plus the chord-sum discrepancy sum_S V_S(prod(eta_i + eta_j) - prod(eta_i - eta_j)), of depth 2 v(S_1) + {16..68}
    when the fold has the square's depth (36 of 40 in the scratch run, 39 of 39 nonzero folds here) and 2 v(S_1) - {24, 8} where the folded sum is shallower than the square;
    on seeds the folded sum may vanish exactly (two disjoint antipodal pairs after the fold, section 132).
(3) [P] Coprime multipliers carry nothing: v(G(a k)) = v(G(k)) for every odd a (Galois rotation), 20 class sets x 7 multipliers.
(4) [P] The radix-2 butterfly recovers the even part by one division by 2: E[k] = (X[k] + X[k + N/2])/2; unfolding costs one turn.
"""
import cmath
import itertools
import random
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import coords, energy  # noqa: E402

n, M2 = 64, 128
C = Cyc(n)
v2 = lambda a: (a & -a).bit_length() - 1
rng = random.Random(133)


def vand(co, S):
    r = C.mono(0)
    for i, j in itertools.combinations(S, 2):
        r = C.mul(r, C.sub(co[i], co[j]))
    return r


# (1)
for _ in range(300):
    a, b = rng.sample(range(1, M2, 4), 2)
    ea, eb = C.add(C.mono(a), C.mono(-a)), C.add(C.mono(b), C.mono(-b))
    e2a, e2b = C.add(C.mono(2 * a), C.mono(-2 * a)), C.add(C.mono(2 * b), C.mono(-2 * b))
    assert e2a == C.sub(C.mul(ea, ea), C.scal(2, C.mono(0)))
    assert C.sub(e2a, e2b) == C.mul(C.sub(ea, eb), C.add(ea, eb))
    if (a - b) % 64 == 0:
        assert C.val(C.add(ea, eb)) is None
    else:
        assert C.val(C.add(ea, eb)) == C.val(C.sub(ea, eb)) == 2 ** v2((a - b) % M2) + 2 ** v2((a + b) % M2)
for _ in range(100):
    ks = sorted(rng.sample(range(1, n, 4), 7))
    for S in itertools.combinations(ks, 5):
        if len(set((2 * k) % M2 for k in S)) == 5:
            assert energy([(2 * k) % M2 for k in S], n) == 2 * energy(S, n)
print("(1) chord level: Chebyshev, folded chord = diff x sum, equal depths for distinct classes, E(2k) = 2E(k)")

# (2)
dev, cross_rel = Counter(), set()
for cls in rng.sample(list(itertools.combinations(range(1, n, 4), 7)), 40):
    ks = list(cls)
    eta, _ = coords(C, ks)
    eta2 = [C.sub(C.mul(e, e), C.scal(2, C.mono(0))) for e in eta]
    Vs = [vand(eta, S) for S in itertools.combinations(range(7), 5)]
    Ws = [vand(eta2, S) for S in itertools.combinations(range(7), 5)]
    S1, F, sq = [0] * n, [0] * n, [0] * n
    for V, W in zip(Vs, Ws):
        S1, F, sq = C.add(S1, V), C.add(F, W), C.add(sq, C.mul(V, V))
    S1sq = C.mul(S1, S1)
    carry, cross, diag = C.sub(F, S1sq), C.sub(S1sq, sq), C.sub(F, sq)
    assert all(c % 2 == 0 for c in carry) and all(c % 2 == 0 for c in cross) and all(c % 2 == 0 for c in diag)
    cross_rel.add(C.val(cross) - 2 * C.val(S1))
    if C.val(F) is None:                      # the folded sum vanishes exactly: the folded configuration has two disjoint antipodal pairs (section 132)
        pairs = sum(1 for a, b in itertools.combinations(ks, 2) if (b - a) % 64 == 32)
        assert pairs >= 2
        dev[('fold zero', pairs)] += 1
        continue
    dev[(C.val(F) - 2 * C.val(S1), C.val(diag) - 2 * C.val(S1))] += 1
assert cross_rel == {n}
nz = [(k, c) for k, c in dev.items() if k[0] != 'fold zero']
assert all(dd >= 16 for (dF, dd), c in nz if dF == 0) and all(dF == dd for (dF, dd), c in nz if dF < 0) and sum(c for (dF, dd), c in nz if dF == 0) >= 25
print("(2) carry = cross term at exactly one turn + chord-sum discrepancy; (v(Fold) - 2v(S1), v(diag) - 2v(S1)) or fold zero:", sorted(dev.items(), key=str))

# (3)
for _ in range(20):
    ks = sorted(rng.sample(range(1, n, 4), 7))
    v0 = C.val(C.G(ks))
    assert all(C.val(C.G([(a * k) % M2 for k in ks])) == v0 for a in (3, 5, 7, 9, 13, 37, 127))
print("(3) coprime multipliers preserve the depth exactly")

# (4)
xs = [rng.randint(-5, 5) for _ in range(8)]
w = cmath.exp(-2j * cmath.pi / 8)
X = [sum(x * w ** (k * m) for m, x in enumerate(xs)) for k in range(8)]
Ek = [sum(e * (w ** 2) ** (k * m) for m, e in enumerate(xs[0::2])) for k in range(4)]
assert all(abs(Ek[k] - (X[k] + X[k + 4]) / 2) < 1e-9 for k in range(4))
print("(4) butterfly: E = (X[k] + X[k+N/2])/2")
print("o026jw OK")
