# For configurations at horizon n0: the near-degeneration blocks of the cofactor (valuation, count) versus the folded structure at each rung.
import sys, random
from shadow import build
from newton import lp_to_poly, poly_div_exact
from weier import taylor_vals, newton_slopes
def folded(ks, m):
    """configuration at rung m (2m-th roots): points mod 2m; return (length mod fibres, number of fibres, number of double points, multiset)"""
    from collections import Counter
    c = Counter(k % (2 * m) for k in ks)
    fib = 0; dbl = 0; residue = Counter()
    for r, mult in list(c.items()):
        if r >= m: continue
        a = c.get(r, 0); b = c.get(r + m, 0)
        f = min(a, b); fib += f
        ra, rb = a - f, b - f
        if ra: residue[r] = ra
        if rb: residue[r + m] = rb
    length = sum(residue.values()); dbl = sum(v - 1 for v in residue.values() if v > 1)
    return length, fib, dbl
n0 = int(sys.argv[1]); n1 = int(sys.argv[2]); S = int(sys.argv[3]); rng = random.Random(int(sys.argv[4]))
labels = [1 + 4 * j for j in range(n0 // 4)]
for _ in range(S):
    ks = [((l + n0 * rng.randint(0, 1) + n0) % (2 * n0)) - n0 for l in rng.sample(labels, n1)]
    Q1, Q2, G = build(ks); G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    P, lo = lp_to_poly(G2); es = {}; m = n0 // 2
    while m >= 1:
        D = [(1, 0)] + [(0, 0)] * (m - 1) + [(1, 0)]; e = 0
        while True:
            q = poly_div_exact(P, D)
            if q is None: break
            P = q; e += 1
        es[m] = e; m //= 2
    while True:
        q = poly_div_exact(P, [(-1, 0), (1, 0)])
        if q is None: break
        P = q
    blocks = [(str(v), c) for v, c in newton_slopes(taylor_vals(P)) if v > 0]
    fold_info = {m: folded(ks, m) for m in (n0 // 2, n0 // 4, n0 // 8)}
    lv = sorted((((ks[i] - ks[l]) & -(ks[i] - ks[l])).bit_length() - 1) for i in range(n1) for l in range(i + 1, n1))
    print(f"ks={ks} | near blocks {blocks} | orders e_m {es} | folded (len,fibres,double) at rungs {n0//2},{n0//4},{n0//8}: {fold_info} | levels {lv}")
