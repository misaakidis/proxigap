# Degeneration formula test:  w0(C) == sum_{m < n0} phi(2m) e_m(C) + e_1(C)  where e_m = order of vanishing of G'' at zeta_{2m}, e_1 at t = 1.
import sys, random, importlib.util, os
from shadow import build
spec = importlib.util.spec_from_file_location("fq", os.path.expanduser("~/source/proxigap/experiments/o026fq_steep_at_horizon.py"))
fq = importlib.util.module_from_spec(spec); spec.loader.exec_module(fq)
def order_at(G2, m):
    """order of vanishing at a primitive 2m-th root of unity (m power of 2, m>=1; m=0 means t=1): derivatives evaluated in Z[i][t]/(t^m+1)."""
    items = list(G2.items())
    for j in range(0, 400):
        if m == 0:
            re = sum(a * ff for e, (a, b) in items for ff in [falling(e, j)]); im = sum(b * falling(e, j) for e, (a, b) in items)
            if re or im: return j
        else:
            vec = [[0, 0] for _ in range(m)]
            for e, (a, b) in items:
                f = falling(e, j)
                if f == 0: continue
                k = (e - j) % (2 * m); s = 1
                if k >= m: k -= m; s = -1
                vec[k][0] += s * a * f; vec[k][1] += s * b * f
            if any(v != [0, 0] for v in vec): return j
    return None
def falling(e, j):
    r = 1
    for i in range(j): r *= (e - i)
    return r
n0 = int(sys.argv[1]); n1 = int(sys.argv[2]); S = int(sys.argv[3]); rng = random.Random(int(sys.argv[4]))
labels = [1 + 4 * j for j in range(n0 // 4)]
hits = 0
for _ in range(S):
    ks = [((l + n0 * rng.randint(0, 1) + n0) % (2 * n0)) - n0 for l in rng.sample(labels, n1)]
    Q1, Q2, G = build(ks); G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    w0 = fq.w0_shadow(ks)
    es = {}; total = 0; m = n0 // 2
    while m >= 1:
        es[2 * m] = order_at(G2, m); total += m * es[2 * m]; m //= 2
    es[1] = order_at(G2, 0); total += es[1]
    ok = (total == w0); hits += ok
    print(f"ks={ks}: w0={w0}  sum phi(2m)e_m + e_1 = {total}  orders {es}  {'OK' if ok else 'DEEP ZEROS: ' + str(w0 - total)}")
print(f"{hits}/{S} configurations: w0 fully accounted for by degenerate rungs")
