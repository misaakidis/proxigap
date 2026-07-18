"""Verify Theorem A2.c− (Nt_attack): for t > m2,
  N_t ≤ C(M, t)  where M = n − |Z|.
Also check e2 = 0, t = k+1 ⇒ N_t ≤ A(t) = C(M,t)·q^{0}.
"""
import itertools
import random
import math
from collections import Counter

random.seed(2)
p, n, k = 17, 8, 2
X = [pow(2, i, p) for i in range(n)]
CW = [
    tuple((a + b * x) % p for x in X)
    for a, b in itertools.product(range(p), repeat=k)
]

def m2_of(f2):
    return max(sum(c[i] == f2[i] for i in range(n)) for c in CW)

def N_and_M(f1, f2, t):
    Z = {i for i in range(n) if f2[i] == 0}
    M = n - len(Z)
    Nt = 0
    for c in CW:
        ctr = Counter()
        for i in range(n):
            if i in Z:
                continue
            gam = ((c[i] - f1[i]) * pow(f2[i], -1, p)) % p
            ctr[gam] += 1
        if any(v >= t for v in ctr.values()):
            Nt += 1
    return Nt, M

def rw():
    return [random.randrange(p) for _ in range(n)]

fails = 0
for _ in range(50):
    f1, f2 = rw(), rw()
    if all(v == 0 for v in f2):
        continue
    m2 = m2_of(f2)
    for t in range(m2 + 1, n + 1):
        Nt, M = N_and_M(f1, f2, t)
        if Nt > math.comb(M, t):
            fails += 1
            print("FAIL bound", Nt, math.comb(M, t), "e2", m2 - k, "t", t)

print("bound fails:", fails)

# e2 = 0 slice
e2_samples = 0
e2_fail = 0
max_Nt = 0
for _ in range(2000):
    f2 = rw()
    if m2_of(f2) != k:
        continue
    f1 = rw()
    t = k + 1
    Nt, M = N_and_M(f1, f2, t)
    e2_samples += 1
    max_Nt = max(max_Nt, Nt)
    if Nt > math.comb(M, t):
        e2_fail += 1
print(f"e2=0 samples={e2_samples} fails={e2_fail} max N_{k+1}={max_Nt} C(M,k+1)={math.comb(n, k+1)}")
print("ALL OK" if fails == 0 and e2_fail == 0 else "FAILED")
raise SystemExit(0 if fails == 0 and e2_fail == 0 else 1)
