# Newton polygon at t=1 of the folded core: its small roots are the fold's near roots; slopes, lengths, residue polynomials.
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from folded_fac import folded, cyc, t
from resid import lower_hull, v2, f2_factor, f2_str
from sympy import Poly, factor_list
from fractions import Fraction
from math import comb
def core_of(ks, n):
    F = folded(ks, n); c, facs = factor_list(F.as_expr())
    cores = [Poly(fa, t) for fa, mu in facs if fa not in cyc and Poly(fa, t).degree() > 1]
    return c, cores[0]
for ks, n in [([1,5,9,13,17], 32), ([1,5,9,45,49], 32), ([61,53,13,-39,-31,5,-27], 64), ([33,-19,21,49,57,41,-3], 64), ([21,53,9,-47,-3,13,-31], 64), ([45,61,29,9,33,-23,-63], 64)]:
    c, core = core_of(ks, n)
    co = core.all_coeffs()[::-1]            # low -> high
    D = len(co) - 1
    cx = [sum(co[e] * comb(e, j) for e in range(j, D + 1)) for j in range(D + 1)]   # expansion in x = t-1
    w = next(j for j in range(D + 1) if cx[j] % 2)
    pts = [(j, v2(cx[j])) for j in range(w + 1) if cx[j]]
    hull = lower_hull(pts)
    segs = []
    for (j1, v1), (j2, vv) in zip(hull, hull[1:]):
        if v1 <= vv: continue
        s = Fraction(v1 - vv, j2 - j1); L = s.denominator; p = 0
        for i in range((j2 - j1) // L + 1):
            j = j1 + i * L; vj = v1 - i * s.numerator
            if cx[j] and v2(cx[j]) == vj: p |= 1 << i
        segs.append((str(s), j2 - j1, v1 - vv, f2_str(p)))
    print(f"ks={ks} n={n}: content {c}, core deg {D}, Boolean order of core {w} (= w0 - 36 - n v2(c)?), core(1) = {cx[0]} (v2 {v2(cx[0])}); Newton segments (nu, length, height, residue poly): {segs}", flush=True)
