"""O026 §90 (addendum) — full level-2 classification of silent multiplicity functions by depth-first search over the free
digits of the triangular system (see o026ca_digit_system.py).  Usage: python3 o026ca_level2_dfs.py p m
Results on record: p=5 m=2: 3125 (n≡1) + 46875 (n≡2), 0/1 ones = 25 singletons + 300 pairs (70 s).
                   p=7 m=2: 343 (n≡1, only the 49 singletons) + 67228 (n≡2, 0/1 ones = exactly the 1176 pairs)  (~13 min).
Hence no set S of any size ≥ 3 is silent in F_p[Z/p^2] for p = 5, 7: termination at level 2 there, without a mass bound.
"""
# DFS over the triangular digit system at level m: enumerate ALL silent functions with n ≡ 1, 2 (p >= 5).
import sys, math
import math
# Silence as a triangular digit system in F_p[mu]/(mu^K), K = p^m:  Phi(n+g) = f^3 - 3 f s2(f) + 2 s3(f), s_k(mu) = 1-(1-mu)^k.
import itertools, random, math, sys
def solver(p, m):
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
        for j in range(1, K): s[j] = (-math.comb(k, j) * (-1) ** j) % p       # 1-(1-mu)^k
        # powers of s up to K
        pw = [[1] + [0] * (K - 1)]
        for j in range(1, K): pw.append(polymul(pw[-1], s))
        sk[k] = pw
    def sig(k, g):
        out = [0] * K
        for j in range(K):
            if g[j]:
                pj = sk[k][j]
                out = [(o + g[j] * q) % p for o, q in zip(out, pj)]
        return out
    def Phi(f):
        f3 = polymul(polymul(f, f), f); fs = polymul(f, sig(2, f)); s3 = sig(3, f)
        return [(x - 3 * y + 2 * z) % p for x, y, z in zip(f3, fs, s3)]
    L = {1: lambda k: (2 * pow(3, k, p) - 3 * pow(2, k, p)) % p, 2: lambda k: (2 * (pow(3, k, p) - 3 * pow(2, k, p) + 3)) % p}
    free = {n: [k for k in range(1, K) if L[n](k) == 0] for n in (1, 2)}
    def solve(n, free_vals):
        # free_vals: dict k -> value for k in free[n]; returns (f, consistent)
        f = [0] * K; f[0] = n
        for k in range(1, K):
            P = Phi(f)                     # digits < k already vanish; digit k = L(k) g_k + R_k with g_k = 0 currently
            R = P[k]
            if L[n](k):
                f[k] = (-R * pow(L[n](k), -1, p)) % p
            else:
                if R: return f, False
                f[k] = free_vals[k]
        return f, not any(Phi(f))
    return K, free, solve, Phi

p, m = int(sys.argv[1]), int(sys.argv[2])
K, free, solve, Phi = solver(p, m)
L = {1: lambda k: (2 * pow(3, k, p) - 3 * pow(2, k, p)) % p, 2: lambda k: (2 * (pow(3, k, p) - 3 * pow(2, k, p) + 3)) % p}
def dfs(n):
    sols = []
    def rec(f, k):
        if k == K:
            if not any(Phi(f)): sols.append(f[:])
            return
        R = Phi(f)[k]
        if L[n](k):
            f[k] = (-R * pow(L[n](k), -1, p)) % p; rec(f, k + 1); f[k] = 0
        else:
            if R: return
            for v in range(p):
                f[k] = v; rec(f, k + 1)
            f[k] = 0
    f = [0] * K; f[0] = n; rec(f, 1)
    return sols
def to_function(f):  # mu-coordinates -> multiplicity function on Z/K: c(u) = coefficient of x^u in sum f_j (1-x)^j
    c = [0] * K
    for j, fj in enumerate(f):
        if fj:
            for i in range(j + 1):
                c[i] = (c[i] + fj * math.comb(j, i) * (-1) ** i) % p
    return c
for n in (1, 2):
    sols = dfs(n)
    print(f"p={p} level {m}: n≡{n}: {len(sols)} silent functions")
    shapes = {}
    for f in sols:
        c = to_function(f); supp = tuple(sorted(u for u in range(K) if c[u])); vals = tuple(sorted(set(c[u] for u in supp)))
        key = (len(supp), vals); shapes[key] = shapes.get(key, 0) + 1
    for key in sorted(shapes): print(f"     support {key[0]}, values {key[1]}: {shapes[key]}")
    sys.stdout.flush()
