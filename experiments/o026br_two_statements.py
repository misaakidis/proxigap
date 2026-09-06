"""O026 §81 — the two statements called safety(3), and the general rung's mass bound made rigorous.

(A) Newton–Girard: e_j as a rational polynomial in the power sums p_1..p_j; checked numerically.
(B) The Parseval constants: for pair-free T and l = 2^a m (m odd),
        sum_{c odd mod 2h} |p_l(c)|^2 <= kappa_l * h * n,   kappa_l = 1 (a = 0, 1), 2^{a-1} (a >= 1),
    because the class of t mod 2h/2^a holds 2^{a-1} antipodal pairs and pair-freeness takes one point per pair.
(C) The Hölder chain: e_j(T) = 0 exact ==> 1 <= G_j(n), G_j decreasing, hence |T| <= C(j) with C(j) independent of h.
    At j = 3 this is §77 (C(3) = 12). Constants for j = 4, 5, 6 are printed; they are rigorous but not sharp.
(D) The two statements. Z-safety(3) (proved, §79): no pair-free T, |T| >= 3, has e_3(T) = 0 in Z[zeta_{2h}].
    Mod-4 safety(3) (the elementary/kill form, SAFETY_CHAIN §0; what a two-digit Crystalline needs): no pair-free T
    has e_3(T) == 0 mod 4, i.e. the triple-sum count is never h-periodic mod 4. Exhaustive here at h = 8 (all 3^8) and
    h = 16 (all 40 phase supports x all sign words). The coefficient depth D(T) = min_s v_2(M_s - M_{s+h}) is reported.
(E) The depth-k corollary: |M_s - M_{s+h}| <= C(n,3) <= C(h,3), so e_3 == 0 mod 2^k with 2^k > C(h,3) forces e_3 = 0,
    which §79 forbids: a Crystalline record carried to k = ceil(log2(C(h,3)+1)) <= 3 log2 h digits binds unconditionally
    (given the forgery compiler at depth k, which is the same unit-division argument in the local ring Z/2^k[w]/(w^n)).
"""
import cmath, math, random, sys
from fractions import Fraction
from itertools import combinations
import numpy as np

random.seed(2026)

# ---------- (A) Newton–Girard in power sums ----------
def newton_girard(j):
    """e_j as dict {partition (desc tuple): Fraction} in the p's, via j e_j = sum_{i=1}^j (-1)^{i-1} e_{j-i} p_i."""
    E = [{(): Fraction(1)}]
    for k in range(1, j + 1):
        acc = {}
        for i in range(1, k + 1):
            sgn = Fraction((-1) ** (i - 1), k)
            for lam, c in E[k - i].items():
                mu = tuple(sorted(lam + (i,), reverse=True))
                acc[mu] = acc.get(mu, Fraction(0)) + sgn * c
        E.append({l: c for l, c in acc.items() if c != 0})
    return E[j]

def pairfree(h, n):
    S = random.sample(range(h), n)
    return [s + h * random.randint(0, 1) for s in S]

def esym_direct(T, h, j, c):
    z = cmath.exp(2j * math.pi * c / (2 * h))
    poly = [1 + 0j] + [0j] * j
    for t in T:
        w = z ** t
        for d in range(j, 0, -1):
            poly[d] += poly[d - 1] * w
    return poly[j]

def psum(T, h, l, c):
    z = cmath.exp(2j * math.pi * c / (2 * h))
    return sum(z ** (l * t) for t in T)

for j in range(3, 7):
    NG = newton_girard(j)
    assert NG[(1,) * j] == Fraction(1, math.factorial(j))
    for _ in range(5):
        h = 16; n = random.randint(j, 12); T = pairfree(h, n); c = random.choice(range(1, 2 * h, 2))
        val = sum(float(co) * math.prod(psum(T, h, l, c) for l in lam) for lam, co in NG.items())
        assert abs(val - esym_direct(T, h, j, c)) < 1e-7, (j, T)
print("(A) Newton–Girard power-sum expansion verified, j = 3..6")

# ---------- (B) Parseval constants ----------
def kappa(l):
    a = (l & -l).bit_length() - 1
    return 1 if a <= 1 else 2 ** (a - 1)

for h in (16, 32):
    for _ in range(20):
        n = random.randint(3, h); T = pairfree(h, n)
        for l in range(1, 9):
            s = sum(abs(psum(T, h, l, c)) ** 2 for c in range(1, 2 * h, 2))
            assert s <= kappa(l) * h * n + 1e-6, (h, T, l, s)
            if l in (1, 2) and l == 1:
                assert abs(s - h * n) < 1e-6
print("(B) sum_c |p_l(c)|^2 <= kappa_l h n verified at h = 16, 32, l = 1..8 (equality at l = 1)")

# ---------- (C) the Hölder chain ----------
def G(j, n):
    """Upper bound on 1 = |f|^j/|f|^j after dividing the summed Newton identity by X = sum |f|^j >= h n^{j/2}."""
    NG = newton_girard(j)
    total = 0.0
    for lam, co in NG.items():
        if lam == (1,) * j:
            continue
        a = lam.count(1)
        term = math.factorial(j) * abs(float(co))
        nexp = -(j - a) / 2.0
        for l in lam:
            if l == 1:
                continue
            if j / l >= 2:            # sum |p_l|^{j/l} <= n^{j/l-2} kappa h n
                term *= kappa(l) ** (l / j); nexp += 1 - l / j
            else:                     # sum |p_l|^{j/l} <= h^{1-j/(2l)} (kappa h n)^{j/(2l)}
                term *= kappa(l) ** 0.5; nexp += 0.5
        total += term * n ** nexp
    return total

def C(j):
    n = 3
    while G(j, n + 1) >= 1: n += 1
    return n

Cs = {j: C(j) for j in range(3, 7)}
assert Cs[3] == 12
assert G(3, 12) >= 1 > G(3, 13)
print("(C) exact zero at rung j has |T| <= C(j), C(j) independent of h:", Cs)

# ---------- (D) the two statements, exhaustively at h = 8, 16 ----------
def coefficient_rows(S, h):
    """All sign words b over support S: rows of (M_s - M_{s+h})_{s<h}. Returns (n, array 2^n x h)."""
    n = len(S); W = 1 << n
    bits = np.array([[(w >> i) & 1 for i in range(n)] for w in range(W)], dtype=np.int64)
    rows = np.zeros((W, h), dtype=np.int64)
    idx = {s: i for i, s in enumerate(S)}
    for a, b, c in combinations(S, 3):
        base = a + b + c
        carry = (base // h) & 1
        par = bits[:, idx[a]] ^ bits[:, idx[b]] ^ bits[:, idx[c]] ^ carry
        rows[:, base % h] += 1 - 2 * par
    return n, rows

def v2_rows(rows):
    """Coefficient-wise 2-adic valuation (60 for 0), vectorised."""
    out = np.full(rows.shape, 60, dtype=np.int64)
    nz = rows != 0
    x = np.abs(rows[nz])
    out[nz] = np.log2(x & -x).astype(np.int64)
    return out

def depth_stats(h, supports):
    maxD = {}; dark = 0; exact = 0; words = 0
    for S in supports:
        n, rows = coefficient_rows(S, h)
        words += rows.shape[0]
        exact += int(np.sum(np.all(rows == 0, axis=1)))
        dark += int(np.sum(np.all(rows % 4 == 0, axis=1)))
        D = np.min(v2_rows(rows), axis=1)
        maxD[n] = max(maxD.get(n, -1), int(D.max()))
    return words, exact, dark, maxD

h = 8
sup8 = [[i for i in range(h) if m >> i & 1] for m in range(1 << h)]
sup8 = [S for S in sup8 if len(S) >= 3]
words, exact, dark, maxD = depth_stats(h, sup8)
assert exact == 0 and dark == 0
print(f"(D) h=8: {words} pair-free T with |T|>=3 (all of 3^8 minus small): exact zeros {exact}, dark (mod 4) {dark}; max coefficient depth by mass {maxD}")

h = 16
phase = []
for m in range(1 << h):
    S = [i for i in range(h) if m >> i & 1]
    if len(S) < 3: continue
    M = [0] * (2 * h)
    for a, b, c in combinations(S, 3): M[(a + b + c) % (2 * h)] += 1
    if all((M[s] - M[s + h]) % 2 == 0 for s in range(h)): phase.append(S)
sizes = {}
for S in phase: sizes[len(S)] = sizes.get(len(S), 0) + 1
assert len(phase) == 40 and sizes == {6: 8, 10: 24, 14: 8}, sizes
words, exact, dark, maxD = depth_stats(h, phase)
assert exact == 0 and dark == 0 and all(d == 1 for d in maxD.values())
print(f"(D) h=16: 40 phase supports {sizes}, {words} sign words: exact zeros {exact}, dark (mod 4) {dark}; max depth {maxD} (every phase member is killed at digit 1)")

# ---------- (E) the depth-k corollary ----------
print("(E) digits k = ceil(log2(C(h,3)+1)) at which a Crystalline record binds from Z-safety(3):")
for m in range(2, 21):
    hh = 2 ** m; k = math.ceil(math.log2(math.comb(hh, 3) + 1))
    assert k <= 3 * m
    if m in (2, 3, 4, 5, 6, 10, 16, 20): print(f"    h = 2^{m:<2}  k = {k:<3} (<= 3m = {3*m})")
print("OK")
