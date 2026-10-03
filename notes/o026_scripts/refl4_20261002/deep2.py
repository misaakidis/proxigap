import sys
from shadow import build
from newton import lp_to_poly, poly_div_exact
from weier import taylor_vals, newton_slopes
for ks in eval(sys.argv[1]):
    n0 = 64
    Q1, Q2, G = build(ks); G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    P, lo = lp_to_poly(G2); m = n0 // 2
    while m >= 1:
        D = [(1, 0)] + [(0, 0)] * (m - 1) + [(1, 0)]
        while True:
            q = poly_div_exact(P, D)
            if q is None: break
            P = q
        m //= 2
    while True:
        q = poly_div_exact(P, [(-1, 0), (1, 0)])
        if q is None: break
        P = q
    print(f"ks={ks}: cofactor small roots (valuation, count): {[(str(v), c) for v, c in newton_slopes(taylor_vals(P)) if v > 0]}")
