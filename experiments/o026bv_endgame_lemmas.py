"""O026 §85 — two uniform endgame lemmas at an odd prime, and the p = 5 patterns (0,1,1,5,5), (0,1,5,5,1) killed.

Lemma A (root-of-unity counting).  X ⊆ ℤ/p^m, e_k(X) a root of unity  ⟹  C(|X|, k) ≡ 1 (mod p).
    (Apply ℤ[y] → 𝔽_p, y ↦ 1, to e_k(X) − u = 0.)   At p = 2 this is weak (15 ≡ 1); at odd p it is a kill.
Lemma B (unit relation bounds a modulus).  If at an embedding  1 = |u₁ ḡ + u₂ |g|²|  with u₁, u₂ roots of unity, then
    φ^{−1} ≤ |g| ≤ φ  (φ the golden ratio), while the mean identity forces |e₁(X)|² ≥ |X| at some embedding.

Pattern (0,1,1,5,5): ρ = 1 reads y x₁x₂ e₁(B) + y² e₁(B) e₂(C) = 0, so e₂(C) = −y^{−1}x₁x₂ is a root of unity with |C| = 5:
    C(5,2) = 10 ≢ 1 (mod 5).  Dead by Lemma A.
Pattern (0,1,5,5,1): ρ = 1, 4 give e₃(B) = −x₁ e₁(B)e₁(C), e₃(C) = −x₄ e₁(B)e₁(C); duality turns e₂(B), e₂(C) into
    −y^{ΣB}x₁* β*γ*, −y^{ΣC}x₄* β*γ*; substituting in ρ = 2, 3 and dividing by β*, γ* gives 1 = |u γ* + u' |γ|²| and the
    same for β, so |β|² ≤ φ² < 5 at every embedding — against the mean identity Σ_c|β(c)|² = 5φ(M).  Dead by Lemma B.

The harness (i) regenerates the group/carry tables of every remaining pattern at p = 3, 5 from the decomposition of §84,
(ii) applies Lemma A mechanically to binomial groups whose other factors are units, (iii) checks the identities used
(duality on 5-sets, the mean identity, the unit status of e_k of a k-set), and (iv) prints the open systems.
"""
import cmath, itertools, math, random
random.seed(85)

def carry_groups(a, p):
    classes = [r for r in range(p) if a[r] > 0]; G = {}
    for R in itertools.combinations_with_replacement(classes, 3):
        if any(R.count(r) > a[r] for r in set(R)): continue
        G.setdefault(sum(R) % p, []).append((R, sum(R) // p))
    return G
def term(R, c, a):
    fac = []
    for r in sorted(set(R)):
        k = R.count(r)
        fac.append(f"u{r}" if a[r] == k else f"e{k}(T{r})")   # e_k of a k-set is a unit y^{ΣX}
    return ("y^%d·" % c if c else "") + "·".join(fac)
def units_only(R, a):
    return all(a[r] == R.count(r) for r in set(R))

patterns = {5: [(1,1,2,3,4), (0,1,1,5,5), (0,1,5,5,1), (1,1,3,4,3)],
            3: [(1,4,4), (2,2,5), (3,3,3), (1,3,6), (3,3,4), (1,2,8), (1,3,7), (1,4,6), (1,5,5), (2,2,7), (2,3,6), (2,4,5), (3,3,5), (3,4,4)]}
killed_A = {}
for p, pats in patterns.items():
    for a in pats:
        G = carry_groups(a, p); kills = []
        for rho, terms in G.items():
            if len(terms) != 2: continue
            (R1, c1), (R2, c2) = terms
            # binomial: T1 + T2 = 0. If T1 is units-only and T2 = units × one e_k(X) with |X| = a_r > k, then e_k(X) is a root of unity.
            for (Ru, cu), (Rv, cv) in ((terms[0], terms[1]), (terms[1], terms[0])):
                if not units_only(Ru, a): continue
                non = [(r, Rv.count(r)) for r in set(Rv) if a[r] != Rv.count(r)]
                if len(non) == 1:
                    r, k = non[0]
                    if math.comb(a[r], k) % p != 1: kills.append((rho, r, k, math.comb(a[r], k) % p))
            # binomial with a common unit-free factor: divide it out first
            common = set(R1) & set(R2)
            for r in common:
                if a[r] != R1.count(r) and R1.count(r) == R2.count(r):
                    Ru = tuple(x for x in R1 if x != r); Rv = tuple(x for x in R2 if x != r)
                    for (S1, S2) in ((Ru, Rv), (Rv, Ru)):
                        if all(a[x] == S1.count(x) for x in set(S1)):
                            non = [(x, S2.count(x)) for x in set(S2) if a[x] != S2.count(x)]
                            if len(non) == 1 and math.comb(a[non[0][0]], non[0][1]) % p != 1:
                                kills.append((rho, non[0][0], non[0][1], math.comb(a[non[0][0]], non[0][1]) % p))
        killed_A[(p, a)] = kills
        status = "KILLED by Lemma A" if kills else "open"
        print(f"p={p} pattern {a}: {status}" + (f" (ρ={kills[0][0]}: e_{kills[0][2]}(T{kills[0][1]}) is a root of unity, C({a[kills[0][1]]},{kills[0][2]}) ≡ {kills[0][3]} mod {p})" if kills else ""))
        if not kills:
            for rho in sorted(G): print(f"      ρ={rho}: " + " + ".join(term(R, c, a) for R, c in G[rho]) + " = 0")
assert killed_A[(5, (0,1,1,5,5))]
# (iii) identities used: duality on k-sets, unit e_k of a k-set, mean identity; Lemma B's interval
def esym(S, M, k, c):
    z = [cmath.exp(2j*math.pi*((t*c) % M)/M) for t in S]
    return sum(math.prod(z[i] for i in I) for I in itertools.combinations(range(len(z)), k))
M = 125
for _ in range(50):
    B = random.sample(range(M), 5); s = sum(B) % M
    for c in (1, 2, 7):
        y = cmath.exp(2j*math.pi*c/M)
        assert abs(esym(B, M, 3, c) - y**s * esym(B, M, 2, c).conjugate()) < 1e-9        # e3 = y^{ΣB} e2*
        assert abs(esym(B, M, 5, c) - y**s) < 1e-9                                        # e5 of a 5-set is a unit
    if len({b % 25 for b in B}) == 5:                                                     # fold-injective: flat
        assert abs(sum(abs(esym(B, M, 1, c))**2 for c in range(1, M) if c % 5) - 5 * 100) < 1e-6
phi = (1 + 5 ** 0.5) / 2
for _ in range(2000):
    g = random.uniform(0, 3); t1, t2 = random.uniform(0, 2*math.pi), random.uniform(0, 2*math.pi)
    if abs(abs(cmath.exp(1j*t1) * g + cmath.exp(1j*t2) * g*g) - 1) < 1e-3: assert 1/phi - 1e-2 <= g <= phi + 1e-2
# Lemma C: for a fold-injective 2-set D ⊆ ℤ/3^m with difference d, Σ_{c unit} |e₁(D)(c)|^{−2} = (M/3g) φ(M), g = gcd(d, M).
for M in (27, 81):
    phi = M - M // 3
    for d in range(1, M):
        if (3 * d) % M == 0: continue
        S = sum(1 / abs(1 + cmath.exp(2j * math.pi * c * d / M)) ** 2 for c in range(1, M) if c % 3)
        assert abs(S - M * phi / (3 * math.gcd(d, M))) < 1e-6
# hence e₁(X)e₁(D) ∈ μ forces |X| φ(M) = Σ|e₁(X)|² = Σ|e₁(D)|^{−2} = (M/3g) φ(M): |X| is a power of 3. Pattern (1,2,8) is dead.
assert not any(8 == 3 ** j for j in range(10))
print("Lemma C: Σ_c |e₁(D)|^{-2} = (M/3g) φ(M) on fold-injective 2-sets in ℤ/3^m; pattern (1,2,8) at p = 3 is dead (8 is not a power of 3)")
print("identities: duality e3 = y^{ΣB}e2* and e5 = y^{ΣB} on 5-sets, flatness Σ|e1|² = 5φ(M), Lemma B's interval [φ^{-1}, φ]: verified")
print("OK")
