#!/usr/bin/env python3
"""
o026vh — the d-factor Flanders lemma and where it applies (round note §201; proofs by lanes G and S, checks by lane G).

Runtime: a few seconds.  Ranks modulo q = 7*2^20 + 1, N = 16.

Claims.
(1) [P] d-factor lemma (any infinite field): if B: W_1 x ... x W_d -> Hom(U, V) is multilinear with rank <= 1 on a Zariski-dense set, then
    B = 0 or there is a split {1..d} = I ⊔ K and multilinear maps l: prod_I W_i -> V, w: prod_K W_k -> U* with B(p) = l(p_I) ⊗ w(p_K).
    Proofs: (lane S) the 2 x 2 minors vanish identically, so B has rank <= 1 over the fraction field of the polynomial ring, a UFD; a
    primitive column and Gauss's lemma give B = v w^T with polynomial factors, and multihomogeneity forces 0/1 multidegrees; (lane G)
    induction on d through the d = 2 case (the bilinear lemma) and the closedness of each split.  I = ∅: one common image direction
    (a_eff <= 1); K = ∅: one fixed challenge; mixed: separable, the challenge depending on the K-part only.
(2) [P] It applies to a torsion coset whose locator factors into affine pieces (free points, antipodal pairs, mu_g-cosets, mirror pairs in
    the trace coordinate, grouped families filling F[x^g] or the palindromic space, class congruences as affine hyperplanes): rank <= 1
    passes from the coset to the product of the spans by homogeneity in each factor.  What is left are curved pieces, isolated modulo the
    line's equivariance torus: A_pos (every maximal coset factors into affine pieces) and A_spor'.
(3) [T] Checks at N = 16: (a) the scaling coset of the margin-2 zero {0, 1, 2, 4, 8, 12} of the monomial line (1, 5) has rank 1 at ten random
    non-torsion scalings with ten distinct challenges and a_eff(span) = 2 (a curved piece, not covered by (1)); (b) a core {0, 1, 4, 8, 12} bad
    at margin 3 for the line (0, 4), with one free point, has one fixed challenge and a_eff(span) = 1 (padding); (c) a separable trilinear map
    has rank <= 1 everywhere.

The prize is not proved.
"""
RES = {}
import itertools, random
Q = 7340033; N = 16
def root(o):
    for x in range(2, Q):
        g = pow(x, (Q - 1) // o, Q)
        if pow(g, o // 2, Q) == Q - 1: return g
g = root(N)
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % Q
    return r
def lam(pts):
    p = [1]
    for x in pts: p = pmul(p, [1, (-x) % Q])
    return p
def M(l, c1, c2, a):
    R = lambda c: [l[c - j] if 0 <= c - j < len(l) else 0 for j in range(a)]
    return R(c1), R(c2)
def rank2(u, w):
    if not any(u) and not any(w): return 0
    return 2 if any((u[i] * w[j] - u[j] * w[i]) % Q for i in range(len(u)) for j in range(i + 1, len(u))) else 1
def rank_rows(rows):
    Mx = [r[:] for r in rows if any(r)]; rk = 0
    if not Mx: return 0
    for c in range(len(Mx[0])):
        piv = next((i for i in range(rk, len(Mx)) if Mx[i][c]), None)
        if piv is None: continue
        Mx[rk], Mx[piv] = Mx[piv], Mx[rk]; inv = pow(Mx[rk][c], Q - 2, Q); Mx[rk] = [x * inv % Q for x in Mx[rk]]
        for i in range(len(Mx)):
            if i != rk and Mx[i][c]:
                f = Mx[i][c]; Mx[i] = [(x - f * y) % Q for x, y in zip(Mx[i], Mx[rk])]
        rk += 1
    return rk
random.seed(2)
# (a)
t, a = 6, 2; D = t + a
found = None
for c1, c2 in itertools.combinations(range(D), 2):
    for T in itertools.combinations(range(N), t):
        l = lam([pow(g, e, Q) for e in T]); u, w = M(l, c1, c2, a)
        if all(u) and all(w) and rank2(u, w) == 1: found = (c1, c2, T, l); break
    if found: break
c1, c2, T, l = found
ranks, gammas, cols = [], set(), []
for _ in range(10):
    s = random.randrange(2, Q); ls = [x * pow(s, k, Q) % Q for k, x in enumerate(l)]
    u, w = M(ls, c1, c2, a); ranks.append(rank2(u, w)); gammas.add((-u[0]) * pow(w[0], Q - 2, Q) % Q); cols += [u, w]
RES["a"] = (ranks, len(gammas), rank_rows(cols))
print("(a) line (c1,c2)=(%d,%d), zero T=%s: ranks on 10 random scalings %s; distinct challenges %d; a_eff(span) = %d" % (c1, c2, T, ranks, len(gammas), rank_rows(cols)))
# (b)
t, a = 6, 2; D = t + a; found = None
for c1, c2 in itertools.combinations(range(D), 2):
    for TK in itertools.combinations(range(N), t - 1):
        lK = lam([pow(g, e, Q) for e in TK]); u, w = M(lK, c1, c2, a + 1)
        if any(w) and rank2(u, w) == 1 and any(u): found = (c1, c2, TK, lK); break
    if found: break
c1, c2, TK, lK = found
gam, cols, rks = set(), [], []
for _ in range(10):
    x = random.randrange(2, Q); l = pmul(lK, [1, (-x) % Q]); u, w = M(l, c1, c2, a)
    rks.append(rank2(u, w)); j = next(i for i in range(a) if w[i]); gam.add((-u[j]) * pow(w[j], Q - 2, Q) % Q); cols += [u, w]
RES["b"] = (rks, len(gam), rank_rows(cols))
print("(b) core T_K=%s bad at margin 3 for (c1,c2)=(%d,%d); with one random non-torsion point: ranks %s, distinct challenges %d, a_eff(span) = %d" % (TK, c1, c2, rks, len(gam), rank_rows(cols)))
# (c) bipartition lemma sanity: random B = l(p1,p2) (x) w(p3) is rank<=1 everywhere; random generic multilinear is not
def rnd(n): return [random.randrange(Q) for _ in range(n)]
dims = (2, 3, 2); U, V = 2, 3
L = [[[rnd(V) for _ in range(dims[1])] for _ in range(dims[0])]]; Wt = [rnd(U) for _ in range(dims[2])]
ok = True
for _ in range(20):
    p1, p2, p3 = rnd(2), rnd(3), rnd(2)
    lv = [sum(p1[i] * p2[j] * L[0][i][j][v] for i in range(2) for j in range(3)) % Q for v in range(V)]
    wv = [sum(p3[k] * Wt[k][uu] for k in range(2)) % Q for uu in range(U)]
    col_u = [lv[v] * wv[0] % Q for v in range(V)]; col_w = [lv[v] * wv[1] % Q for v in range(V)]
    ok &= rank2(col_u, col_w) <= 1
RES["c"] = ok
print("(c) separable trilinear B = l(p1,p2) (x) w(p3): rank <= 1 at 20 random points:", ok)
assert all(r == 1 for r in RES["a"][0]) and RES["a"][1] == 10 and RES["a"][2] == 2, RES["a"]
assert all(r == 1 for r in RES["b"][0]) and RES["b"][1] == 1 and RES["b"][2] == 1, RES["b"]
assert RES["c"] is True
print("The prize is not proved.")
