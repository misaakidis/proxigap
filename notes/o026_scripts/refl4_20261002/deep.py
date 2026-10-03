# The deep block: after dividing out all cyclotomic factors below the horizon, look at the cofactor C: ord_u(C mod 2), nu(C(1)), and the
# imbalance data (p,q) of the configuration, to see what decides b(C) in {0, 8}.
import sys, random, importlib.util, os
from shadow import build
from newton import lp_to_poly, poly_div_exact
from hurwitz import order_at
def nu2_gauss(z):
    a, b = z
    if a == 0 and b == 0: return None
    c = 0
    while (a + b) % 2 == 0:
        a, b = (a + b) // 2, (b - a) // 2; c += 1
    return c / 2
n0 = int(sys.argv[1]); n1 = int(sys.argv[2]); S = int(sys.argv[3]); rng = random.Random(int(sys.argv[4]))
labels = [1 + 4 * j for j in range(n0 // 4)]
for _ in range(S):
    ks = [((l + n0 * rng.randint(0, 1) + n0) % (2 * n0)) - n0 for l in rng.sample(labels, n1)]
    Q1, Q2, G = build(ks); G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    P, lo = lp_to_poly(G2); es = {}
    m = n0 // 2
    while m >= 1:
        D = [(1, 0)] + [(0, 0)] * (m - 1) + [(1, 0)]; e = 0
        while True:
            q = poly_div_exact(P, D)
            if q is None: break
            P = q; e += 1
        es[2 * m] = e; m //= 2
    e1 = 0
    while True:
        q = poly_div_exact(P, [(-1, 0), (1, 0)])
        if q is None: break
        P = q; e1 += 1
    C1 = (sum(a for a, b in P), sum(b for a, b in P))                      # C(1)
    Cbar = {i for i, (a, b) in enumerate(P) if (a + b) % 2}
    # ord_u of C mod 2
    lo2 = min(Cbar); PP = [0] * (max(Cbar) - lo2 + 1)
    for i in Cbar: PP[i - lo2] = 1
    w = 0
    while sum(PP) % 2 == 0:
        Q = [0] * (len(PP) - 1); c = 0
        for j in range(len(PP) - 1):
            c ^= PP[j]; Q[j] = c
        PP = Q; w += 1
    p = sum(1 for k in ks if k % 8 == 1); q = n1 - p
    print(f"ks={ks} (p,q)=({p},{q}) e={es} e1={e1} | cofactor: ord_u(C mod 2) = {w}, nu(C(1)) = {nu2_gauss(C1)}")
