"""Schur-(K1) test, a = 2: for t-sets T of mu_n, the Plucker coordinates m_ij(T) = r0_i r1_j - r0_j r1_i (2-row dual Jacobi-Trudi minors,
Schur polynomials in the 2 x t box) over Z[zeta].  Which vanish, and do they vanish on any PAIR-FREE set?"""
import itertools, sys, collections
sys.path.insert(0, 'experiments')
from ns1006s_schur_32 import ring
from ns1006i_td_lib import es
def run(n, t):
    z, add, neg, mul = ring(n); h = n // 2; N = t + 2
    O = [0] * h; res = collections.Counter(); pf = collections.Counter(); ex = {}
    for T in itertools.combinations(range(n), t):
        if T[0] != 0: continue                                     # up to rotation
        e = es(n, T); c = [e[k] if k % 2 == 0 else neg(e[k]) for k in range(t + 1)]
        r0 = c + [O]; r1 = [O] + c
        free = not any((a + h) % n in T for a in T)
        for i in range(N):
            for j in range(i + 1, N):
                m = add(mul(r0[i], r1[j]), neg(mul(r0[j], r1[i])))
                if not any(m):
                    res[(i, j)] += 1
                    if free: pf[(i, j)] += 1; ex.setdefault((i, j), T)
    print(f"n={n} t={t}: coordinates that vanish somewhere (sets containing 0): {dict(sorted(res.items()))}")
    print(f"          of which on pair-free sets: {dict(sorted(pf.items()))}   examples: {ex}")
for n, t in ((16, 4), (16, 5), (32, 4), (16, 6)): run(n, t)
