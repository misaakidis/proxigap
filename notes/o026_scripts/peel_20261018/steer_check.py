"""validate steer_np.joint against brute force at small L, and the union bound against the exact E[max(2,P) W]."""
import itertools, numpy as np
from math import comb
from steer_np import joint, bound
L, K = 16, 5
ok = True
invs = [lambda a: (0 - a) % L, lambda a: (3 - a) % L, lambda a: (2 - a) % L, lambda a: (a + L // 2) % L]
Ts = [lambda a: (1 - a) % L, lambda a: (5 - a) % L, lambda a: (3 - a) % L]
for i1 in invs:
    for i2 in Ts:
        Jd = joint(i1, i2, L, K, L // 2, L // 2)
        bf = np.zeros_like(Jd)
        for C in itertools.combinations(range(L), K):
            Cs = set(C)
            f1 = sum(1 for a in range(L) if a < i1(a) and a not in Cs and i1(a) not in Cs)
            f2 = sum(1 for a in range(L) if a < i2(a) and a not in Cs and i2(a) not in Cs)
            bf[f1, f2] += 1
        ok &= np.allclose(Jd, bf)
print("DP matches brute force at L = 16:", ok)
# exact E[max(2,P) W] by brute force vs the union bound
ex = 0
for C in itertools.combinations(range(L), K):
    Cs = set(C)
    P = max([sum(1 for a in range(L) if a < (k - a) % L and a not in Cs and (k - a) % L not in Cs) for k in range(L)] + [sum(1 for a in range(L // 2) if a not in Cs and a + L // 2 not in Cs)])
    W = max(m * (m - 1) for m in [sum(1 for a in range(L) if a < (j - a) % L and a not in Cs and (j - a) % L not in Cs) for j in range(1, L, 2)])
    ex += max(2, P) * W
print("exact E[B] =", ex / comb(L, K), " union bound =", bound(L, K, None))
