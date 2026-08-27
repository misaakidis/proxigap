# R611: EXHAUSTIVE one-bracket census at parent n=32 (children on mu_16, ring Z[zeta_16], H=8).
# X3 = e3(A) + zeta' e1(A) e2(B) = 0  <=>  e2(B) = -zeta'^{-1} e3(A)/e1(A).
# For each pair-free A (alpha>=1): solve v = -zeta'^{-1} e3(A) / e1(A) exactly (Fraction linear solve);
# if v integral, look it up in the hash of e2(B) values over all pair-free B. Record masses.
from itertools import product
from fractions import Fraction
from math import comb

H = 8  # ring height: Z[zeta_16], zeta^8 = -1
def mul_mono(x, c, sgn):
    out = [0]*H
    for i, xi in enumerate(x):
        if xi:
            p = i + c; s = sgn
            while p >= H: p -= H; s = -s
            out[p] += s*xi
    return out
def ring_add(a, b): return [x+y for x, y in zip(a, b)]

def evec(cells, upto):
    coefs = [[0]*H]; coefs[0][0] = 1
    for (c, s) in cells:
        new = [list(v) for v in coefs] + [[0]*H]
        for j in range(len(coefs), 0, -1):
            new[j] = ring_add(new[j], mul_mono(coefs[j-1], c, s))
        coefs = new
        if len(coefs) > upto+1: coefs = coefs[:upto+1]
    while len(coefs) <= upto: coefs.append([0]*H)
    return coefs

def mult_matrix(a):
    # matrix of multiplication by ring element a (as column operations on basis zeta^j)
    M = [[0]*H for _ in range(H)]
    for j in range(H):
        col = mul_mono(a, j, 1)  # a * zeta^j
        for i in range(H): M[i][j] = col[i]
    return M

def solve_int(a, w):
    # solve a * v = w exactly; return integer vector v or None
    M = [[Fraction(x) for x in row] for row in mult_matrix(a)]
    b = [Fraction(x) for x in w]
    n = H
    # Gaussian elimination
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        if piv is None: return None
        M[col], M[piv] = M[piv], M[col]; b[col], b[piv] = b[piv], b[col]
        inv = 1/M[col][col]
        M[col] = [x*inv for x in M[col]]; b[col] *= inv
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [x - f*y for x, y in zip(M[r], M[col])]
                b[r] -= f*b[col]
    if any(x.denominator != 1 for x in b): return None
    return tuple(int(x) for x in b)

# hash of e2(B) values over all pair-free B (cells 0..7, states 0/+1/-1), keyed by tuple -> set of masses
e2map = {}
for sigma in product((0,1,-1), repeat=H):
    cells = [(c, s) for c, s in enumerate(sigma) if s]
    beta = len(cells)
    if beta < 2: continue
    e2 = tuple(evec(cells, 2)[2])
    e2map.setdefault(e2, set()).add(beta)

print(f"distinct e2(B) values: {len(e2map)}")

hits = {}   # (alpha, beta) -> count
checked = 0
for sigma in product((0,1,-1), repeat=H):
    cells = [(c, s) for c, s in enumerate(sigma) if s]
    alpha = len(cells)
    if alpha < 3: continue
    ev = evec(cells, 3)
    e1, e3 = ev[1], ev[3]
    # w = -zeta'^{-1} e3 = -zeta^{15}e3 = +zeta^7 e3  (since zeta^8=-1: zeta^{-1} = -zeta^7)
    w = mul_mono(e3, 7, 1)
    v = solve_int(e1, w)
    checked += 1
    if v is not None and v in e2map:
        for beta in e2map[v]:
            hits[(alpha, beta)] = hits.get((alpha, beta), 0) + 1
print(f"A-configs checked (alpha>=3): {checked}")
print("X3-death (alpha, beta) hit counts over ALL pair-free pairs at n=32:")
for k in sorted(hits): print("  ", k, hits[k])
core = {k: v for k, v in hits.items() if k[0] >= 3 and k[1] >= 3}
print(f"CORE deaths (alpha>=3 AND beta>=3): {sum(core.values()) if core else 0}")
if core: print("  core cells:", sorted(core))
