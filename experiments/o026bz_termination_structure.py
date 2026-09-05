"""O026 §89 — the structure of silence at an odd prime: what a proof of termination must exclude.

(A) p = 3: multiplicities beyond mod 3 matter. (1 + t x^u)^a = (1 + t x^u)^{a₀}(1 + t³x^{3u})^{a₁}, a = a₀ + 3a₁, so
    e₃(multiset) = e₃(a mod 3) + Σ_u ⌊a_u/3⌋ x^{3u} in F₃[G]. This is exactly why (3,3,4) is silent mod 9: with the two
    triple classes r₀, r₁ and the doubled pair u, v: {3r₀, 3r₁} = {2u+v, u+2v}.  For p ≥ 5 only a mod p matters.
(B) Level-1 classification. The silent multiplicity functions a: ℤ/p → F_p (Φ(f) = 0 for p ≥ 5; e₃ = 0 for p = 3),
    up to r ↦ ur + s:  p = 3: only the trivial ones (n·δ with n ∈ {1,2}, δ + δ');  p = 5: trivial + (1,1,2,3,4) [n ≡ 1,
    f = 1 + μ³ − μ⁴] + (1,1,3,4,3) [n ≡ 2];  p = 7: trivial + (2,2,6,5,4,5,6) [n ≡ 2].
(C) Leading-digit laws (p ≥ 5). Write f = n + g, w = v(g) ≥ 1. Then Φ(f) ≡ g_w·L_n(w)·μ^w + O(μ^{w+1}) with
    L₁(w) = 2·3^w − 3·2^w  and  L₂(w) = 2(3^w − 3·2^w + 3).  So a silent f with n ≡ 1 has (3/2)^{w−1} ≡ 1 (mod p), and
    with n ≡ 2 has 3^w − 3·2^w + 3 ≡ 0; w = 1 is always allowed, which is where all the level-1 examples sit.
(D) Level-2 dichotomy (p ≥ 5). A fibre F ⊆ ℤ/p of size < p has e₁, e₂, e₃ units in F_p[μ]/(μ^p) (their augmentations
    C(|F|,k) are nonzero mod p); the full fibre ℤ/p has e₁ = ν, e₂ = −ν/2, e₃ = ν/3 with ν = μ^{p−1} = Σ_u z^u the
    socle element (ν² = 0, ν·g = ε(g)ν). So in the level-2 system single-term groups of small fibres are units and
    kill; every term with two full fibres vanishes; terms with one full fibre live in the socle.
"""
import itertools, math, numpy as np, sys
# ---------- (A) ----------
def e3_multiset(counts, N, p):
    P = [np.zeros(N, dtype=np.int64) for _ in range(4)]; P[0][0] = 1
    for u, a in counts.items():
        B = [math.comb(a, k) % p for k in range(4)]
        Q = [np.zeros(N, dtype=np.int64) for _ in range(4)]
        for k in range(4):
            for l in range(k + 1):
                if B[l]: Q[k] = (Q[k] + B[l] * np.roll(P[k - l], (l * u) % N)) % p
        P = Q
    return P[3]
import random; random.seed(89)
for _ in range(200):
    N = 27; counts = {u: random.randint(0, 8) for u in random.sample(range(N), random.randint(1, 6))}
    lhs = e3_multiset(counts, N, 3)
    rhs = e3_multiset({u: a % 3 for u, a in counts.items() if a % 3}, N, 3)
    for u, a in counts.items(): rhs[(3 * u) % N] = (rhs[(3 * u) % N] + a // 3) % 3
    assert np.array_equal(lhs, rhs)
# the (3,3,4) structure: T0 = r0 (x3), T1 = r1 (x3), T2 = {u,u,v,v} mod 9 is silent iff {3r0,3r1} = {2u+v, u+2v}
sil = 0; law = 0
for r0 in range(9):
    for r1 in range(9):
        for u, v in itertools.combinations(range(9), 2):
            silent = not np.any(e3_multiset({r0: 3, r1: 3, u: 2, v: 2}, 9, 3)) if len({r0, r1, u, v}) == 4 else False
            pred = len({r0, r1, u, v}) == 4 and {(3 * r0) % 9, (3 * r1) % 9} == {(2 * u + v) % 9, (u + 2 * v) % 9}
            sil += silent; law += (silent == pred)
            assert silent == pred
print(f"(A) p=3: e3(multiset) = e3(a mod 3) + Σ⌊a/3⌋x^{{3u}} verified; (3,3,4)-type silence mod 9 ⟺ {{3r0,3r1}} = {{2u+v,u+2v}} ({sil} silent structures)")
# ---------- (B) ----------
def canon(a, p):
    best = None
    for u in range(1, p):
        for s in range(p):
            b = tuple(int(a[((r - s) * pow(u, -1, p)) % p]) for r in range(p))
            if best is None or b < best: best = b
    return best
def level1_orbits(p):
    A = np.array(list(itertools.product(range(p), repeat=p)), dtype=np.int64)
    def conv(X, Y):
        out = np.zeros_like(X)
        for r in range(p): out += X[:, r:r + 1] * np.roll(Y, r, axis=1)
        return out % p
    def dil(X, k):
        out = np.zeros_like(X)
        for r in range(p): out[:, (k * r) % p] = X[:, r]
        return out
    if p >= 5:
        Phi = (conv(conv(A, A), A) - 3 * conv(A, dil(A, 2)) + 2 * dil(A, 3)) % p
        sil = A[~Phi.any(axis=1)]
    else:
        sil = np.array([a for a in A if not np.any(e3_multiset({r: int(a[r]) for r in range(p) if a[r]}, p, p))])
    sil = sil[sil.any(axis=1)]
    return sorted(set(canon(a, p) for a in sil))
def trivial(a, p):
    supp = [r for r in range(p) if a[r]]
    return (len(supp) == 1 and a[supp[0]] in (1, 2)) or (len(supp) == 2 and all(a[r] == 1 for r in supp))
orb = {p: level1_orbits(p) for p in (3, 5, 7)}
nontriv = {p: [a for a in orb[p] if not trivial(a, p)] for p in orb}
assert nontriv[3] == [] and sorted(nontriv[5]) == [(1, 1, 2, 3, 4), (1, 1, 3, 4, 3)] and nontriv[7] == [(2, 2, 6, 5, 4, 5, 6)]
def mu(a, p): return [sum(a[r] * math.comb(r, j) * (-1) ** j for r in range(p)) % p for j in range(p)]
assert mu((1, 1, 2, 3, 4), 5) == [1, 0, 0, 1, 4]
print("(B) level-1 silent orbits: p=3 trivial only; p=5 trivial + (1,1,2,3,4) [= 1 + μ³ − μ⁴] + (1,1,3,4,3); p=7 trivial + (2,2,6,5,4,5,6)")
# ---------- (C) ----------
def polymul(a, b, p):
    out = [0] * p
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j < p: out[i + j] = (out[i + j] + x * y) % p
    return out
def sig(k, g, p):
    s = [0] * p
    for j in range(1, p): s[j] = (-math.comb(k, j) * (-1) ** j) % p
    out = [0] * p; powr = [1] + [0] * (p - 1)
    for j in range(p):
        out = [(o + g[j] * q) % p for o, q in zip(out, powr)]; powr = polymul(powr, s, p)
    return out
for p in (5, 7, 11, 13):
    for w in range(1, p):
        for n in (1, 2):
            f = [0] * p; f[0] = n; f[w] = 1
            Phi = [(x - 3 * y + 2 * z) % p for x, y, z in zip(polymul(polymul(f, f, p), f, p), polymul(f, sig(2, f, p), p), sig(3, f, p))]
            assert all(Phi[j] == 0 for j in range(w))
            L = (2 * pow(3, w, p) - 3 * pow(2, w, p)) % p if n == 1 else (2 * (pow(3, w, p) - 3 * pow(2, w, p) + 3)) % p
            assert Phi[w] == L, (p, w, n, Phi[w], L)
for p in (5, 7):
    for a in nontriv[p]:
        m = mu(a, p); n = m[0]; w = next(j for j in range(1, p) if m[j])
        assert (pow(3 * pow(2, -1, p), w - 1, p) == 1) if n == 1 else ((pow(3, w, p) - 3 * pow(2, w, p) + 3) % p == 0)
print("(C) leading-digit laws L₁(w) = 2·3^w − 3·2^w, L₂(w) = 2(3^w − 3·2^w + 3) verified at p = 5, 7, 11, 13; the nontrivial orbits obey them")
# ---------- (D) ----------
for p in (5, 7, 11):
    nu = [0] * p; nu[p - 1] = 1                                    # μ^{p-1}
    z = [1] + [0] * (p - 1); z[1] = p - 1                          # z = 1 − μ
    def zpow(u):
        out = [1] + [0] * (p - 1)
        for _ in range(u % p): out = polymul(out, z, p)
        return out
    def esym(F, k):
        out = [0] * p
        for Y in itertools.combinations(F, k):
            out = [(o + q) % p for o, q in zip(out, zpow(sum(Y)))]
        return out
    full = list(range(p))
    assert esym(full, 1) == nu
    assert esym(full, 2) == [(-pow(2, -1, p) * v) % p for v in nu]
    assert esym(full, 3) == [(pow(3, -1, p) * v) % p for v in nu]
    for _ in range(30):
        F = random.sample(range(p), random.randint(3, p - 1))
        for k in (1, 2, 3): assert esym(F, k)[0] == math.comb(len(F), k) % p != 0     # unit: nonzero constant term
    assert polymul(nu, nu, p) == [0] * p
print("(D) level-2 dichotomy: fibres of size < p have unit e₁,e₂,e₃; the full fibre has (e₁,e₂,e₃) = (1, −1/2, 1/3)·ν, ν² = 0  (p = 5, 7, 11)")
print("OK")
