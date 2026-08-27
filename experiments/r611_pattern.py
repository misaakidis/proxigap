from itertools import combinations
from math import comb

def top_line(h, parity, u, v):
    P = [c for c in range(h) if c % 2 == parity]
    S = P + [u, v]
    m = len(S); N = comb(m, 3)
    tot = sum(sum(T)//h for T in combinations(S, 3))
    return tot % 2 == (N//2) % 2

for h in (16, 32):
    print(f"h={h}: survivors (parity, u, v, (u+v) mod values):")
    surv = []
    for parity in (0,1):
        others = [c for c in range(h) if c % 2 != parity]
        for u, v in combinations(others, 2):
            if (u-v) % 4: continue
            if top_line(h, parity, u, v):
                surv.append((parity, u, v))
    for p,u,v in surv:
        print(f"   p={p} u={u:3d} v={v:3d}  u+v={u+v:3d}  (u+v)mod8={(u+v)%8}  (u+v)mod16={(u+v)%16}  (u-v)mod8={(u-v)%8}  u mod 8={u%8} v mod 8={v%8}")
