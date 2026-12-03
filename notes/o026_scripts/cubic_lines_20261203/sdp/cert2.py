r"""Certified Schrijver-type upper bound for A(n, 2 delta, w) via weak duality in exact integer arithmetic."""
import sys, math, itertools, functools, time
from fractions import Fraction
import numpy as np, cvxpy as cp, scipy.sparse as sp
from math import comb as _C
def C(a, b): return _C(a, b) if 0 <= b <= a else 0
n, w, delta = map(int, sys.argv[1:4]); m1, m2 = w, n - w; mm = min(m1, m2)
SOLVER = sys.argv[4] if len(sys.argv) > 4 else "CLARABEL"
@functools.lru_cache(maxsize=None)
def beta(m, i, j, k, t):
    return sum((-1) ** (u - t) * C(u, t) * C(m - 2*k, u - k) * C(m - k - u, i - u) * C(m - k - u, j - u) for u in range(max(t, k), m + 1))
keys = [(i, j, t, s) for i in range(mm+1) for j in range(mm+1) for t in range(min(i,j)+1) for s in range(min(i,j)+1)
        if w-i-j+t >= 0 and m2-i-j+s >= 0]
kset = set(keys)
def regions(i, j, t, s):
    return {(1,1,1): w-i-j+t, (1,0,0): t, (1,1,0): j-t, (1,0,1): i-t, (0,1,1): s, (0,1,0): i-s, (0,0,1): j-s, (0,0,0): m2-i-j+s}
def params(R):
    g = lambda c: sum(v for k, v in R.items() if c(k))
    return (g(lambda k: k[0] and not k[1]), g(lambda k: k[0] and not k[2]), g(lambda k: k[0] and not k[1] and not k[2]), g(lambda k: k[1] and k[2] and not k[0]))
parent = {k: k for k in keys}
def find(a):
    while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
    return a
for k in keys:
    R = regions(*k)
    for perm in itertools.permutations(range(3)):
        k2 = params({tuple(mem[perm[q]] for q in range(3)): v for mem, v in R.items()})
        if k2 in kset: parent[find(k2)] = find(k)
classes = sorted({find(k) for k in keys}); cidx = {c: q for q, c in enumerate(classes)}
V = {k: cidx[find(k)] for k in keys}; nv = len(classes)
zero = set()
for (i, j, t, s) in keys:
    d3 = i + j - t - s
    if 0 < i < delta or 0 < j < delta or 0 < d3 < delta: zero.add(V[(i, j, t, s)])
upper = {}   # v -> set of i such that x_v <= x_{i000}
for k in keys: upper.setdefault(V[k], set()).add(k[0])
# blocks: integer coefficient triples and row scalings
blocks = []
for k1 in range(m1//2 + 1):
    for k2 in range(m2//2 + 1):
        lo, hi = max(k1, k2), min(m1 - k1, m2 - k2)
        if lo > hi: continue
        idx = list(range(lo, hi + 1)); S = len(idx)
        rnorm = [C(m1-2*k1, i-k1) * C(m2-2*k2, i-k2) for i in idx]
        for second in (False, True):
            ent = []   # (a, b, var, int coef)
            for a, i in enumerate(idx):
                for b, j in enumerate(idx):
                    for t in range(min(i, j) + 1):
                        b1 = beta(m1, i, j, k1, t)
                        if b1 == 0: continue
                        for s_ in range(min(i, j) + 1):
                            if (i, j, t, s_) not in V: continue
                            b2 = beta(m2, i, j, k2, s_)
                            if b2 == 0: continue
                            cf = b1 * b2
                            if second:
                                kd = (i + j - t - s_, 0, 0, 0)
                                if kd not in V: continue
                                ent.append((a, b, V[kd], cf)); ent.append((a, b, V[(i, j, t, s_)], -cf))
                            else:
                                ent.append((a, b, V[(i, j, t, s_)], cf))
            blocks.append((S, rnorm, ent))
# numeric SDP with normalised blocks
X = cp.Variable(nv); cons = [X[V[(0,0,0,0)]] == 1, X >= 0, X <= 1]
if zero: cons.append(X[sorted(zero)] == 0)
rows, cols, vals = [], [], []
for r_, k in enumerate(keys): rows += [r_, r_]; cols += [V[k], V[(k[0],0,0,0)]]; vals += [1.0, -1.0]
cons.append(sp.csr_matrix((vals, (rows, cols)), shape=(len(keys), nv)) @ X <= 0)
psd = []
for S, rnorm, ent in blocks:
    r_ = [a*S+b for a, b, v, c in ent]; c_ = [v for a, b, v, c in ent]
    v_ = [c / math.sqrt(rnorm[a] * rnorm[b]) for a, b, v, c in ent]
    M = cp.reshape(sp.csr_matrix((v_, (r_, c_)), shape=(S*S, nv)) @ X, (S, S), order='C')
    con = (M + M.T) / 2 >> 0; cons.append(con); psd.append(con)
objv = np.zeros(nv); cobj = [0] * nv
for i in range(mm + 1): objv[V[(i,0,0,0)]] += C(m1, i) * C(m2, i); cobj[V[(i,0,0,0)]] += C(m1, i) * C(m2, i)
scale = objv.max()
prob = cp.Problem(cp.Maximize((objv / scale) @ X), cons)
t0 = time.time()
if SOLVER == "SCS": prob.solve(solver="SCS", eps=1e-9, max_iters=100000)
else: prob.solve(solver=SOLVER)
print(f"numeric SDP: {prob.value*scale:.8g} [{prob.status}, {time.time()-t0:.0f}s]", flush=True)
# exact certificate
DEN_BITS = 40
cprime = [Fraction(c) for c in cobj]   # c' = c + sum_b F_b^T(Z_b)
for (S, rnorm, ent), con in zip(blocks, psd):
    Zn = np.array(con.dual_value, dtype=float); Zn = (Zn + Zn.T) / 2
    if not np.isfinite(Zn).all(): continue
    D = np.diag([1 / math.sqrt(r) for r in rnorm]); Zi = D @ Zn @ D * scale   # dual for the unscaled objective
    ev, Q = np.linalg.eigh(Zi); ev = np.clip(ev, 0, None)
    Lf = Q * np.sqrt(ev)
    L = [[int(round(Lf[a, q] * 2**DEN_BITS)) for q in range(S)] for a in range(S)]
    Z = [[sum(L[a][q] * L[b][q] for q in range(S)) for b in range(S)] for a in range(S)]   # exactly PSD, denominator 2^(2 DEN_BITS)
    acc = {}
    for a, b, v, c in ent: acc[v] = acc.get(v, 0) + Z[a][b] * c
    for v, val in acc.items(): cprime[v] += Fraction(val, 2 ** (2 * DEN_BITS))
# exact max of c'^T x over {x_0000=1, zeros, 0<=x<=1, x_v <= x_{i000}}: vertices 0/1 (difference constraints)
free_i = [i for i in range(mm + 1) if i > 0 and V[(i,0,0,0)] not in zero]
pos = {i: q for q, i in enumerate(free_i)}
DEN = 2 ** (2 * DEN_BITS)
cint = [int(c * DEN) for c in cprime]          # exact: denominators divide DEN
req = []
for v in range(nv):
    if v in zero: continue
    m_ = 0; okv = True
    for i in upper[v]:
        if i == 0: continue
        if i not in pos: okv = False; break
        m_ |= 1 << pos[i]
    if okv: req.append((m_, cint[v], v))
diag = {V[(i,0,0,0)]: i for i in free_i}
best = None
for mask in range(1 << len(free_i)):
    val = 0
    for m_, c, v in req:
        if (m_ & mask) == m_:
            if c > 0: val += c
            elif v in diag and (mask >> pos[diag[v]]) & 1: val += c
    if best is None or val > best: best = val
print(f"CERTIFIED: A({n},{2*delta},{w}) <= {best / DEN:.8g}", flush=True)
