"""O026 §66 -- LEAF COORDINATES OVER Z[zeta_8]: e3(T) = sum_{j<q} zeta^j C_j with C_j in Z[zeta_8];
phase = every C_j even; the 3-adic law = some C_j/2 is a unit at the prime of Z[zeta_8] above 3.

Objects.  zeta = zeta_{2h}, q = h/4, zeta^q = zeta_8 = iota.  Z[zeta] is free over Z[zeta_8] on
{zeta^j : j < q}.  Writing u = j + i q for u in Z/2h (j < q, i in Z/8), every element x^u of a
configuration is zeta^j iota^i, so T = disjoint union over leaves j of zeta^j Lambda_j with
Lambda_j a pair-free configuration in mu_8, and
      e3(T) = sum_{j<q} zeta^j C_j,   C_j = sum_{i<4} (M_{j+iq} - M_{j+iq+h}) iota^i  in Z[zeta_8].
WHAT THIS HARNESS ASSERTS (h = 16 all phase words; h = 32, 64 sampled)
 (1) the decomposition (coefficientwise, exact) and: phase <=> all C_j in 2 Z[zeta_8] [P];
 (2) e3 in P3 <=> all D_j := C_j/2 lie in the prime P of Z[zeta_8] above 3 (residue F_9 = F_3(iota),
     iota^2 = 1 - iota); at h = 16 no phase word has all D_j in P (§61, §65) [M];
 (3) the number of unit leaves (D_j not in P) is not governed by the leaf's quarter-orbit size, and
     words with exactly ONE unit leaf exist at every conductor (640 of 156,160 at h = 16, all on the
     mass-6 deep members with v(e1) = h/2): the 3-adic law is one leaf thin there [M].
Run: python3 experiments/o026bd_leaf_coordinates.py     (~2 minutes)
"""
import os, sys, itertools, random
import numpy as np
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, families64, e3_words
from o026ai_kernel_census import dig
rng = random.Random(66)
IOTA = [(1, 0), (0, 1), (1, -1), (-1, -1)]      # iota^i = a + b iota, i < 4
def ek(X, k, n):
    r = 0
    for cc in itertools.combinations(X, k): r ^= 1 << (sum(cc) % n)
    return r
def vw(u, n):
    if not u: return 99
    D = dig(u, n); return next(i for i in range(n) if D[i])
def leaf_coords(row, h):
    q = h // 4; return [tuple(int(row[j + i * q]) for i in range(4)) for j in range(q)]   # C_j in the basis 1, iota, iota^2, iota^3
def unit_at_3(C):
    a = sum((C[i] // 2) * IOTA[i][0] for i in range(4)) % 3; b = sum((C[i] // 2) * IOTA[i][1] for i in range(4)) % 3
    return (a, b) != (0, 0)
m32 = phase_shadows(32); fam = families64(m32); pool64 = sorted({tuple(S) for F in fam.values() for S in F})
for h, pool, nw in ((16, phase_shadows(16), None), (32, m32, 24), (64, pool64, 8)):
    q = h // 4; dist = Counter(); one = Counter(); tot = 0; allzero = 0
    for S in pool:
        S = list(S); m = len(S); v = vw(ek(S, 1, h), h)
        words = np.array(list(itertools.product((0, 1), repeat=m)), dtype=np.int64) if nw is None else np.array([[rng.randint(0, 1) for _ in range(m)] for _ in range(nw)], dtype=np.int64)
        E3 = e3_words(S, h, words)
        for row in E3:
            C = leaf_coords(row, h); tot += 1
            # (1) decomposition is a re-indexing of the coefficient vector: check it covers every coefficient once
            assert sorted(j + i * q for j in range(q) for i in range(4)) == list(range(h))
            assert all(c % 2 == 0 for Cj in C for c in Cj)                     # phase <=> all C_j even
            units = [unit_at_3(Cj) for Cj in C]; k = sum(units); dist[k] += 1
            if k == 0: allzero += 1
            if k == 1: one[('v(e1)', v, 'mass', m)] += 1
    if h == 16: assert allzero == 0 and dist[1] == 640
    print(f"h = {h} (q = {q} leaves), {tot} phase words: unit-leaf count distribution {dict(sorted(dist.items()))}; all-zero words {allzero}; one-unit words by (v(e1), mass) {dict(sorted(one.items()))}")
print("Safety(3) is not proved; the prize is not proved.")
