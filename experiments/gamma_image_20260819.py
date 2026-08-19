"""THE DECIDING MEASUREMENT.  The middle-e_j family is ~ (n/4) x crystal (proved structurally:
reflection involutions x the crystal one rung below).  T4 bounds DISTINCT gamma, so everything
turns on the image size of  T -> gamma(T).  Computed exactly: for each family member T, set
S = T^c, reduce x^{d1} mod V_S (d1 = s0+j-1) and read gamma = -[x^{s0-2}]."""
import itertools, sys
import numpy as np
from math import comb, log2
exec(open('experiments/mixed_radix_attack_20260819.py').read().split('print(f"{\'n\':>4}')[0])

def gamma_of(Svals, d1, p):
    s0 = len(Svals)
    c = [1]                                        # V_S coefficients, low->high
    for x in Svals:
        nc = [0]*(len(c)+1)
        for i, v in enumerate(c):
            nc[i+1] = (nc[i+1]+v) % p; nc[i] = (nc[i]-v*x) % p
        c = nc
    r = [0]*s0; r[s0-1] = 1 if d1 >= s0 else 0     # start from x^{s0} reduced
    if d1 < s0: return None
    cur = [0]*s0
    cur[0] = 1                                     # x^0
    for _ in range(d1):                            # multiply by x, reduce, d1 times
        top = cur[s0-1]
        cur = [0] + cur[:s0-1]
        if top:
            for i in range(s0): cur[i] = (cur[i] - top*c[i]) % p
    return (-cur[s0-2]) % p, cur[s0-1] % p

print(f"{'n':>4} {'m':>4} {'j':>3} {'s0':>4} {'d1':>4} | {'family':>9} {'distinct gamma':>15} "
      f"{'distinct%':>10} | {'crystal':>9} {'GAP bits':>9} {'log2(n/4)':>10}")
print("-"*104)
for n in [12, 16, 20, 24, 28]:
    m = n//2
    if m % 2: continue
    j = m//2; s0 = n-m; k = s0-2; d1 = s0+j-1
    p = find_p(n, 10**6); L = np.array(domain(n, p), dtype=np.int64)
    fam = []
    it = itertools.combinations(range(n), m)
    while True:
        batch = list(itertools.islice(it, 300000))
        if not batch: break
        IDX = np.array(batch, dtype=np.int64); V = L[IDX]
        e = np.zeros((len(batch), m+1), dtype=np.int64); e[:,0] = 1
        for t in range(m):
            x = V[:,t][:,None]; e[:,1:] = (e[:,1:] + x*e[:,:-1]) % p
        for h in np.nonzero(e[:, j] == 0)[0]: fam.append(batch[h])
        del IDX, V, e
    gam = set()
    full = set(range(n))
    for T in fam:
        S = sorted(full - set(T))
        g, chk = gamma_of([int(L[i]) for i in S], d1, p)
        if chk == 0: gam.add(g)            # chk = h_j(S) must vanish (family condition)
    cry = comb(n//2, m//2)
    print(f"{n:>4} {m:>4} {j:>3} {s0:>4} {d1:>4} | {len(fam):>9} {len(gam):>15} "
          f"{100*len(gam)/len(fam) if fam else 0:>9.1f}% | {cry:>9} "
          f"{log2(len(gam)/cry) if gam else 0:>9.2f} {log2(n/4):>10.2f}")
    sys.stdout.flush()
