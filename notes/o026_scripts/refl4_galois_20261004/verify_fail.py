# Exact check of the (Steep) failures reported by the folded census: unfolded Newton polygon, exact content incl. Phi_128, horizon valuation.
import sys
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from galois1 import build, lp_sub_it, mod_1pi, ord_at_1, newton, taylor_vals, exact_content
from shadow import val_level, horizon
n0 = 64
for s in sys.argv[1:]:
    ks = eval(s); Q1, Q2, G = build(ks); G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    w0 = ord_at_1(mod_1pi(G2)); segs = newton(taylor_vals(G2)); es, M = exact_content(G2, n0)
    w0h, ms = horizon(G2)
    print(f"ks={ks}: w0={w0} M={M} near={w0-M} e_m={ {m:e for m,e in es.items() if e} }")
    print(f"   polygon (nu<=1): {[(str(a),L,int(h)) for a,L,h in segs if a <= 1]}")
    print(f"   m*(G'') = {ms}; v_64(G''(zeta_128)) = {val_level(G2, 64)} vs w0 = {w0}; v_128 = {val_level(G2, 128)}; v_256 = {val_level(G2, 256)}")
    pq = newton(taylor_vals(Q1)); esq, Mq = exact_content(Q1, n0)
    print(f"   Q1: w0={ord_at_1(mod_1pi(Q1))} M={Mq} e_m={ {m:e for m,e in esq.items() if e} } polygon={[(str(a),L,int(h)) for a,L,h in pq if a <= 1]}")
