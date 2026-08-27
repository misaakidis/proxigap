from itertools import combinations
from math import comb
for h in (8, 16, 32, 64):
    bad = 0
    for c in range(h//2):
        S = [x for x in range(h) if x not in (c, c + h//2)]
        K = sum(sum(T)//h for T in combinations(S, 3)) % 2
        if K != 1: bad += 1
    print(f"h={h}: K(complement) = 1 for all c: {'YES' if bad == 0 else f'NO ({bad} exceptions)'}")
