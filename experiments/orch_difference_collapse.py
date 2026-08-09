"""Lambda_max <= N_0 : the max over fibres collapses to ONE total count.

If c, c' lie in the same fibre then d = c - c' lies in the ternary box and has
zero syndrome; distinct c give distinct d.  So for EVERY z,
        Lambda(z) <= N_0 := #{ d in {-1,0,1}^n : sigma(d) = 0, d a difference }.
No max, no sum over z.  This measures how lossy that is.
"""
from itertools import combinations
from collections import defaultdict
p, q = 97, 2
def prim_root(N,p):
    for x in range(2,p):
        if pow(x,N,p)==1 and all(pow(x,d,p)!=1 for d in range(1,N)): return x
print(f"{'cell':>14} {'pop':>9} {'Lam_max':>8} {'N_0':>9} {'N_0/Lam_max':>12} {'3^n bound':>12}")
for n, m in [(16,4),(16,5),(16,6),(16,7),(32,4),(32,5)]:
    w = prim_root(n,p)
    r1 = [pow(w,j,p) for j in range(n)]
    r2 = [x*x % p for x in r1]
    fib = defaultdict(list)
    for S in combinations(range(n), m):
        a = sum(r1[j] for j in S) % p
        b = sum(r2[j] for j in S) % p
        fib[(a,b)].append(S)
    pop = sum(len(v) for v in fib.values())
    Lmax = max(len(v) for v in fib.values())
    diffs = set()
    for v in fib.values():
        if len(v) < 2: continue
        masks = []
        for S in v:
            u = 0
            for j in S: u |= 1 << j
            masks.append(u)
        for i in range(len(masks)):
            for k in range(len(masks)):
                diffs.add((masks[i] & ~masks[k], masks[k] & ~masks[i]))
    N0 = len(diffs)
    print(f"{str((n,m)):>14} {pop:>9} {Lmax:>8} {N0:>9} {N0/Lmax:>12.1f} {3**n:>12.3g}")
