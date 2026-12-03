r"""Schrijver-type 3-point SDP bound for binary constant-weight codes A(n, 2*delta, w):
codewords are w-subsets of [n], Johnson distance |U \ U'| >= delta.
Triples relative to a fixed codeword x: (i,j,t,s) as described. Blocks: tensor of two Terwilliger (Hamming-cube)
block diagonalisations (Schrijver 2005, beta coefficients), restricted to levels |A| = |B|."""
import sys, math, itertools
import numpy as np, cvxpy as cp
from math import comb as _C
def C(a, b):
    return _C(a, b) if 0 <= b <= a else 0
n, w, delta = map(int, sys.argv[1:4]); m1, m2 = w, n - w
def beta(m, i, j, k, t):
    return sum((-1) ** (u - t) * C(u, t) * C(m - 2 * k, u - k) * C(m - k - u, i - u) * C(m - k - u, j - u)
               for u in range(0, m + 1) if u >= t and u >= k)
# admissible (i,j,t,s)
def valid(i, j, t, s):
    return (0 <= t <= min(i, j) and 0 <= s <= min(i, j) and w - i - j + t >= 0 and m2 - i - j + s >= 0 and i <= min(m1, m2) and j <= min(m1, m2))
keys = [(i, j, t, s) for i in range(min(m1, m2) + 1) for j in range(min(m1, m2) + 1)
        for t in range(min(i, j) + 1) for s in range(min(i, j) + 1) if valid(i, j, t, s)]
def regions(i, j, t, s):
    # membership (x,y,z) -> size
    return {(1,1,1): w-i-j+t, (1,0,0): t, (1,1,0): j-t, (1,0,1): i-t, (0,1,1): s, (0,1,0): i-s, (0,0,1): j-s, (0,0,0): m2-i-j+s}
def params(R):
    g = lambda cond: sum(v for k, v in R.items() if cond(k))
    i = g(lambda k: k[0] and not k[1]); j = g(lambda k: k[0] and not k[2])
    t = g(lambda k: k[0] and not k[1] and not k[2]); s = g(lambda k: k[1] and k[2] and not k[0])
    return (i, j, t, s)
# union-find over role permutations
parent = {k: k for k in keys}
def find(a):
    while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
    return a
for k in keys:
    R = regions(*k)
    for perm in itertools.permutations(range(3)):
        R2 = {tuple(mem[perm[q]] for q in range(3)): v for mem, v in R.items()}
        k2 = params(R2)
        if k2 in parent: parent[find(k2)] = find(k)
classes = sorted({find(k) for k in keys}); cidx = {c: q for q, c in enumerate(classes)}
var_of = {k: cidx[find(k)] for k in keys}
X = cp.Variable(len(classes))
def xv(k): return X[var_of[k]]
cons = [xv((0, 0, 0, 0)) == 1, X >= 0]
def bad_dist(d): return 0 < d < delta
for k in keys:
    i, j, t, s = k
    if bad_dist(i) or bad_dist(j) or bad_dist(i + j - t - s): cons.append(xv(k) == 0)
    cons.append(xv(k) <= xv((i, 0, 0, 0)))
# PSD blocks
def block(k1, k2, second):
    lo, hi = max(k1, k2), min(m1 - k1, m2 - k2)
    idx = list(range(lo, hi + 1))
    if not idx: return None
    rows = []
    for i in idx:
        row = []
        for j in idx:
            expr = 0
            for t in range(min(i, j) + 1):
                b1 = beta(m1, i, j, k1, t)
                if b1 == 0: continue
                for s in range(min(i, j) + 1):
                    if (i, j, t, s) not in var_of: continue
                    b2 = beta(m2, i, j, k2, s)
                    if b2 == 0: continue
                    nrm = math.sqrt(C(m1-2*k1, i-k1)*C(m1-2*k1, j-k1)*C(m2-2*k2, i-k2)*C(m2-2*k2, j-k2))
                    coef = b1 * b2 / nrm
                    term = (xv((i + j - t - s, 0, 0, 0)) - xv((i, j, t, s))) if second else xv((i, j, t, s))
                    if second and (i + j - t - s, 0, 0, 0) not in var_of: continue
                    expr = expr + coef * term
            row.append(expr)
        rows.append(row)
    Mx = cp.bmat([[e if not isinstance(e, int) else cp.Constant(0) for e in r] for r in rows])
    return Mx
for k1 in range(m1 // 2 + 1):
    for k2 in range(m2 // 2 + 1):
        for second in (False, True):
            Mx = block(k1, k2, second)
            if Mx is not None: cons.append((Mx + Mx.T) / 2 >> 0)
obj = cp.Maximize(sum(C(m1, i) * C(m2, i) * xv((i, 0, 0, 0)) for i in range(min(m1, m2) + 1)))
prob = cp.Problem(obj, cons)
prob.solve(solver=cp.CLARABEL if len(sys.argv) < 5 else sys.argv[4])
print(f"A({n},{2*delta},{w}) <= {prob.value:.4f}   [{prob.status}; {len(classes)} variables]")
