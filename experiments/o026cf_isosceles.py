"""O026 §96 — the last non-geometric step of the 2-power proof is an ultrametric triangle.

In the shadow ring F₂[w]/(w^h), w = 1 + x (the 2-adic tree of addresses; v = depth), Newton mod 2 reads
        e₃ = e₁·(1 + e₂) + (1 + σ₃)e₁ + e₁³ ,
three sides of a triangle whose lengths are the depths v(·). For n ≡ 0 (mod 4): 1 + e₂ is a unit (augmentation 1 + C(n,2) odd),
so v(first side) = v(e₁); (1+σ₃) raises depth (v((1+σ₃)w^j) = j + 2^{v₂(j)} > j); and v(e₁³) = 3v(e₁) > v(e₁) because n even
makes v(e₁) ≥ 1. One side strictly shortest ⟹ by the ultrametric isosceles rule v(e₃) = v(e₁) < ∞ ⟹ e₃ ≠ 0. This is the mass
law n ≢ 0 (mod 4) of §77, which kills (6,6), read as geometry. (n ≡ 1, 3 (mod 4) are Kummer and the sieve.)
"""
import itertools, random, numpy as np
random.seed(96)
def mulmod2(a, b, h):
    out = np.zeros(h, dtype=np.int64)
    for i in np.nonzero(a)[0]: out[(np.arange(h) + i) % h] ^= b
    return out & 1
def val(a, h):                      # depth = order of vanishing at x = 1; Lucas: digit j is #{u ∈ supp : j ⊆ u} mod 2
    for j in range(h):
        if sum(1 for u in np.nonzero(a)[0] if (u & j) == j) % 2: return j
    return h
def esym_mod2(S, h, k):
    v = np.zeros(h, dtype=np.int64)
    for X in itertools.combinations(S, k): v[sum(X) % h] ^= 1
    return v
def sigma3(a, h):
    out = np.zeros(h, dtype=np.int64)
    for u in np.nonzero(a)[0]: out[(3 * u) % h] ^= 1
    return out
# (1+σ3) raises depth: v((1+σ3) w^j) = j + 2^{v2(j)}
for h in (16, 32):
    for j in range(1, h):
        wj = np.zeros(h, dtype=np.int64); wj[0] = 1
        base = np.array([1, 1] + [0] * (h - 2), dtype=np.int64)     # w = 1 + x
        for _ in range(j): wj = mulmod2(wj, base, h)
        assert val(wj ^ sigma3(wj, h), h) == j + (j & -j), (h, j)
for h in (16, 32):
    for n in (8, 12, 16):
        for _ in range(60):
            S = random.sample(range(h), n)
            e1, e2, e3 = esym_mod2(S, h, 1), esym_mod2(S, h, 2), esym_mod2(S, h, 3)
            E = e2.copy(); E[0] ^= 1
            s1, s2, s3 = mulmod2(e1, E, h), e1 ^ sigma3(e1, h), mulmod2(mulmod2(e1, e1, h), e1, h)
            assert np.array_equal(e3, s1 ^ s2 ^ s3)
            v1, v2, v3 = val(s1, h), val(s2, h), val(s3, h)
            assert val(E, h) == 0 and v1 == val(e1, h) and v2 > v1 and v3 > v1 and val(e3, h) == v1 < h
print("isosceles: for n ≡ 0 (mod 4) the triangle e₁(1+e₂), (1+σ₃)e₁, e₁³ has a unique shortest side, so v(e₃) = v(e₁) < ∞ (h = 16, 32)")
print("OK")
