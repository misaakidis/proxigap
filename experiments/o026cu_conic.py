"""O026 §111 — what must be proved on the conic, and why the coordinate line escapes it.

(a) [P] The conic of a line: N(F1 + gamma F2) = N(F1) + gamma·M(F1,F2) + gamma^2·N(F2) with M(F1,F2) = F1(X)F2(-X) + F2(X)F1(-X):
    the folded word traces the Veronese conic (1, gamma, gamma^2) in the span of three folded words.
(b) [P] The coordinate line's conic is DEGENERATE: N(X^m + gamma) = (Y^{m/2} + gamma)^2 (m even) — a double line — and
    gamma^2 - Y^m (m odd) — a line in gamma^2.  For a two-term or generic line the conic is nondegenerate (three
    independent folded words).  This is the exact reason the chain's descent stays linear on coordinate lines.
(c) [finite] The gap of the PRODUCT V_T·G does not survive the fold: for random gapped (T, G) at (n, t, a) = (32, 8, 3..8)
    the folded product N(V_T G) = N(A) + cross + Y^{t+a} N(B) has folded gap 0 at the window (and 0 for the coordinate
    line in this form): what descends in THE_PROOF §5 is the locator's record gap, not a product gap.
(d) THE STATEMENT ON THE CONIC (what O2 needs, if a descent exists): at level j the Veronese point (1, gamma, ..., gamma^{2^j})
    lies in the kernel of the level-j window matrix of T^{(j)} with a window halving per level; then at the base the close set
    is a union of 3^L hyperplanes and Bezout gives |Bad(l)| <= 2^{s*} · 3^L <= 2^{A - 13.5} — inside the 26.56-bit slack.
    Not a boundary, not a volume: an incidence count of a degree-2^{s*} curve with an arrangement of hyperplanes.
"""
import random
random.seed(8)
p = 97; n = 32; g = next(x for x in range(2, p) if pow(x, n, p) == 1 and pow(x, n//2, p) != 1); L = [pow(g, i, p) for i in range(n)]
def pmul(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): c[i+j] = (c[i+j] + x*y) % p
    return c
def padd(a, b): m = max(len(a), len(b)); return [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(m)]
def refl(a): return [(x if i % 2 == 0 else (-x) % p) for i, x in enumerate(a)]
def N(P): q = pmul(P, refl(P)); assert all(q[i] == 0 for i in range(1, len(q), 2)); return q[::2]
def M(F1, F2): q = padd(pmul(F1, refl(F2)), pmul(F2, refl(F1))); assert all(q[i] == 0 for i in range(1, len(q), 2)); return q[::2]
def strip(a):
    a = a[:]
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
# (a)
for _ in range(200):
    d = random.randrange(2, 10); F1 = [random.randrange(p) for _ in range(d)]; F2 = [random.randrange(p) for _ in range(d)]; gam = random.randrange(p)
    G = [(x + gam*y) % p for x, y in zip(F1, F2)]
    lhs = strip(N(G)); rhs = strip(padd(padd(N(F1), [gam*x % p for x in M(F1, F2)]), [gam*gam*x % p for x in N(F2)]))
    assert lhs == rhs
print("(a) N(F1 + γF2) = N(F1) + γ M(F1,F2) + γ² N(F2): the folded line is the Veronese conic [P, checked]")
# (b)
for m in range(1, 12):
    for _ in range(20):
        gam = random.randrange(p); G = [0]*(m+1); G[m] = 1; G[0] = gam; q = strip(N(G))
        if m % 2 == 0:
            lin = [0]*(m//2+1); lin[m//2] = 1; lin[0] = gam; assert q == strip(pmul(lin, lin))
        else:
            expect = [0]*(m+1); expect[0] = gam*gam % p; expect[m] = (-1) % p; assert q == strip(expect)
# nondegeneracy for a generic two-term line: N(F1), M, N(F2) independent
def rank(rows):
    Mx = [r[:] for r in rows]; r = 0
    for c in range(len(Mx[0])):
        pr = next((i for i in range(r, len(Mx)) if Mx[i][c]), None)
        if pr is None: continue
        Mx[r], Mx[pr] = Mx[pr], Mx[r]; inv = pow(Mx[r][c], -1, p); Mx[r] = [x*inv % p for x in Mx[r]]
        for i in range(len(Mx)):
            if i != r and Mx[i][c]: f = Mx[i][c]; Mx[i] = [(x - f*y) % p for x, y in zip(Mx[i], Mx[r])]
        r += 1
    return r
deg = 0
for _ in range(50):
    F1 = [0]*8; F1[random.randrange(1, 8)] = 1; F1[random.randrange(1, 8)] = random.randrange(1, p); F2 = [1] + [0]*7   # two-term vs x^k
    a1, a2, a3 = N(F1), M(F1, F2), N(F2); L_ = max(len(a1), len(a2), len(a3))
    rows = [a + [0]*(L_-len(a)) for a in (a1, a2, a3)]
    if rank(rows) < 3: deg += 1
print(f"(b) coordinate line: N(X^m + γ) = (Y^(m/2) + γ)² (m even) or γ² − Y^m (m odd) — degenerate conic [P, checked]; generic two-term lines: {50-deg}/50 nondegenerate")
# (c)
def V(T):
    c = [1]
    for t in T: c = pmul(c, [(-t) % p, 1])
    return c
def nullspace(rows, ncols):
    Mx = [r[:] for r in rows]; piv = []; r = 0
    for c in range(ncols):
        pr = next((i for i in range(r, len(Mx)) if Mx[i][c]), None)
        if pr is None: continue
        Mx[r], Mx[pr] = Mx[pr], Mx[r]; inv = pow(Mx[r][c], -1, p); Mx[r] = [x*inv % p for x in Mx[r]]
        for i in range(len(Mx)):
            if i != r and Mx[i][c]: f = Mx[i][c]; Mx[i] = [(x - f*y) % p for x, y in zip(Mx[i], Mx[r])]
        piv.append(c); r += 1
    basis = []
    for fc in [c for c in range(ncols) if c not in piv]:
        v = [0]*ncols; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = (-Mx[i][fc]) % p
        basis.append(v)
    return basis
def gap_at(P, t):
    z = 0
    while t+z < len(P) and P[t+z] == 0: z += 1
    return z
t = 8; tot = 0; nz = 0
for a in (3, 4, 5, 8):
    for _ in range(150):
        T = random.sample(L, t); VT = V(T); d = t+a
        rows = [[VT[t+u-i] if 0 <= t+u-i < len(VT) else 0 for i in range(d)] for u in range(a)]
        G = [0]*d
        for b in nullspace(rows, d):
            c = random.randrange(p); G = [(x + c*y) % p for x, y in zip(G, b)]
        P = pmul(VT, G); assert gap_at(P, t) >= a
        tot += 1; nz += (gap_at(N(P), t) >= 1)
assert nz <= tot//20
print(f"(c) folded product gap at the window for random gapped (T,G), a = 3..8: zero in {tot-nz}/{tot} cases (the rest: chance cancellation of one coefficient) — the product gap does not descend [finite]")
print("OK")
