import itertools
from math import comb
from steer_np2 import refined_bound
L, K = 16, 5
ex = 0
for C in itertools.combinations(range(L), K):
    Cs = set(C)
    orb = lambda inv: sum(1 for a in range(L) if a < inv(a) and a not in Cs and inv(a) not in Cs)
    P = max([orb(lambda a, k=k: (k - a) % L) for k in range(L)] + [orb(lambda a: (a + L // 2) % L)])
    W = max(m * (m - 1) for m in [orb(lambda a, k=k: (k - a) % L) for k in range(L)])
    ex += max(9, P) * W
print("L = 16: exact refined E[B] =", ex / comb(L, K), " union bound =", refined_bound(L, K))
