"""NS1003 §81 — THE 𝔭-ADIC DIGITS OF A DFT MINOR ON THE ROW SIDE: FOR EVERY r ≤ h,
      s_{λ_S}(ζ^M) ≡ Σ_{|μ| < r} Z_μ(S)·s_μ(c_M)   (mod 𝔭^r),   c_μ = ζ^μ − 1,   Z_μ(S) = det_{𝔽_2}([e ⊆ s])_{s∈S, e∈μ+δ},
so det F_n[S,M] = a_δ(ζ^M)·s_{λ_S}(ζ^M) has all its digits below 2 given by the 𝔽_2-minors of the zeta (submask) matrix
of S against the displaced Schur functions of the window M.  (Lascoux + Lucas: D_{λ_S μ} ≡ Z_μ(S) mod 2, and an even
D contributes ≥ 𝔭^{h+|μ|}.)  Balanced S: Z_∅ = 1 and the expansion is the unit's digit string.  Checked exactly with
Bareiss over ℤ[ζ] at n = 16 (r ≤ 8) and n = 32 (r ≤ 10), balanced and unbalanced S, (TOE) windows and random M.
Runs in ≈ 1 minute."""
import sys, os, itertools, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003y_ground_state import val, mul, add, mono, v2
CAP = 10 ** 6
def one(L): return [1] + [0] * (L - 1)
def zero(L): return [0] * L
def scal(c, a): return [c * x for x in a]
def sub(a, b): return [x - y for x, y in zip(a, b)]
def conj(x, a, L):
    out = zero(L)
    for i, c in enumerate(x):
        if c: out = add(out, mono(a * i, L, c))
    return out
def exact_div(a, b, L):
    bb = one(L)
    for t in range(3, 2 * L, 2): bb = mul(bb, conj(b, t, L), L)
    Nb = mul(b, bb, L); assert all(c == 0 for c in Nb[1:]) and Nb[0] != 0
    q = mul(a, bb, L); N = Nb[0]; assert all(c % N == 0 for c in q)
    return [c // N for c in q]
def det_bareiss(M, L):
    M = [list(r) for r in M]; n = len(M); sign = 1; prev = one(L)
    for k in range(n - 1):
        if not any(M[k][k]):
            sw = next((i for i in range(k + 1, n) if any(M[i][k])), None)
            if sw is None: return zero(L)
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = exact_div(sub(mul(M[i][j], M[k][k], L), mul(M[i][k], M[k][j], L)), prev, L)
        prev = M[k][k]
    d = M[n - 1][n - 1]
    return d if sign > 0 else [-c for c in d]
def det_ring(M, L):
    k = len(M)
    if k == 0: return one(L)
    if k == 1: return list(M[0][0])
    out = zero(L)
    for c in range(k):
        if not any(M[0][c]): continue
        out = add(out, scal((-1) ** c, mul(M[0][c], det_ring([row[:c] + row[c + 1:] for row in M[1:]], L), L)))
    return out
def det_f2(M):
    M = [row[:] for row in M]; n = len(M)
    for i in range(n):
        piv = next((r for r in range(i, n) if M[r][i]), None)
        if piv is None: return 0
        M[i], M[piv] = M[piv], M[i]
        for r in range(n):
            if r != i and M[r][i]: M[r] = [x ^ y for x, y in zip(M[r], M[i])]
    return 1
def erec_gen(alpha, L):
    P = [one(L)]
    for a in alpha:
        Q = [list(c) for c in P] + [zero(L)]
        for i, c in enumerate(P): Q[i + 1] = add(Q[i + 1], mul(c, a, L))
        P = Q
    return P
def conjp(mu): return [sum(1 for p in mu if p > i) for i in range(mu[0])] if mu else []
def schur_e(mu, E, L):
    mc = conjp(mu); l = len(mc); m = len(E) - 1
    def e(i): return E[i] if 0 <= i <= m else zero(L)
    return det_ring([[e(mc[i] - i + k) for k in range(l)] for i in range(l)], L)
def partitions(size, maxlen):
    def rec(rem, mx, ln):
        if rem == 0: yield (); return
        if ln == 0: return
        for p in range(min(rem, mx), 0, -1):
            for rest in rec(rem - p, p, ln - 1): yield (p,) + rest
    return list(rec(size, size, maxlen))
def pr(X): return sum(v2(abs(a - b)) for a, b in itertools.combinations(sorted(X), 2))
def vand(X, L):
    a = one(L)
    for i in range(len(X)):
        for k in range(i + 1, len(X)): a = mul(a, sub(mono(X[i], L), mono(X[k], L)), L)
    return a
rng = random.Random(17); t0 = time.time()
for n, rmax, per in ((16, 8, 14), (32, 10, 5)):
    h = n // 2; L = h; checks = 0; sets = 0; bal_sets = 0
    for m in range(2, (8 if n == 16 else 6) + 1):
        pool = set()
        while len(pool) < per: V = rng.sample(range(h), m); pool.add(tuple(sorted(v + h * rng.randint(0, 1) for v in V)))
        for Sx in sorted(pool):
            sets += 1; balanced = (pr(Sx) == pr(range(m))); bal_sets += balanced
            Ms = [[mu for mu in range(m + q1) if not (m - j <= mu <= m - j + q1 - 1)] for q1 in (1, 2) for j in range(1, m)]
            Ms = rng.sample(Ms, min(3, len(Ms))) + [sorted(rng.sample(range(n), m))]
            for M in Ms:
                D = det_bareiss([[mono(s * mu, L) for mu in M] for s in Sx], L)
                u = exact_div(D, vand(M, L), L)                       # s_{λ_S}(ζ^M)
                C = erec_gen([sub(mono(mu, L), one(L)) for mu in M], L)   # e_i of the displacements c_M
                acc = zero(L); sizes = {}
                for size in range(0, rmax):
                    for mu in partitions(size, m) if size else [()]:
                        E = [mu[i] + m - 1 - i if i < len(mu) else m - 1 - i for i in range(m)]   # exponent set μ + δ
                        Z = det_f2([[1 if (e & s) == e else 0 for e in E] for s in Sx])
                        if Z: acc = add(acc, schur_e(mu, C, L) if mu else one(L))
                    # after all |μ| ≤ size: congruence mod 𝔭^{size+1}
                    v = val(sub(u, acc), L); assert v >= size + 1, ("digits", n, Sx, M, size, v); checks += 1
                if balanced: assert val(u, L) == 0
    print(f"n={n}: {sets} sets ({bal_sets} balanced) × windows/random column sets: {checks} congruences s_λS(ζ^M) ≡ Σ_(|μ|<r) Z_μ(S) s_μ(c_M) mod 𝔭^r, r ≤ {rmax}, all hold  [{time.time()-t0:.0f}s]", flush=True)
print(f"PASS ns1003av_digits  [{time.time()-t0:.0f}s]")
