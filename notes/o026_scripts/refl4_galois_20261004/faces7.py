import numpy as np, itertools
from collections import Counter
Gc = np.load('phi7_coeffs.npy'); n1 = 7
supp = np.argwhere(Gc != 0); A = supp - 4
coef = Gc[tuple(supp.T)]
rng = np.random.default_rng(2)
def ev_face(mask, sig):
    idx = A[mask]; c = coef[mask]
    return np.sum(c * np.prod(sig[None, :] ** idx, axis=1))
def rnd(k): return np.exp(2j * np.pi * rng.random(k)) * np.exp(rng.normal(0, 0.3, k))
# (a) the e_1 face with 2 and 3 antipodal pairs among the other six
F1 = A[:, 0] == 4
for npairs in (0, 1, 2, 3):
    s = rnd(7); s[0] = 1.0
    for p in range(npairs): s[2 + 2 * p] = -s[1 + 2 * p]
    print(f"e1-face with {npairs} antipodal pairs among the others: |F1| = {abs(ev_face(F1, s)):.3e}")
# full Phi_7 with 2 pairs (sanity: must vanish)
s = rnd(7); s[2] = -s[1]; s[4] = -s[3]; print("Phi_7 with two antipodal pairs:", abs(np.sum(coef * np.prod(s[None, :] ** A, axis=1))))
# (b) faces in directions l in {-1,0,1}^7 up to permutation: (#+1, #-1); report face sizes; list the small faces
types = {}
for p in range(0, 8):
    for q in range(0, 8 - p):
        l = np.array([1] * p + [-1] * q + [0] * (7 - p - q))
        vals = A @ l; mx = vals.max(); face = np.flatnonzero(vals == mx)
        types[(p, q)] = (mx, len(face), face)
print("face sizes by direction type (#+1,#-1): ", {k: (v[0], v[1]) for k, v in sorted(types.items())})
# (c) edges: direction e1 - e2 is orthogonal to l with l1 = l2; take l = (1,1,0,...), (1,1,-1,...), (1,1,1,-1,..) etc and print the faces' monomials when small
for key in [(2, 0), (2, 1), (2, 5), (1, 1), (1, 0), (1, 6), (3, 4), (4, 3)]:
    mx, sz, face = types[key]
    if sz <= 12:
        print(" direction", key, "max", mx, "face monomials:", [tuple(A[f]) + (int(coef[f].imag),) for f in face])
# (d) vertex types: sorted support vectors; convex hull of the sorted set, vertices exposed by strictly descending directions
S = np.unique(-np.sort(-A, axis=1), axis=0)   # sorted descending
print("distinct sorted types:", len(S))
from scipy.spatial import ConvexHull
hull = ConvexHull(S)
V = S[hull.vertices]
# keep vertices exposed by some strictly descending l: test with random descending l
exp = set()
for _ in range(20000):
    l = -np.sort(-rng.normal(size=7)); l = l - l.mean()*0  
    exp.add(int(np.argmax(S @ l)))
Vexp = S[sorted(exp)]
print("hull vertices of sorted set:", len(V), "; exposed by descending directions:", len(Vexp))
for v in Vexp: print("  ", tuple(v), " degree", v.sum())
