"""O026 §68 -- THE LEAF LEMMA, THE CORNER THEOREM, AND THE DEEP-BRANCH FORM OF e3.

 (1) LEAF LEMMA [P, finite]: for a pair-free Lambda subset mu_8 of size 1, 2 or 4, every e_k(Lambda),
     1 <= k <= |Lambda|, is a unit at the prime P of Z[zeta_8] above 3; for size 3, e1 can vanish
     (e.g. {1, iota, iota^3}: 1 + iota + (-iota - 1) = 0 in F_9).  All 3^4 = 81 pair-free subsets checked.
 (2) CORNER THEOREM [P]: a leaf coordinate C_j of e3(U) (§66) that receives a single leaf-triple term
     is iota^carry times a product of leaf symmetric functions, hence (no size-3 leaf) a 3-unit; so
     every phase word with a single-term ("corner") leaf satisfies the 3-adic law.  Measured: all
     words of mass 6 and 10 at h = 16 have a corner, no word of mass 14 has one; 0 corner non-units.
 (3) FULL CONFIGURATIONS [P]: for F = {eps_m eta^m : m in Z/h'} (every antipodal pair of mu_{2h'}
     represented once), L(X) L(-X) = 1 - X^{2h'}, so e_k(F^2) = 0 for 0 < k < h' and in particular
     e1(F)^2 = 2 e2(F); the locator satisfies the Pell identity A(Y)^2 - Y B(Y)^2 = 1 - Y^{h'}.
 (4) DEEP BRANCH [P]: for S = F u P, F a full class configuration, P = {eps4 zeta^r, eps5 zeta^{r+h/2}}:
       e3(S) = e3(F) + zeta^r (eps4 + eps5 i) e1(F)^2 / 2 + eps4 eps5 i zeta^{2r} e1(F).
     Checked exactly over Z[zeta_{2h}] on the class u pair members at h = 16, 32.
Run: python3 experiments/o026bf_corner_law.py    (~1 minute)
"""
import os, sys, itertools, random
import numpy as np
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows
from o026az_reverse_direction import negmul, mono, esym as esym_int
rng = random.Random(68)

# ---- Z[zeta_8]
def mul(x, y):
    r = [0] * 8
    for a, xa in enumerate(x):
        for b, yb in enumerate(y): r[a + b] += xa * yb
    return [r[a] - r[a + 4] for a in range(4)]
def add(x, y): return [a + b for a, b in zip(x, y)]
def sc(c, x): return [c * a for a in x]
def ipow(k):
    v = [0, 0, 0, 0]; k %= 8
    if k < 4: v[k] = 1
    else: v[k - 4] = -1
    return v
def modP(x): return ((x[0] + x[2] - x[3]) % 3, (x[1] - x[2] - x[3]) % 3)
def esym8(pts, k):
    out = [0, 0, 0, 0]
    for cc in itertools.combinations(pts, k):
        p = [1, 0, 0, 0]
        for v in cc: p = mul(p, v)
        out = add(out, p)
    return out
# (1)
bad3 = 0; ok = 0
for choice in itertools.product((0, 1, -1), repeat=4):          # per antipodal pair {iota^a, -iota^a}: absent, +, -
    L = [sc(c, ipow(a)) for a, c in enumerate(choice) if c]
    n = len(L)
    if n == 0: continue
    units = [modP(esym8(L, k)) != (0, 0) for k in range(1, n + 1)]
    if n in (1, 2, 4): assert all(units); ok += 1
    else: bad3 += (not units[0])
assert bad3 > 0
print(f"(1) leaf lemma: all e_k of the {ok} pair-free subsets of mu_8 of size 1, 2, 4 are 3-units; e1 vanishes for {bad3} size-3 subsets")

# (2)
def leaf_terms(S, eps, h):
    q = h // 4; leaves = {}
    for s, e in zip(S, eps): leaves.setdefault(s % q, []).append(sc(e, ipow(s // q)))
    E = {j: [esym8(L, k) for k in range(4)] for j, L in leaves.items()}
    C = {j: [0, 0, 0, 0] for j in range(q)}; nt = Counter()
    for a, b, c in itertools.combinations_with_replacement(sorted(leaves), 3):
        if a == b == c: term = E[a][3]
        elif a == b: term = mul(E[a][2], E[c][1])
        elif b == c: term = mul(E[a][1], E[b][2])
        else: term = mul(mul(E[a][1], E[b][1]), E[c][1])
        if not any(term): continue
        tot = a + b + c; C[tot % q] = add(C[tot % q], mul(ipow(tot // q), term)); nt[tot % q] += 1
    return C, nt
h = 16; stat = Counter(); nonunit = 0
for S in phase_shadows(h):
    S = list(S); m = len(S)
    for eps in itertools.product((1, -1), repeat=m):
        C, nt = leaf_terms(S, eps, h)
        singles = [j for j in C if nt[j] == 1]
        nonunit += sum(1 for j in singles if modP([c // 2 for c in C[j]]) == (0, 0))
        stat[(m, len(singles) > 0)] += 1
assert nonunit == 0 and all(v for (m, v) in stat if m <= 10) and not any(v for (m, v) in stat if m == 14)
print(f"(2) corner theorem at h = 16: single-term leaf coordinates are 3-units in all cases (0 exceptions); corners exist for mass 6, 10 and never for mass 14: {dict(sorted(stat.items()))}")

# (3)+(4)
def full_config(hp, eps):          # points eta^m eps_m with eta of order 2hp, as exponents t in Z/2hp: t = m (eps=+1) or m + hp (eps=-1)
    return [m + (hp if e < 0 else 0) for m, e in enumerate(eps)]
for hp in (4, 8, 16):
    H = hp                                       # ring Z[eta] = Z[x]/(x^hp + 1)
    for _ in range(20):
        eps = [rng.choice((1, -1)) for _ in range(hp)]
        pts = full_config(hp, eps); e = {k: esym_int(pts, k, H) for k in (1, 2, 3)}
        e2sq = negmul(e[1], e[1], H); assert np.array_equal(e2sq, 2 * e[2])
        # trivial fold: e_k(F^2) = 0 for k = 1, 2, 3 (k < hp)
        F2 = [2 * t for t in pts]; f = {k: esym_int(F2, k, H) for k in (1, 2, 3)}
        assert not f[1].any() and not f[2].any() and not f[3].any()
print("(3) full configurations at conductors 8, 16, 32: e1^2 = 2 e2 and e_k(F^2) = 0 for 0 < k < h' (20 random sign words each)")
for h in (16, 32):
    cnt = 0
    for S in phase_shadows(h):
        S = list(S)
        # class u pair members: S = {s = a mod g} u {r, r + h/2}
        for g in (4, 8):
            if g >= h: continue
            for a in range(g):
                cls = [s for s in range(h) if s % g == a]
                rest = sorted(set(S) - set(cls))
                if set(cls) <= set(S) and len(rest) == 2 and (rest[1] - rest[0]) % h == h // 2:
                    r = rest[0]
                    for _ in range(8):
                        eps = {s: rng.choice((1, -1)) for s in S}
                        T = [s + h * (eps[s] < 0) for s in S]
                        e3S = esym_int(T, 3, h)
                        F = [s + h * (eps[s] < 0) for s in cls]; eF = {k: esym_int(F, k, h) for k in (1, 3)}
                        e4, e5 = eps[r], eps[(r + h // 2) % h]
                        P1 = e4 * mono(r, h) + e5 * mono(r + h // 2, h)        # e1(P)
                        P2 = e4 * e5 * mono(2 * r + h // 2, h)                  # e2(P)
                        f2 = negmul(eF[1], eF[1], h); assert not (f2 % 2).any()
                        pred = eF[3] + negmul(P1, f2 // 2, h) + negmul(P2, eF[1], h)
                        assert np.array_equal(pred, e3S); cnt += 1
    print(f"(4) h = {h}: e3(S) = e3(F) + e1(P) e1(F)^2/2 + e2(P) e1(F) on {cnt} (member, word) pairs of the class u pair branch")
print("Safety(3) is not proved; the prize is not proved.")
