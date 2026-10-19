"""Does the base of the fold-tower hierarchy (accidental short relations among 32nd roots of unity mod p, the 2-adic shadow)
propagate to the top (accidents of the window minor on 14-subsets)?  For the 100 split primes of irreg/poisson_mean10.txt
(exact orbit-level accident counts 0/1/2), compute J_{s,1}(mu_32 mod p) for s = 2, 3, 4 exactly, subtract the exact (char-0)
part (which is prime-independent: computed once in Z[zeta_32]), and correlate the accidental additive energies with the top counts."""
import sys, math
import numpy as np
from collections import Counter
from itertools import product
sys.path.insert(0, 'jacobi'); from jacobi_tower import primitive_root
N = 32; phi = 16
def zpow(e):
    e %= N; v = [0]*phi
    if e < phi: v[e] = 1
    else: v[e-phi] = -1
    return tuple(v)
exact = {}
for s in (2, 3, 4):
    c = Counter()
    for tup in product(range(N), repeat=s):
        v = [0]*phi
        for t in tup:
            z = zpow(t); v = [a+b for a, b in zip(v, z)]
        c[tuple(v)] += 1
    exact[s] = sum(x*x for x in c.values())
print("exact J_{s,1} in Z[zeta_32] (diagonal + PTE):", exact)
rows = [l.split() for l in open('irreg/poisson_mean10.txt') if l.strip()]
data = []
for r in rows:
    p = int(r[0]); w = int(r[1]); top = (int(r[2]) - 11440)//32
    H = np.array([pow(w, j, p) for j in range(N)], dtype=np.int64)
    acc = {}
    S = H.copy()
    for s in (2, 3, 4):
        S = (S[:, None] + H[None, :]).ravel() % p          # all s-fold sums (ordered)
        cnt = np.bincount(S, minlength=p)
        J = int((cnt.astype(np.int64)**2).sum()); acc[s] = J - exact[s]
    data.append((p, top, acc[2], acc[3], acc[4]))
A = np.array(data, dtype=float)
print("primes:", len(A), " top accident orbits: mean %.2f" % A[:,1].mean())
for i, s in ((2, 2), (3, 3), (4, 4)):
    col = A[:, i]; rnd = (N**(2*s)) / A[:, 0]
    print("s = %d: accidental J mean %.1f (random N^{2s}/p mean %.1f), zero at %d primes, max %d" % (s, col.mean(), rnd.mean(), (col == 0).sum(), col.max()))
    c = np.corrcoef(col, A[:, 1])[0, 1]
    print("       correlation with top accident count: %.3f ; mean top count at primes with base = 0: %.2f, with base > 0: %.2f" % (c, A[col == 0, 1].mean() if (col == 0).any() else float('nan'), A[col > 0, 1].mean() if (col > 0).any() else float('nan')))
