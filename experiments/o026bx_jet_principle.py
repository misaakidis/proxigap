"""O026 §87 — the jet principle and the odd-phase statement: silence propagates down the tower, and no set is silent at
an odd prime (proved: propagation, the mass law p ∤ n, digits 0–2 in closed form; conjectured: termination).

Rings.  G_m = ℤ/p^m,  F_p[G_m] = F_p[λ]/(λ^{p^m}), λ = 1 − x, a chain ring.  σ_k : x ↦ x^k (p ∤ k) are automorphisms,
F : g ↦ g^p is the Frobenius, and power sums obey p_k = σ_k(f) for p ∤ k and p_{pk} = p_k^p.
Jet principle.  For m ≤ a−1 the map ζ ↦ x is a ring map ℤ[ζ_{p^a}] → F_p[G_m], because Φ_{p^a}(x) ≡ p ≡ 0 there.
Hence e_3(T) = 0 in ℤ[ζ_{p^a}] forces e_3(T mod p^m) = 0 in F_p[G_m] for every m ≤ a−1; at m = a−1 the reduction of a
fold-injective T is a SET.  For p ≥ 5, Newton gives 6 e_3 = Φ(f) := f³ − 3 f σ_2(f) + 2 σ_3(f) with f = e_1, so silence
is a property of f alone; Φ commutes with F, so a silent f has a silent fold F(f).
Mass law.  v_λ(f) ≥ 1 (i.e. p | n) makes the three terms of Φ(f) have distinct valuations 3v, 2v, v: Φ(f) ≠ 0.
Digits (p ≥ 5, f = n + a_1 λ + a_2 λ² + …, a_j = (−1)^j Σ_s C(s, j)):  digit 0: n(n−1)(n−2);  digit 1: 3a_1(n−1)(n−2), automatic;
digit 2: 3(n−2)[a_1² + a_1 + (n−3) a_2].
"""
import itertools, math, random
import numpy as np
random.seed(87)

def gr(N, p, coeffs):                      # element of F_p[Z/N] as a length-N vector mod p
    v = np.zeros(N, dtype=np.int64)
    for u, c in coeffs: v[u % N] = (v[u % N] + c) % p
    return v
def mul(a, b, N, p): return np.rint(np.fft.ifft(np.fft.fft(a) * np.fft.fft(b)).real).astype(np.int64) % p
def sigma(a, k, N): 
    out = np.zeros_like(a)
    for u in range(N): out[(k * u) % N] = (out[(k * u) % N] + a[u])
    return out
def lam_digits(a, N, p, K):                # coefficients of Σ_u a_u (1−λ)^u mod λ^K, mod p
    return [sum(int(a[u]) * math.comb(u, j) * (-1) ** j for u in range(N)) % p for j in range(K)]

for p, m in ((5, 3), (7, 2), (11, 2)):
    N = p ** m
    for _ in range(30):
        n = random.randint(3, 14); S = random.sample(range(N), n)
        f = gr(N, p, [(s, 1) for s in S])
        # (i) Newton in F_p[G]: 6 e_3 = f^3 - 3 f σ_2 f + 2 σ_3 f
        e3 = gr(N, p, [(sum(X), 1) for X in itertools.combinations(S, 3)])
        Phi = (mul(mul(f, f, N, p), f, N, p) - 3 * mul(f, sigma(f, 2, N), N, p) + 2 * sigma(f, 3, N)) % p
        assert np.array_equal(Phi, (6 * e3) % p)
        # (ii) Frobenius: F(f) = σ_p(f) (the fold) and p_{pk} = p_k^p; Φ commutes with F
        Ff = f.copy()
        for _ in range(p - 1): Ff = mul(Ff, f, N, p)
        assert np.array_equal(Ff, sigma(f, p, N) % p)
        PhiF = (mul(mul(Ff, Ff, N, p), Ff, N, p) - 3 * mul(Ff, sigma(Ff, 2, N), N, p) + 2 * sigma(Ff, 3, N)) % p
        FPhi = Phi.copy()
        for _ in range(p - 1): FPhi = mul(FPhi, Phi, N, p)
        assert np.array_equal(PhiF, FPhi)
        # (iii) the digits of Φ(f): closed forms
        a = lam_digits(f, N, p, 3); d = lam_digits(Phi, N, p, 3)
        assert d[0] == n * (n - 1) * (n - 2) % p
        assert d[1] == 3 * a[1] * (n - 1) * (n - 2) % p
        assert d[2] == 3 * (n - 2) * (a[1] ** 2 + a[1] + (n - 3) * a[2]) % p
        # (iv) mass law: p | n  ⇒  Φ(f) ≠ 0 (valuations 3v, 2v, v distinct)
        if n % p == 0: assert Phi.any()
print("(i)–(iv) Newton in F_p[G], Frobenius commutation, digit closed forms, mass law: verified at p = 5, 7, 11")

# (v) the jet principle: Φ_{p^a}(x) ≡ 0 in F_p[x]/(x^{p^m} − 1) for m ≤ a−1  (so ζ ↦ x is a ring map ℤ[ζ_{p^a}] → F_p[ℤ/p^m])
for p, a in ((3, 4), (5, 3), (2, 5)):
    for m in range(1, a):
        N = p ** m
        phi = np.zeros(N, dtype=np.int64)
        for i in range(p): phi[(i * p ** (a - 1)) % N] += 1
        assert not np.any(phi % p)
print("(v) Φ_{p^a}(x) ≡ 0 in F_p[ℤ/p^m] for m ≤ a−1: the jet principle's ring map exists (p = 2, 3, 5)")

# (vi) termination, the odd-phase statement: no set of size ≥ 3 is silent in F_p[ℤ/p^m]  — exhaustive at N = 9 (all), 25 (k ≤ 6), 27 (k ≤ 6)
def silent(S, N, p):
    M = np.zeros(N, dtype=np.int64)
    for X in itertools.combinations(S, 3): M[sum(X) % N] += 1
    return not np.any(M % p)
for N, p, kmax in ((9, 3, 9), (25, 5, 6), (27, 3, 6)):
    for k in range(3, kmax + 1):
        for S in itertools.combinations(range(N), k): assert not silent(S, N, p)
# contrast at p = 2: silent sets exist (phase members)
assert silent([0, 2, 4, 8, 10, 12], 16, 2)
print("(vi) no silent set at N = 9 (all sizes), 25 (≤ 6), 27 (≤ 6); at p = 2 the set {0,2,4,8,10,12} ⊆ ℤ/16 is silent")
print("OK")
