# Factor the FOLDED certificate G''^{(n)} = G'' mod (t^{2n}-1) over Z (degree < 2n): the exact 2-power cyclotomic part,
# other cyclotomic factors, and the non-cyclotomic core that carries the accidents at the polygon's primes.
import sys, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resid import integer_G
from sympy import Poly, factor_list, cyclotomic_poly, resultant, factorint, symbols
t = symbols('t')
cyc = {Poly(cyclotomic_poly(d, t), t).as_expr(): d for d in range(1, 600)}
def folded(ks, n):
    f = integer_G(ks); N = 2 * n; h = {}
    for e, g in f.items(): h[e % N] = h.get(e % N, 0) + g
    P = [0] * N
    for e, g in h.items(): P[e] = g
    return Poly(list(reversed(P)), t)
if __name__ == "__main__":
    for ks, n in [([1,5,9,13,17], 32), ([1,5,9,45,49], 32), ([5,9,13,49,21], 32), ([1,37,9,13,17], 32), ([1,5,9,13,17,21,25], 32),
                  ([61,53,13,-39,-31,5,-27], 64), ([45,61,29,9,33,-23,-63], 64), ([33,-19,21,49,57,41,-3], 64), ([21,53,9,-47,-3,13,-31], 64)]:
        t0 = time.time()
        F = folded(ks, n)
        c, facs = factor_list(F.as_expr())
        two = sorted(cyc[fa] for fa, mu in facs if fa in cyc and (cyc[fa] & (cyc[fa] - 1)) == 0 for _ in range(mu))
        oth = sorted(cyc[fa] for fa, mu in facs if fa in cyc and (cyc[fa] & (cyc[fa] - 1)) != 0 for _ in range(mu))
        cores = [(Poly(fa, t), mu) for fa, mu in facs if fa not in cyc]
        print(f"ks={ks} n={n}: deg {F.degree()}, content {c}; 2-power cyclotomic d's: {two}; other cyclotomic d's: {oth}; cores: {[(P.degree(), mu) for P, mu in cores]}", flush=True)
        for P, mu in cores:
            co = P.all_coeffs()
            R = resultant(P.as_expr(), t**n + 1, t)
            print(f"   core deg {P.degree()}: in t^4: {all(co[i]==0 for i in range(len(co)) if (len(co)-1-i)%4)}, reciprocal: {co==co[::-1]}, lead {co[0]} const {co[-1]}; every-4th coeffs {co[::4]}; Res(core, t^{n}+1) = {factorint(abs(R)) if R else 0}", flush=True)
        print(f"   ({time.time()-t0:.1f}s)", flush=True)
