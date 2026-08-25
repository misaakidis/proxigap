# R521 — the two splices, exact checks in Z[zeta_16] (h = v(2) = 8), arithmetic mod X^8+1
# A: A(y)^2 - yB(y)^2 = (-1)^u prod(y - u_i^2)  (det = ±V_{U^2}; poles = carry addresses, simple)
#    and B(u_i^2) != 0 at every pole (pair-freeness => simple poles => sign readable as A/B = -u_i)
# B: v(Δe_j) = h + v(weighted first moment) off ladder ties (ties = coset-extremal clause)
# C: weight cell-constancy: e_{j-1}(T\c) - e_{j-1}(T\c') = (c'-c) e_{j-2}(T\{c,c'})
from itertools import combinations
from fractions import Fraction
import random
random.seed(5)
M = 8
def mul(a, b):
    r = [0]*(2*M)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj: r[i+j] += ai*bj
    for k in range(2*M-1, M-1, -1):
        if r[k]: r[k-M] -= r[k]; r[k] = 0
    return r[:M]
def add(a, b): return [x+y for x, y in zip(a, b)]
def neg(a): return [-x for x in a]
ONE = [1]+[0]*(M-1)
def zpow(e):
    e %= 2*M
    s, e2 = (1, e) if e < M else (-1, e-M)
    v = [0]*M; v[e2] = s
    return v
Mat = [[Fraction(0)]*M for _ in range(M)]
for j in range(M):
    ej = [0]*M; ej[j] = 1
    col = mul(add(ONE, neg(zpow(1))), ej)
    for i in range(M): Mat[i][j] = Fraction(col[i])
def solve(vec):
    A = [row[:] + [vec[i]] for i, row in enumerate(Mat)]
    for c in range(M):
        p = next(r for r in range(c, M) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]; A[c] = [x/pv for x in A[c]]
        for r in range(M):
            if r != c and A[r][c] != 0:
                f = A[r][c]; A[r] = [x - f*y for x, y in zip(A[r], A[c])]
    return [A[r][M] for r in range(M)]
def val(a):
    if all(x == 0 for x in a): return 999
    cur, v = [Fraction(x) for x in a], 0
    while True:
        w = solve(cur)
        if all(x.denominator == 1 for x in w): cur, v = w, v+1
        else: return v
def e_sym(pts, j):
    if j == 0: return ONE
    tot = [0]*M
    for c in combinations(pts, j):
        p = ONE
        for x in c: p = mul(p, x)
        tot = add(tot, p)
    return tot
def poly_from_roots(roots):
    P = [ONE]
    for r in roots:
        newP = [[0]*M for _ in range(len(P)+1)]
        for i, c in enumerate(P):
            newP[i+1] = add(newP[i+1], c)
            newP[i] = add(newP[i], neg(mul(r, c)))
        P = newP
    return P
def pmul(P, Q):
    R = [[0]*M for _ in range(len(P)+len(Q)-1)]
    for i, p in enumerate(P):
        for j, q in enumerate(Q): R[i+j] = add(R[i+j], mul(p, q))
    return R
def psub(P, Q):
    L = max(len(P), len(Q)); P = P + [[0]*M]*(L-len(P)); Q = Q + [[0]*M]*(L-len(Q))
    return [add(p, neg(q)) for p, q in zip(P, Q)]
def peval(P, x):
    r = [0]*M; xp = ONE
    for c in P: r = add(r, mul(c, xp)); xp = mul(xp, x)
    return r
okA = True
for trial in range(6):
    exps = random.sample(range(M), 3)
    U = [zpow(e + random.choice([0, 1])*M) for e in exps]
    D = poly_from_roots(U)
    Ac = [D[i] for i in range(0, len(D), 2)]
    Bc = [D[i] for i in range(1, len(D), 2)]
    lhs = psub(pmul(Ac, Ac), [[0]*M] + pmul(Bc, Bc))
    tgt = poly_from_roots([mul(u, u) for u in U])
    sgn = -1 if len(U) % 2 == 1 else 1
    tgt = [mul([sgn]+[0]*(M-1), c) for c in tgt]
    if any(any(x != 0 for x in c) for c in psub(lhs, tgt)): okA = False
    for u in U:
        if all(x == 0 for x in peval(Bc, mul(u, u))): okA = False
print("Check A:", "OK" if okA else "FAIL")
h, okB, ties = 8, True, 0
for trial in range(8):
    T = [zpow(e) for e in random.sample(range(M), 6)]
    flips = random.sample(range(6), 2)
    T2 = [(neg(x) if i in flips else x) for i, x in enumerate(T)]
    for j in (2, 3, 4):
        d = add(e_sym(T2, j), neg(e_sym(T, j)))
        wm = [0]*M
        for i in flips:
            wm = add(wm, mul(T[i], e_sym([x for k, x in enumerate(T) if k != i], j-1)))
        vd, vw = val(d), val(wm)
        if vw + h < 2*h:
            if vd != vw + h: okB = False
        else: ties += 1
print("Check B:", "OK" if okB else "FAIL", f"(ties deferred: {ties})")
okC = True
for trial in range(6):
    T = [zpow(e) for e in random.sample(range(M), 5)]
    for (i, k) in combinations(range(5), 2):
        for j in (2, 3):
            lhs = add(e_sym([x for t, x in enumerate(T) if t != i], j),
                      neg(e_sym([x for t, x in enumerate(T) if t != k], j)))
            rhs = mul(add(T[k], neg(T[i])), e_sym([x for t, x in enumerate(T) if t not in (i, k)], j-1))
            if any(x != y for x, y in zip(lhs, rhs)): okC = False
print("Check C:", "OK" if okC else "FAIL")
