"""o026jn -- lemma (S) in frontier form, and the failure of the first-order reduction at the maximum (framework note section 124).
Runtime about 2 minutes.  Conventions of o026ig; S_1 = sum_S Vand(eta_S).

(S) [C], exhaustive at 64, sampled at 128: for seven points v(S_1) <= E_min + n, i.e. skeleton <= n - 20, with equality at level 64 exactly on the
three Galois classes of (1,5,9,13,17,33,49), (1,5,9,17,21,33,49), (1,5,9,17,33,37,49), and slack 16 at level 128 (section 122); the sharper
truth is skeleton_max = 3n/4 - 4 (section 103).
(1) [T] Equality cases rechecked: v(S_1) = E_min + 64 on the three classes; slack >= 16 on 20 random three-pair class sets at 128.
(2) [T] First-order reduction fails at the maximum: with delta_ij = (1 - x^-(k_i+k_j)) - (1 - zeta^2) and T_ij = sum_{S containing i,j} Vand(x_S),
    the first-order term (1 - zeta^2)^9 sum_ij delta_ij T_ij has depth E_min + 20 + 46 on the three maximal classes while the correction
    sum_S Vand(x_S)(U_S - (1 - zeta^2)^10) has 44 and the remainder (orders >= 2) 44; on the generic class set (1,9,21,29,45,53,61) the first
    order is exact (22, remainder 24).  Pair contributions v(delta_ij) + v(T_ij) - E_min - 20 start at 2: the T_ij cancel among themselves.
(3) [T] Bridge test with the peer's gradient along a quarter-turn pair (o026jm): over the 74 event classes, min over pairs of v(B_1) - n is
    E_min + 12 on every maximal class (two tying pairs each) but also on classes of skeleton 24 (no tying pair) and 32; four event classes have
    no tying pair.  Neither v(perp Z_1) nor the tie count determines the skeleton or the carry.
"""
import itertools
import random
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import coords, energy  # noqa: E402


def vand(C, co, S):
    r = C.mono(0)
    for i, j in itertools.combinations(S, 2):
        r = C.mul(r, C.sub(co[i], co[j]))
    return r


def S1(C, ks):
    eta, _ = coords(C, ks)
    s = [0] * C.n
    for S in itertools.combinations(range(len(ks)), 5):
        s = C.add(s, vand(C, eta, S))
    return s


def pw(C, x, e):
    r = C.mono(0)
    for _ in range(e):
        r = C.mul(r, x)
    return r


n = 64
C = Cyc(n)
maximal = ([1, 5, 9, 13, 17, 33, 49], [1, 5, 9, 17, 21, 33, 49], [1, 5, 9, 17, 33, 37, 49])
for ks in maximal:
    Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
    assert C.val(S1(C, ks)) == Emin + n
C2 = Cyc(128)
rng = random.Random(124)
three = [c for c in itertools.combinations(range(1, 128, 4), 7) if sum(1 for a, b in itertools.combinations(c, 2) if (b - a) % 128 == 64) == 3]
for cls in rng.sample(three, 20):
    Emin = min(energy(S, 128) for S in itertools.combinations(cls, 5))
    assert C2.val(S1(C2, list(cls))) <= Emin + 128 - 16
print("(1) v(S_1) = E_min + n on the three maximal classes at 64; slack >= 16 on 20 three-pair class sets at 128")

base = C.sub(C.mono(0), C.mono(2))
base9, base10 = pw(C, base, 9), pw(C, base, 10)
for ks, exp in ((maximal[0], (44, 46, 44)), (maximal[1], (44, 46, 44)), (maximal[2], (44, 46, 44)), ([1, 9, 21, 29, 45, 53, 61], (22, 22, 24))):
    X = [C.mono(k) for k in ks]
    Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
    delta = {(i, j): C.sub(C.sub(C.mono(0), C.mono(-(ks[i] + ks[j]))), base) for i, j in itertools.combinations(range(7), 2)}
    corr, first = [0] * n, [0] * n
    Tij = {}
    for S in itertools.combinations(range(7), 5):
        U = C.mono(0)
        for i, j in itertools.combinations(S, 2):
            U = C.mul(U, C.sub(C.mono(0), C.mono(-(ks[i] + ks[j]))))
        vx = vand(C, X, S)
        corr = C.add(corr, C.mul(vx, C.sub(U, base10)))
        for i, j in itertools.combinations(S, 2):
            first = C.add(first, C.mul(C.mul(vx, base9), delta[(i, j)]))
            Tij[(i, j)] = C.add(Tij.get((i, j), [0] * n), vx)
    rest = C.sub(corr, first)
    got = (C.val(corr) - Emin - 20, C.val(first) - Emin - 20, C.val(rest) - Emin - 20)
    assert got == exp, (ks, got)
    assert min(C.val(delta[p]) + C.val(Tij[p]) + 18 - Emin - 20 for p in Tij) == 2
print("(2) first-order term 46 vs correction 44 (remainder 44) on the maximal classes; exact (22) on the generic; pair contributions start at 2")

# (3) addendum: the peer's gradient along quarter-turn pairs (o026jm) does not determine the skeleton
import glob
path = glob.glob(__file__.rsplit("/", 1)[0] + "/o026jm*.py")[0]
ns = {"__file__": path, "__name__": "jm"}
exec(compile(open(path).read().split('if __name__ == "__main__":')[0], path, "exec"), ns)
gradient = ns["gradient"]
expect = {(1, 5, 9, 13, 17, 33, 49): (44, 76, 2), (1, 5, 9, 17, 21, 33, 49): (44, 84, 2), (1, 5, 9, 17, 33, 37, 49): (44, 100, 2),
          (1, 5, 9, 21, 33, 37, 41): (24, 100, 0), (1, 5, 9, 21, 33, 37, 53): (32, 100, 2)}
for cls, (skel, vB1, ties) in expect.items():
    ks = list(cls)
    Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
    assert C.val(S1(C, ks)) - 20 - Emin == skel
    recs = []
    for i, j in itertools.combinations(range(7), 2):
        if (ks[j] - ks[i]) % 64 == 32:
            G0, h1, (b1, b2, b3), parts = gradient(ks, i, j)
            recs.append((b1, C.val(h1) == C.val(G0) - 32))
    assert min(b for b, _ in recs) - n == vB1 and sum(1 for _, t in recs if t) == ties, (cls, recs)
print("(3) gradient along pairs: v(B_1) - n = E_min + 12 and two ties on the maximal classes, but also on skeleton 24 (no tie) and 32 classes")
print("o026jn OK")
