"""o026jl -- the carry lemma (S) in the Vandermonde-sum frame, and the level-128 seed census (framework note section 122).
Runtime about 4 minutes.  Conventions of o026ig; S_1 = sum_S Vand(eta_S); skeleton = v(S_1) - 20 - E_min; content/position: v = n*m + pos.
Scratch runs cited: carry_decomp.py (74 Galois classes of level-64 events), seed128.py S3 (all 14,560 three-pair class sets at 128), S2 (6,000
random two-pair class sets), U3 (400 three-pair class sets x 128 lifts).

(1) [T] Carry decomposition at level 64.  Write S_1 = 2 sum_{C1} W_S + sum_{C2} V_S (C1 = content-one committees, W_S = V_S/2), sum_{C1} W_S = 2Z at a
    content event, carry Y = S_1/4 = Z + Q, Q = sum_{C2} V_S/4.  On every maximal class set (skeleton 44 = n - 20; E_min 64, 72, 88) Z leads with
    ord_t(Z mod 2) = E_min - 64 = 0, 8, 24 = (order of the cheapest content-one parity polynomial) - 20, and Q is deeper or zero: the content-one
    Vandermondes cancel by exactly n - 20.  Below the maximum the lead varies (Z, Q or a tie).
(2) [P]/[T] Chord factorisation: eta_i - eta_j = (x_i - x_j)(1 - 1/(x_i x_j)) exactly, so Vand(eta_S) = Vand(x_S) U_S with v(U_S) = 20 (ten factors of
    depth 2, level-independent), and v((1 - x^-(a+b)) - (1 - x^2)) = 2^v2(a + b + 2) (zero when a + b = -2 mod 2n): a second dyadic tree, of the
    pair sums.  On the three maximal classes the depth of S_1 is set by the correction sum_S Vand(x_S)(U_S - (1 - zeta^2)^10) (exactly 44 each)
    while the main term (1 - zeta^2)^10 sum_S Vand(x_S) is deeper (72, 48, 64); on the generic class set the main term sets it (16).
(3) [T] Level 128, lemma (S): all 14,560 three-pair class sets have skeleton <= 92 = n - 36 (distribution 32 x1792, 40 x512, 48 x2176, 56 x1280, 64 x7392,
    76 x1024, 92 x384) and v(S_1) <= E_min + n with 16 to spare; 1,088 content events, carries <= 36.  6,000 random two-pair class sets: skeleton <= 92,
    same slack; 5,616 events, 13 of them with an odd total content-one count but an even count (4) at the cheapest position: the tier law is on the
    cheapest position.  The harness recomputes 30 three-pair and 30 two-pair class sets and the named odd-count class set.
(4) [T] Level 128, lemma (U): 400 three-pair class sets x all 128 lifts: spread 0 x388, 8 x9, 24 x2, 32 x1 (max 32 < n); u at the max lift <= 36 <= 4 + n;
    max excess 128 = n once.  The harness recomputes two three-pair class sets x 128 lifts.
"""
import itertools
import random
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import coords, energy  # noqa: E402

v2 = lambda a: (a & -a).bit_length() - 1


def vand(C, co, S):
    r = C.mono(0)
    for i, j in itertools.combinations(S, 2):
        r = C.mul(r, C.sub(co[i], co[j]))
    return r


def ordt(C, x):
    y = [c % 2 for c in x]
    return None if not any(y) else C.val(y)


def analyse(C, ks):
    n = C.n
    eta, _ = coords(C, ks)
    Vs = {S: vand(C, eta, S) for S in itertools.combinations(range(7), 5)}
    vals = [C.val(V) for V in Vs.values()]
    m_min = min(vals) // n
    s1 = [0] * n
    for V in Vs.values():
        s1 = C.add(s1, V)
    Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
    return Vs, vals, m_min, s1, Emin


# (1)
n = 64
C = Cyc(n)
for ks, Emin_exp in (([1, 5, 9, 13, 17, 33, 49], 64), ([1, 5, 9, 17, 21, 33, 49], 72), ([1, 5, 9, 17, 33, 37, 49], 88)):
    Vs, vals, m_min, s1, Emin = analyse(C, ks)
    assert Emin == Emin_exp and m_min == 1 and C.val(s1) - 20 - Emin == 44
    sumW = [0] * n
    for S, V in Vs.items():
        if C.val(V) // n == 1:
            sumW = C.add(sumW, [c // 2 for c in V])
    assert all(c % 2 == 0 for c in sumW)
    Z = [c // 2 for c in sumW]
    Q = [0] * n
    for S, V in Vs.items():
        if C.val(V) // n >= 2:
            Q = C.add(Q, [c // 4 for c in V])
    cheapest = min(ordt(C, [c // 2 for c in V]) for V in Vs.values() if C.val(V) // n == 1)
    assert ordt(C, Z) == Emin - 64 == cheapest - 20 and (ordt(C, Q) is None or ordt(C, Q) > ordt(C, Z))
print("(1) carry decomposition: Z leads at order E_min - 64 = cheapest order - 20 on the three maximal classes")

# (2)
base = C.sub(C.mono(0), C.mono(2))
base10 = C.mono(0)
for _ in range(10):
    base10 = C.mul(base10, base)
rng = random.Random(122)
for _ in range(200):
    a, b = rng.sample(range(1, 2 * n, 4), 2)
    ea, eb = C.add(C.mono(a), C.mono(-a)), C.add(C.mono(b), C.mono(-b))
    assert C.sub(ea, eb) == C.mul(C.sub(C.mono(a), C.mono(b)), C.sub(C.mono(0), C.mono(-(a + b))))
    d = C.sub(C.sub(C.mono(0), C.mono(-((a + b) % (2 * n)))), base)
    s2 = (a + b + 2) % (2 * n)
    assert (C.val(d) is None) if s2 == 0 else C.val(d) == 2 ** v2(s2)
for ks, exp in (([1, 5, 9, 17, 33, 37, 49], (44, 72, 44)), ([1, 5, 9, 13, 17, 33, 49], (44, 48, 44)), ([1, 5, 9, 17, 21, 33, 49], (44, 64, 44)), ([1, 9, 21, 29, 45, 53, 61], (16, 16, 22))):
    X = [C.mono(k) for k in ks]
    Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
    S1, main, corr = [0] * n, [0] * n, [0] * n
    for S in itertools.combinations(range(7), 5):
        U = C.mono(0)
        for i, j in itertools.combinations(S, 2):
            U = C.mul(U, C.sub(C.mono(0), C.mono(-(ks[i] + ks[j]))))
        assert C.val(U) == 20
        vx = vand(C, X, S)
        S1 = C.add(S1, C.mul(vx, U))
        main = C.add(main, vx)
        corr = C.add(corr, C.mul(vx, C.sub(U, base10)))
    assert (C.val(S1) - Emin - 20, C.val(C.mul(base10, main)) - Emin - 20, C.val(corr) - Emin - 20) == exp, ks
print("(2) chord factorisation, v(U_S) = 20, unit deviation 2^v2(a+b+2); correction sets the depth on maximal classes, main term on the generic")

# (3)
n2 = 128
C2 = Cyc(n2)
rng = random.Random(1282)
allc = list(itertools.combinations(range(1, n2, 4), 7))
npairs = lambda c: sum(1 for a, b in itertools.combinations(c, 2) if (b - a) % n2 == n2 // 2)
three = [c for c in allc if npairs(c) == 3]
two = [c for c in allc if npairs(c) == 2]
assert len(three) == 14560
for cls in rng.sample(three, 30) + rng.sample(two, 30) + [(9, 25, 65, 73, 89, 105, 121)]:
    Vs, vals, m_min, s1, Emin = analyse(C2, list(cls))
    skel = C2.val(s1) - 20 - Emin
    assert skel <= 92 and C2.val(s1) <= Emin + n2 - 16, (cls, skel)
    if C2.val(s1) >= (m_min + 1) * n2:
        assert vals.count(min(vals)) % 2 == 0, cls
Vs, vals, m_min, s1, Emin = analyse(C2, [9, 25, 65, 73, 89, 105, 121])
assert sum(1 for v in vals if v // n2 == m_min) == 15 and vals.count(min(vals)) == 4 and C2.val(s1) >= (m_min + 1) * n2
print("(3) level 128: skeleton <= 92 and v(S_1) <= E_min + n - 16 on 61 class sets; events have an even count at the cheapest position (15 content-one, 4 cheapest on the named set)")

# (4)
for cls in rng.sample(three, 2):
    Emin = min(energy(S, n2) for S in itertools.combinations(cls, 5))
    vals = [C2.val(C2.G([k + n2 * b for k, b in zip(cls, bits)])) for bits in itertools.product((0, 1), repeat=7)]
    assert max(vals) - min(vals) <= 32 and max(vals) - (n2 + 28 + Emin) <= 128
print("(4) level 128 lifts: spread <= 32, max excess <= n on two three-pair class sets x 128 lifts")
print("o026jl OK")
