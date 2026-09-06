"""O026 §84 — the fold induction at an odd prime: safety(3) for fold-injective sets in ℤ/p^a for every p ≥ 7.

For N = p^a (a ≥ 2), ζ = ζ_N, y = ζ^p, {1, ζ, …, ζ^{p−1}} is a ℤ[y]-basis. Split T by residue mod p: T = ⊔_r (r + p T~_r),
T~_r ⊆ ℤ/p^{a−1} (fold-injective whenever T is). Then

    e_3(T) = Σ_ρ ζ^ρ E_ρ,   E_ρ = Σ_{R} y^{c(R)} Π_r e_{m_R(r)}(T~_r)    over residue multisets R of size 3 with ΣR = ρ + p c(R),

so e_3(T) = 0 ⟺ E_ρ = 0 for all ρ. (i) Shadow law: y ↦ 1 mod p gives p | #{X : ΣX ≡ ρ (mod p)} for every ρ — a condition on the
multiplicities a_r = |T~_r| alone. (ii) A group with a single realizable multiset gives Π e_m(T~_r) = 0 in a domain, so some
e_m(T~_r) = 0 with m ≤ a_r: impossible for m = 1 (no p-gon), m = 2 (safety(2) for flat sets: e_2 = 0 ⟹ |f|² = |p_2| ⟹ n ≤ 1),
m = 3 (induction on a). (iii) A single populated class descends. What survives (i)–(iii) at the masses left by §82 is the
endgame list; it is EMPTY for p = 7, 11, and hence for every p ≥ 7 (p ≥ 13 by §82's counting).
"""
import cmath, itertools, math, random, sys
random.seed(84)

# ---------- the decomposition identity, numerically ----------
def esym(S, M, k, c):
    z = [cmath.exp(2j * math.pi * ((t * c) % M) / M) for t in S]
    return sum(math.prod(z[i] for i in I) for I in itertools.combinations(range(len(z)), k)) if k <= len(z) else 0
for p, a in ((3, 3), (5, 3), (7, 3), (3, 4)):
    N = p ** a; Np = N // p
    for _ in range(4):
        T = random.sample(range(N), random.randint(4, 12))
        halves = {r: [t // p for t in T if t % p == r] for r in range(p)}
        for c in (1, p + 1, 2 * p + 3):
            lhs = esym(T, N, 3, c)
            rhs = 0
            for R in itertools.combinations_with_replacement(range(p), 3):
                if any(R.count(r) > len(halves[r]) for r in set(R)): continue
                rho, carry = sum(R) % p, sum(R) // p
                term = cmath.exp(2j * math.pi * ((rho * c) % N) / N) * cmath.exp(2j * math.pi * ((carry * c) % Np) / Np)
                for r in set(R): term *= esym(halves[r], Np, R.count(r), c)
                rhs += term
            assert abs(lhs - rhs) < 1e-7, (N, T, c)
print("(0) e_3(T) = Σ_ρ ζ^ρ Σ_R y^{c(R)} Π e_{m_R(r)}(T~_r) verified at N = 27, 81, 125, 343")

# ---------- shadow law, descent, single-term kills ----------
def m_rho(a, p):
    poly = [[0] * p for _ in range(4)]; poly[0][0] = 1
    for r, ar in enumerate(a):
        for _ in range(ar):
            new = [row[:] for row in poly]
            for k in range(1, 4):
                for i in range(p):
                    if poly[k - 1][i]: new[k][(i + r) % p] += poly[k - 1][i]
            poly = new
    return poly[3]
def canon(a, p):
    best = None
    for u in range(1, p):
        for s in range(p):
            b = tuple(a[((r - s) * pow(u, -1, p)) % p] for r in range(p))
            best = b if best is None or b < best else best
    return best
def endgame_patterns(p, n):
    surv = set()
    for cuts in itertools.combinations(range(n + p - 1), p - 1):
        a = []; prev = -1
        for c in cuts: a.append(c - prev - 1); prev = c
        a.append(n + p - 2 - prev)
        if all(v % p == 0 for v in m_rho(a, p)): surv.add(canon(tuple(a), p))
    alive = []
    for a in sorted(surv):
        if sum(1 for v in a if v) == 1: continue
        classes = [r for r in range(p) if a[r] > 0]; G = {}
        for R in itertools.combinations_with_replacement(classes, 3):
            if any(R.count(r) > a[r] for r in set(R)): continue
            G.setdefault(sum(R) % p, []).append(R)
        if any(len(v) == 1 for v in G.values()): continue
        alive.append(a)
    return len(surv), alive
survivors = {3: [9, 10, 11], 5: [5, 6, 7, 10, 11, 12], 7: [7, 8, 9], 11: [11, 12]}
assert all(math.comb(n, 3) % p == 0 for p, ms in survivors.items() for n in ms)
assert all(math.comb(n, 3) % p for p in (7, 11) for n in range(3, 13) if n not in survivors[p])
report = {}
for p, masses in survivors.items():
    for n in masses:
        s, alive = endgame_patterns(p, n); report[(p, n)] = (s, alive)
        print(f"    p={p} n={n}: shadow-law survivors {s}, endgame patterns {len(alive)} {alive if alive else ''}")
        sys.stdout.flush()
assert all(not report[(p, n)][1] for p in (7, 11) for n in survivors[p])
assert [len(report[(5, n)][1]) for n in survivors[5]] == [0, 0, 0, 0, 1, 3]
assert [len(report[(3, n)][1]) for n in survivors[3]] == [3, 2, 9]
print("(i)-(iii) p = 7, 11: no endgame pattern — safety(3) holds on ℤ/7^a and ℤ/11^a for fold-injective sets, every a")
print("    p = 5: endgame at n = 11 (1 pattern) and n = 12 (3 patterns); p = 3: endgame at n = 9, 10, 11 (3, 2, 9 patterns)")

# ---------- base of the induction and the two small safeties ----------
# a = 2: fold-injective ⟺ one point per residue class, so a_r ≤ 1: the only shadow-law survivors have a single class.
for p in (3, 5, 7, 11):
    for n in survivors[p]:
        for cuts in itertools.combinations(range(n + p - 1), p - 1):
            a = []; prev = -1
            for c in cuts: a.append(c - prev - 1); prev = c
            a.append(n + p - 2 - prev)
            if max(a) <= 1: assert any(v % p for v in m_rho(a, p))
print("(base) at a = 2 no all-distinct residue pattern passes the shadow law")
# safety(2) for flat sets: e_2 = 0 forces n ≤ 1  (|f|^2 = |p_2| at every embedding, Σ|f|^4 ≥ φ n^2 > φ n ≥ Σ|p_2|^2)
for p, a in ((3, 3), (5, 2), (7, 2)):
    N = p ** a
    for _ in range(200):
        n = random.randint(2, 8); T = random.sample(range(N), n)
        cos = {t % (N // p) for t in T}
        if len(cos) < n: continue          # fold-injective only
        assert any(abs(esym(T, N, 2, c)) > 1e-9 for c in range(1, N) if math.gcd(c, N) == 1)
print("(safety 2) e_2 ≠ 0 on fold-injective sets of size ≥ 2, sampled at 27, 25, 49")
print("OK")
