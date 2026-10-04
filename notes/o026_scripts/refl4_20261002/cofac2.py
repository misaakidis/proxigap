import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cofac import cofactor, t
import sympy
from sympy import Poly, factor_list, cyclotomic_poly, totient
ks = eval(sys.argv[1])
e0, es, K = cofactor(ks)
print(f"ks={ks}: deg K={K.degree()}, exact e0={e0}, e={es}")
c, facs = factor_list(K.as_expr())
# identify cyclotomic factors Phi_d (d up to 400)
cyc = {}
for d in range(1, 400):
    cyc[Poly(cyclotomic_poly(d, t), t).as_expr()] = d
tot_cyc = 0
for fa, mu in facs:
    F = Poly(fa, t); d = F.degree()
    tag = f"Phi_{cyc[fa]}" if fa in cyc else ("Phi_d(-t) for d=%d" % cyc[Poly(fa.subs(t, -t), t).as_expr()] if Poly(fa.subs(t,-t),t).as_expr() in cyc else "NOT cyclotomic")
    if "Phi" in tag: tot_cyc += d * mu
    print(f"  deg {d:>3} x{mu}: {tag}" + ("" if "Phi" in tag else f"   coefficients: {F.all_coeffs()[:8]} ... (Mahler/leading {F.LC()}, const {F.all_coeffs()[-1]})"))
print(f"total cyclotomic degree in cofactor: {tot_cyc} of {K.degree()}")
