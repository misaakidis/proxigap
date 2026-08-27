# Ladder top line on the complement class S = Z/h \ {c, c+h/2}: K = sum_T floor(sigma/h), need K = N/2 (mod 2) to survive.
# Measure K mod 2 and N/2 mod 2 across h and c; also decompose K = K(full) - K(touching) for the proof.
from itertools import combinations
from math import comb

for h in (8, 16, 32, 64, 128):
    N = comb(h-2, 3)
    vals = set()
    for c in (0, 1, 2, 3, h//4, h//2-1):
        S = [x for x in range(h) if x not in (c, c + h//2)]
        K = sum(sum(T)//h for T in combinations(S, 3)) % 2
        vals.add((c, K))
    Kfull = sum(sum(T)//h for T in combinations(range(h), 3)) % 2
    print(f"h={h}: N/2 mod 2 = {(N//2)%2}; K(full) mod 2 = {Kfull}; K(complement) per c: {sorted(vals)}")
