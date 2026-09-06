"""O026 §82 — the mass bound without Galois, and the chain at every prime power (and every conductor, under flatness).

(A) Ramanujan-sum Parseval: for T ⊆ ℤ/N and every ℓ,
        Σ_{c ∈ (ℤ/N)^×} |p_ℓ(ω^c)|² = n φ(N) + Σ_{s≠t∈T} c_N(ℓ(s−t)),   c_N = Ramanujan sum.
    (A dilate's flatness needs no Galois property: ℓ need not be a unit mod N.)
(B) Prime powers N = p^a: c_N(u) = −p^{a−1} for u ∈ (N/p)ℤ∖0, else 0 (u ≠ 0). A set is FOLD-INJECTIVE if x ↦ x^p is
    injective on it (at most one point per coset of (N/p)ℤ). Then Σ_c|p_ℓ|² ≤ κ_ℓ n φ(N) with κ_ℓ = p^{max(v_p(ℓ)−1, 0)}.
(C) The Hölder mass bound with these κ: C_p(j). For p = 2 this is §81(d); for odd p it is new.
(D) Digit 0 at p: e_j(T) = 0 ⟹ p | C(n,j) (Lucas). Prime conductor: never for j ≤ n < p — safety(j) is trivial at N = p.
(E) Exhaustive: fold-injective T with e₃(T) = 0 (⟺ the triple-sum count is N/p-periodic) at N = 9, 27, 25; sampled at
    81, 125, 49.
"""
import cmath, math, random
from fractions import Fraction
from itertools import combinations, product
from math import gcd
import numpy as np

random.seed(2026)

def phi(N): return sum(1 for c in range(1, N + 1) if gcd(c, N) == 1)
def mobius(n):
    res, m, q = 1, n, 2
    while q * q <= m:
        if m % q == 0:
            m //= q
            if m % q == 0: return 0
            res = -res
        q += 1
    if m > 1: res = -res
    return res
def ramanujan(N, u):
    g = gcd(u % N, N); d = N // g
    return mobius(d) * phi(N) // phi(d)
def units(N): return [c for c in range(1, N) if gcd(c, N) == 1]
def psum(T, N, l, c): return sum(cmath.exp(2j * math.pi * ((l * t * c) % N) / N) for t in T)

# ---------- (A) ----------
for N in (12, 15, 16, 18, 20, 24, 25, 27, 32, 36):
    for _ in range(6):
        n = random.randint(2, N); T = random.sample(range(N), n)
        for l in range(1, 7):
            lhs = sum(abs(psum(T, N, l, c)) ** 2 for c in units(N))
            rhs = n * phi(N) + sum(ramanujan(N, l * (s - t)) for s in T for t in T if s != t)
            assert abs(lhs - rhs) < 1e-6, (N, T, l, lhs, rhs)
print("(A) Ramanujan-sum Parseval verified at N = 12..36 (composite and prime-power), l = 1..6")

# ---------- (B) ----------
def vp(x, p):
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
def kappa(l, p): return p ** max(vp(l, p) - 1, 0)
def fold_injective(N, p, density=0.7):
    T = []
    for u0 in range(N // p):
        if random.random() < density: T.append(u0 + random.randrange(p) * (N // p))
    return T
for (p, a) in ((3, 3), (3, 4), (5, 2), (5, 3), (7, 2), (2, 5)):
    N = p ** a
    for _ in range(8):
        T = fold_injective(N, p); n = len(T)
        if n == 0: continue
        for l in range(1, 10):
            s = sum(abs(psum(T, N, l, c)) ** 2 for c in units(N))
            assert s <= kappa(l, p) * n * phi(N) + 1e-6, (N, T, l)
            if l == 1: assert abs(s - n * phi(N)) < 1e-6
print("(B) fold-injective T ⊆ ℤ/p^a: Σ_c|p_l|² ≤ κ_l n φ(N), κ_l = p^{max(v_p(l)−1,0)}; equality at l = 1  (p = 2,3,5,7)")

# ---------- (C) ----------
def newton_girard(j):
    E = [{(): Fraction(1)}]
    for k in range(1, j + 1):
        acc = {}
        for i in range(1, k + 1):
            sgn = Fraction((-1) ** (i - 1), k)
            for lam, c in E[k - i].items():
                mu = tuple(sorted(lam + (i,), reverse=True)); acc[mu] = acc.get(mu, Fraction(0)) + sgn * c
        E.append({l: c for l, c in acc.items() if c != 0})
    return E[j]
def G(j, n, p):
    tot = 0.0
    for lam, co in newton_girard(j).items():
        if lam == (1,) * j: continue
        a = lam.count(1); term = math.factorial(j) * abs(float(co)); ne = -(j - a) / 2
        for l in lam:
            if l == 1: continue
            if j / l >= 2: term *= kappa(l, p) ** (l / j); ne += 1 - l / j
            else: term *= kappa(l, p) ** 0.5; ne += 0.5
        tot += term * n ** ne
    return tot
def C(j, p):
    n = 3
    while G(j, n + 1, p) >= 1: n += 1
    return n
Cs = {p: {j: C(j, p) for j in range(3, 7)} for p in (2, 3, 5, 7)}
assert Cs[2][3] == 12 and all(Cs[p][3] == 12 for p in (3, 5, 7))
print("(C) C_p(j) = max mass of an exact zero at rung j on a fold-injective set in ℤ/p^a, any a:", Cs)

# ---------- (D) ----------
surv = {p: [n for n in range(3, 13) if math.comb(n, 3) % p == 0] for p in (2, 3, 5, 7, 11, 13)}
assert surv[2] == [4, 5, 6, 8, 9, 10, 12] and surv[3] == [9, 10, 11] and surv[5] == [5, 6, 7, 10, 11, 12]
for p in (13,): assert surv[p] == []
print("(D) digit 0 (Lucas): masses n ≤ 12 with p | C(n,3):", surv, "— empty once p > 12: rung 3 is trivial for p ≥ 13")

# ---------- (E) ----------
def exact_zero_e3(T, N, p):
    M = [0] * N
    for a, b, c in combinations(T, 3): M[(a + b + c) % N] += 1
    q = N // p
    return all(M[u] == M[(u + q) % N] for u in range(N))
def all_fold_injective(N, p):
    q = N // p
    for choice in product(range(p + 1), repeat=q):
        T = [u0 + (k - 1) * q for u0, k in enumerate(choice) if k > 0]
        if len(T) >= 3: yield T
for (p, a) in ((3, 2), (3, 3), (5, 2)):
    N = p ** a; cnt = 0; zeros = []
    for T in all_fold_injective(N, p):
        cnt += 1
        if exact_zero_e3(T, N, p): zeros.append(T)
    assert not zeros, (N, zeros[:3])
    print(f"(E) N = {N}: all {cnt} fold-injective T with |T| ≥ 3 — exact zeros of e₃: {len(zeros)}")
for (p, a, reps) in ((3, 4, 20000), (5, 3, 20000), (7, 2, 20000), (2, 6, 20000)):
    N = p ** a; z = 0; masses = set()
    for _ in range(reps):
        T = fold_injective(N, p, random.choice((0.3, 0.6, 0.9)))
        if len(T) < 3: continue
        masses.add(len(T))
        if exact_zero_e3(T, N, p): z += 1
    assert z == 0
    print(f"(E) N = {N}: {reps} random fold-injective T (masses {min(masses)}..{max(masses)}) — exact zeros: {z}")
# a p-gon is NOT fold-injective and does vanish at rungs < p: the hypothesis is needed
N, p = 27, 3; gon = [0, 9, 18]
assert abs(psum(gon, N, 1, 1)) < 1e-9
M2 = [0] * N
for a, b in combinations(gon, 2): M2[(a + b) % N] += 1
assert all(M2[u] == M2[(u + 9) % N] for u in range(N))   # e₂(3-gon) = 0
print("(E) control: the 3-gon {0,9,18} ⊆ ℤ/27 has e₁ = e₂ = 0 — fold-injectivity is the right hypothesis")
print("OK")
