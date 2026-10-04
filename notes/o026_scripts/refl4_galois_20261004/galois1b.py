import sys
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from galois1 import *
from shadow import esym, lp_add, lp_scal, lp_mul
def build_a(ks):
    n1 = len(ks); m = (n1 - 1) // 2
    ys = [{k: (1, 0), -k: (1, 0)} for k in ks]; e = esym(ys)
    a = {}; b = {}
    for j in range(m + 1):
        a = lp_add(a, lp_scal(e[2 * j], 2 ** (m - j))); b = lp_add(b, lp_scal(e[2 * j + 1], -(2 ** (m - j))))
    s21 = lp_add(lp_mul(e[1], e[2]), e[3], -1)
    return a, b, s21
n0 = int(sys.argv[1])
for s in sys.argv[2:]:
    ks = eval(s); Q1, Q2, G = build(ks); a, b, s21 = build_a(ks)
    print(f"ks={ks}")
    for lab, f in (("Q1", Q1), ("a", a), ("s21", s21), ("b", b)):
        segs = newton(taylor_vals(f)); es, M = exact_content(f, n0); w0 = ord_at_1(mod_1pi(f))
        print(f"  {lab:4s} w0={w0:3d} M={M:3d} near={w0-M:3d} e_m={ {m:e for m,e in es.items() if e} } all slopes={[(str(s),L,int(h)) for s,L,h in segs]}")
