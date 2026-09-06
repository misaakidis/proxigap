"""O026 §94 — the parity sieve: a uniform elementary constraint on every pair equation at every rung, 2-power conductors.

Every pair equation (E_j), (O_j) of §80(a) is Σ_r y^{shift(r)} e_r(A) e_{j−r}(B) = 0 in ℤ[y], y = ζ_h: a vanishing sum of
K = Σ_r C(p₁,r)C(p₂,j−r) roots of unity of 2-power order with coefficients +1. By Rédei–de Bruijn–Lam–Leung its exponents
split into antipodal pairs {d, d+h/2}, each of even total for h ≥ 4. Hence
    (a) K is even,  and  (b) the exponent total  T = Σ_r [shift(r)·C(p₁,r)C(p₂,j−r) + C(p₁−1,r−1)C(p₂,j−r)·ΣA + C(p₁,r)C(p₂−1,j−r−1)·ΣB]
        is even — a condition on the split (p₁,p₂) and the parities of ΣA, ΣB only.
Rung 3 check: the sieve kills every (3,m) split — §79's digit-1 kills (3,3), (3,7), (7,3) and more, with no digits — and
leaves (4,6), (5,5) among masses ≡ 2 mod 4, which §§78, 92 remove. At rung 4 it leaves 233 splits below the crude mass bound 57.
"""
from math import comb
def c(n, k): return comb(n, k) if 0 <= k <= n else 0
def survives(j, p1, p2, sA, sB):
    for parity in (j % 2, (j + 1) % 2):
        K = T = 0
        for r in range(j + 1):
            if r % 2 != parity: continue
            m = c(p1, r) * c(p2, j - r)
            if m == 0: continue
            shift = (j - r) // 2 if parity == j % 2 else (j - r - 1) // 2
            K += m; T += shift * m + c(p1 - 1, r - 1) * c(p2, j - r) * sA + c(p1, r) * c(p2 - 1, j - r - 1) * sB
        if K and (K % 2 or T % 2): return False
    return True
def alive(j, nmax):
    out = []
    for n in range(j + 4, nmax + 1):
        if (n & j) == j: continue                                  # Kummer: digit 0 of e_j is C(n,j)
        for p1 in range(3, n - 2):
            p2 = n - p1
            if p2 < 3 or p1 > p2: continue
            if any(survives(j, p1, p2, sA, sB) for sA in (0, 1) for sB in (0, 1)): out.append((p1, p2))
    return out
r3 = alive(3, 12)
assert (3, 3) not in r3 and (3, 7) not in r3 and (4, 6) in r3 and (5, 5) in r3
assert [s for s in r3 if (s[0] + s[1]) % 4 == 2] == [(4, 6), (5, 5)]        # with the mass law n ≡ 2 (mod 4)
print("rung 3: sieve + Kummer leave", r3, "; with the mass law n ≡ 2 (mod 4):", [s for s in r3 if (s[0] + s[1]) % 4 == 2])
# with BOTH pair equations the sieve kills every (3,m) split at rung 3 (§91's single-equation parity gave only m ≡ 3 mod 4)
for m in range(3, 40):
    assert not any(survives(3, 3, m, sA, sB) for sA in (0, 1) for sB in (0, 1))
print("rung 3: every (3,m) split, m = 3..39, dies under the two-equation sieve")
r4 = alive(4, 57); print(f"rung 4: {len(r4)} splits survive Kummer + parity below the crude mass bound 57; smallest: {r4[:8]}")
# numerical sanity: the exponent-total formula against a direct count on random halves (rung 3 and 4, h = 16)
import random, itertools; random.seed(94)
h = 16
for j in (3, 4):
    for _ in range(40):
        p1, p2 = random.randint(3, 6), random.randint(3, 6)
        A = random.sample(range(h), p1); B = random.sample(range(h), p2)
        for parity in (j % 2, (j + 1) % 2):
            K = T = 0
            for r in range(j + 1):
                if r % 2 != parity or r > p1 or j - r > p2: continue
                shift = (j - r) // 2 if parity == j % 2 else (j - r - 1) // 2
                for X in itertools.combinations(A, r):
                    for Y in itertools.combinations(B, j - r): K += 1; T += shift + sum(X) + sum(Y)
            Kf = sum(c(p1, r) * c(p2, j - r) for r in range(j + 1) if r % 2 == parity)
            Tf = sum(((j - r) // 2 if parity == j % 2 else (j - r - 1) // 2) * c(p1, r) * c(p2, j - r) + c(p1 - 1, r - 1) * c(p2, j - r) * sum(A) + c(p1, r) * c(p2 - 1, j - r - 1) * sum(B) for r in range(j + 1) if r % 2 == parity)
            assert K == Kf and T == Tf
print("term-count and exponent-total formulas verified against direct enumeration (rungs 3, 4)")
print("OK")
