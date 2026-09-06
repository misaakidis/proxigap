"""O026 §90 — silence is a triangular digit system; level 1 is unobstructed; level 2 classified at p = 5 (termination for all sizes).

Ring R = F_p[μ]/(μ^K), K = p^m, μ = 1 − x, p ≥ 5; σ_k(μ) = 1 − (1−μ)^k = kμ + O(μ²); Φ(f) = f³ − 3fσ₂(f) + 2σ₃(f) = 6e₃.
THEOREM (digit system). Write f = n + g, g = Σ_{k≥1} g_k μ^k. The coefficient of μ^k in Φ(f) is
        L_n(k)·g_k + R_k(g_1, …, g_{k−1}),     L_n(k) = 3n(n−1) − 3n·2^k + 2·3^k   (mod p),
because the linear part of Φ at n is ℒ_n = 3n(n−1) − 3nσ₂ + 2σ₃, triangular with diagonal L_n(k), and the quadratic and
cubic parts feed digit k only from lower digits. Hence silent f with constant term n are produced digit by digit: forced
where L_n(k) ≠ 0, free where L_n(k) = 0 subject to the consistency R_k = 0.  Zeros: n = 1 ⟺ (3/2)^{k−1} = 1;
n = 2 ⟺ 3^k − 3·2^k + 3 = 0.  At rung j the same holds with L(k) an exponential polynomial Σ_ℓ c_ℓ ℓ^k.
Level 1 (K = p): unobstructed — every free-digit choice is silent; #silent = p^{|K₁|} + p^{|K₂|}: 50, 56, 1342, 2366 at
p = 5, 7, 11, 13.  Level 2 (K = p²): obstructed; complete enumeration by depth-first search over the free digits.
At p = 5: 3125 (n ≡ 1) + 46875 (n ≡ 2) silent functions on ℤ/25; the only 0/1 ones are δ_u and δ_u + δ_v.
So NO SET OF ANY SIZE ≥ 3 IS SILENT IN F_5[ℤ/25]: termination at level 2, p = 5, without a mass bound.
"""
import itertools, math, sys, time
t0 = time.time()
def make(p, m):
    K = p ** m
    def polymul(a, b):
        out = [0] * K
        for i, x in enumerate(a):
            if x == 0: continue
            for j, y in enumerate(b):
                if i + j >= K: break
                out[i + j] = (out[i + j] + x * y) % p
        return out
    sk = {}
    for k in (2, 3):
        s = [0] * K
        for j in range(1, K): s[j] = (-math.comb(k, j) * (-1) ** j) % p
        pw = [[1] + [0] * (K - 1)]
        for j in range(1, K): pw.append(polymul(pw[-1], s))
        sk[k] = pw
    def sig(k, g):
        out = [0] * K
        for j in range(K):
            if g[j]: out = [(o + g[j] * q) % p for o, q in zip(out, sk[k][j])]
        return out
    def Phi(f):
        return [(x - 3 * y + 2 * z) % p for x, y, z in zip(polymul(polymul(f, f), f), polymul(f, sig(2, f)), sig(3, f))]
    L = lambda n, k: (3 * n * (n - 1) - 3 * n * pow(2, k, p) + 2 * pow(3, k, p)) % p
    return K, polymul, sig, Phi, L
# (1) the triangular structure: digit k of Phi(n+g) is L_n(k) g_k + R_k(lower), checked by perturbing digit k
import random; random.seed(90)
for p, m in ((5, 1), (7, 1), (5, 2), (11, 1)):
    K, polymul, sig, Phi, L = make(p, m)
    for _ in range(40):
        n = random.choice((1, 2)); k = random.randint(1, K - 1)
        g = [0] * K; g[0] = n
        for j in range(1, k): g[j] = random.randrange(p)
        base = Phi(g)
        for v in range(1, p):
            h = g[:]; h[k] = v; Ph = Phi(h)
            assert all(Ph[j] == base[j] for j in range(k))                    # lower digits untouched
            assert Ph[k] == (base[k] + L(n, k) * v) % p                        # digit k linear in g_k with slope L_n(k)
print("(1) digit k of Φ(n+g) = L_n(k)·g_k + R_k(lower), L_n(k) = 3n(n−1) − 3n·2^k + 2·3^k: verified at p = 5, 7, 11, levels 1–2")
# (2) level 1 unobstructed
def solve_all(p, m, n, limit=None):
    K, polymul, sig, Phi, L = make(p, m)
    sols = []
    def rec(f, k):
        if k == K:
            if not any(Phi(f)): sols.append(f[:])
            return
        R = Phi(f)[k]
        if L(n, k):
            f[k] = (-R * pow(L(n, k), -1, p)) % p; rec(f, k + 1); f[k] = 0
        else:
            if R: return
            for v in range(p):
                f[k] = v; rec(f, k + 1)
            f[k] = 0
    f = [0] * K; f[0] = n; rec(f, 1)
    return K, sols
for p in (5, 7, 11, 13):
    K, _, _, _, L = make(p, 1)
    free = {n: [k for k in range(1, K) if L(n, k) == 0] for n in (1, 2)}
    counts = {n: len(solve_all(p, 1, n)[1]) for n in (1, 2)}
    assert counts == {n: p ** len(free[n]) for n in (1, 2)}, (p, free, counts)
    print(f"(2) p={p} level 1: free digits {free[1]} / {free[2]} → {counts[1]} + {counts[2]} silent functions, unobstructed")
# (3) level 2 at p = 5: full classification and termination for all set sizes
def to_function(f, p, K):
    c = [0] * K
    for j, fj in enumerate(f):
        if fj:
            for i in range(j + 1): c[i] = (c[i] + fj * math.comb(j, i) * (-1) ** i) % p
    return c
p = 5; K, sols1 = solve_all(p, 2, 1); _, sols2 = solve_all(p, 2, 2)
assert len(sols1) == 3125 and len(sols2) == 46875
zero_one = []
for n, sols in ((1, sols1), (2, sols2)):
    for f in sols:
        c = to_function(f, p, K)
        if set(c) <= {0, 1}: zero_one.append(tuple(u for u in range(K) if c[u]))
assert all(len(S) <= 2 for S in zero_one) and len(zero_one) == 25 + 300
print(f"(3) p=5 level 2: {len(sols1)} + {len(sols2)} silent functions on ℤ/25; 0/1 ones: 25 singletons + 300 pairs, nothing of size ≥ 3")
print(f"    THEOREM: no set S ⊆ ℤ/25 with |S| ≥ 3 has e₃(S) = 0 in F₅[ℤ/25] — termination at level 2, p = 5, all sizes   ({time.time()-t0:.0f} s)")
print("OK")
