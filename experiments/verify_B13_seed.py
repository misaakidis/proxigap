"""Verify B13: for t > m2, N_t ≤ C(M, m2+1) / C(t, m2+1)."""
import itertools
import random
import math
from collections import Counter

random.seed(4)
p, n, k = 17, 8, 2
X = [pow(2, i, p) for i in range(n)]
CW = [
    tuple((a + b * x) % p for x in X)
    for a, b in itertools.product(range(p), repeat=k)
]

def m2_of(f2):
    return max(sum(c[i] == f2[i] for i in range(n)) for c in CW)

def Nt_map(f1, f2):
    Z = {i for i in range(n) if f2[i] == 0}
    M = n - len(Z)
    m2 = m2_of(f2)
    out = {}
    for t in range(m2 + 1, M + 1):
        cnt = 0
        for c in CW:
            ctr = Counter()
            for i in range(n):
                if i in Z:
                    continue
                gam = ((c[i] - f1[i]) * pow(f2[i], -1, p)) % p
                ctr[gam] += 1
            if any(s >= t for s in ctr.values()):
                cnt += 1
        out[t] = cnt
    return M, m2, out

fails = 0
for trial in range(300):
    f1 = [random.randrange(p) for _ in range(n)]
    if trial % 3 == 0:
        u = list(CW[random.randrange(len(CW))])
        f2 = u[:]
        for j in random.sample(range(n), 3):
            f2[j] = (f2[j] + random.randrange(1, p)) % p
    else:
        f2 = [random.randrange(p) for _ in range(n)]
    if all(x == 0 for x in f2):
        continue
    M, m2, Nt = Nt_map(f1, f2)
    s0 = m2 + 1
    for t, N in Nt.items():
        if t < s0:
            continue
        bound = math.comb(M, s0) / math.comb(t, s0)
        if N > bound + 1e-9:
            fails += 1
            print("FAIL", N, bound, "m2", m2, "t", t)

print("B13 fails:", fails)
raise SystemExit(0 if fails == 0 else 1)
