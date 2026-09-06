"""O026 §86 — the ramified prime finishes p = 3 and p = 5: safety(3) for fold-injective sets in every cyclic p-group.

Digits at the ramified prime. π = 1 − y, y a primitive M-th root of unity, M = p^{a−1}, a ≥ 3 (so v_π(p) = φ(M) ≥ p and
ℤ[y]/(Φ_M, π^p) ≅ 𝔽_p[π]/(π^p)). Since y^u ≡ Σ_{j<p} C(u,j)(−π)^j mod π^p and C(u,j) mod p depends only on u mod p for
j < p (Lucas), E_ρ mod π^p is a function of the residues mod p of the halves' elements alone. An exact zero has every
E_ρ = 0, hence E_ρ ≡ 0 mod π^p: a finite check over residue multisets per pattern.

p = 3: of the thirteen patterns of §85, twelve have NO residue assignment with E_ρ ≡ 0 mod π³. The last, (3,3,4), has
exactly 27: T₀, T₁ each inside one residue class mod 3 and T₂ two pairs in two classes. Splitting T by residue mod 9
instead (basis {ζ^s}_{s<9} over ℤ[ζ^9]; class sizes 3,3,2,2) every such structure has a residue-sum realized by a single
multiset, so some e_m(U) = 0 with m ≤ |U| ≤ 3 — impossible (e₁: no 3-gon; e₂: safety(2); e₃ = unit for a 3-set).
p = 5: the two remaining patterns (1,1,2,3,4), (1,1,3,4,3) have NO residue assignment with E_ρ ≡ 0 mod π⁵.
Base cases a ≤ 2 are §82's exhaustive searches (N = 9, 27, 25). Together with §§82, 84, 85: THEOREM for every prime.
"""
import itertools, math, sys, time
from collections import Counter

def make(p, pattern, k, modulus, M):
    classes = [r for r in range(p) if pattern[r] > 0]
    groups = {}
    for R in itertools.combinations_with_replacement(classes, 3):
        if any(R.count(r) > pattern[r] for r in set(R)): continue
        groups.setdefault(sum(R) % p, []).append((R, sum(R) // p))
    def esym_poly(elems, kk):
        poly = [Counter() for _ in range(kk + 1)]; poly[0][0] = 1
        for t in elems:
            for j in range(kk, 0, -1):
                for u, c in poly[j - 1].items(): poly[j][(u + t) % M] += c
        return poly[kk]
    def mul(P, Q):
        R = Counter()
        for u, c in P.items():
            for v, d in Q.items(): R[(u + v) % M] += c * d
        return R
    binom = [[math.comb(u, j) * (-1) ** j % p for j in range(k)] for u in range(M)]
    def vanishes(halves):
        for rho, terms in groups.items():
            E = Counter()
            for R, c in terms:
                P = Counter({c: 1})
                for r in set(R): P = mul(P, esym_poly(halves[r], R.count(r)))
                E.update(P)
            if any(sum(c * binom[u][j] for u, c in E.items()) % p for j in range(k)): return False
        return True
    return classes, vanishes

def survivors(p, pattern, k, modulus, M, normalize_first=True):
    classes, vanishes = make(p, pattern, k, modulus, M)
    cands = [list(itertools.combinations_with_replacement(range(modulus), pattern[r])) for r in classes]
    out = []; total = 0
    for choice in itertools.product(*cands):
        if normalize_first and choice[0][0] != 0: continue      # translation by p·s shifts every residue by s: fix the first one at 0
        total += 1
        halves = {r: [b + modulus * (i + 1) for i, b in enumerate(ch)] for r, ch in zip(classes, choice)}
        if vanishes(halves): out.append(choice)
    return total, out

t0 = time.time()
# ---- p = 3, mod π³ ----
p3 = [(3,3,3), (1,4,4), (2,2,5), (1,3,6), (3,3,4), (1,3,7), (1,4,6), (1,5,5), (2,2,7), (2,3,6), (2,4,5), (3,3,5), (3,4,4)]
surv334 = None
for pat in p3:
    total, out = survivors(3, pat, 3, 3, 81, normalize_first=False)
    if pat == (3,3,4): surv334 = out
    else: assert not out, (pat, out[:3])
    print(f"p=3 {pat}: {total} residue assignments, E_ρ ≡ 0 mod π³ for {len(out)}")
assert len(surv334) == 27
for (t0r, t1r, t2r) in surv334:
    assert len(set(t0r)) == 1 and len(set(t1r)) == 1
    assert sorted(Counter(t2r).values()) == [2, 2]
print("p=3: twelve patterns dead mod π³; (3,3,4) survives only with T₀, T₁ in single classes and T₂ two pairs (27 cases)")
# ---- (3,3,4): the mod-9 split ----
for b0 in range(3):
    for b1 in range(3):
        for c, c2 in itertools.combinations(range(3), 2):
            mult = {3*b0: 3, 1+3*b1: 3, 2+3*c: 2, 2+3*c2: 2}
            G = {}
            for R in itertools.combinations_with_replacement(sorted(mult), 3):
                if any(R.count(r) > mult[r] for r in set(R)): continue
                G.setdefault(sum(R) % 9, []).append(R)
            assert any(len(v) == 1 for v in G.values()), (b0, b1, c, c2)
print("(3,3,4): every surviving structure has a single-term group at the mod-9 split, with class sizes ≤ 3 — dead")
# ---- p = 5, mod π⁵ ----
for pat in ((1,1,2,3,4), (1,1,3,4,3)):
    total, out = survivors(5, pat, 5, 5, 625)
    assert not out, (pat, out[:3])
    print(f"p=5 {pat}: {total} residue assignments (first residue normalized), E_ρ ≡ 0 mod π⁵ for 0 — dead")
print(f"THEOREM: safety(3) holds for fold-injective sets in ℤ/p^a for every prime p and every a.  ({time.time()-t0:.0f} s)")
print("OK")
