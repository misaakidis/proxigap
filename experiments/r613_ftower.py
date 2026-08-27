# R613: the F-tower on the Boolean family.
# F(w) = sum_T (-1)^{kappa_T + <w, 1_T>}, kappa_T = floor(cellsum/h) mod 2.  Death => F = 0.
# Mod-2 layer (F = 0 mod 4) proved <=> u = v mod 8 (R612).  Measure: max_w v2(F(w)) per member;
# prediction (congruence climbing): survivability of "F = 0 mod 8" <=> u = v mod 16, etc.
from itertools import combinations
from math import comb

def member_profile(h, parity, u, v):
    P = [c for c in range(h) if c % 2 == parity]
    S = P + [u, v]
    m = len(S)
    # signal g(mask) = sum over triples with that index-mask of (-1)^kappa
    g = [0]*(1 << m)
    for T in combinations(range(m), 3):
        cs = S[T[0]] + S[T[1]] + S[T[2]]
        kappa = (cs // h) & 1
        mask = (1 << T[0]) | (1 << T[1]) | (1 << T[2])
        g[mask] += -1 if kappa else 1
    # FWHT: F(w) = sum_mask g(mask) * (-1)^{popcount(mask & w)}
    n = 1 << m
    step = 1
    while step < n:
        for i in range(0, n, step*2):
            for j in range(i, i+step):
                a, b = g[j], g[j+step]
                g[j], g[j+step] = a+b, a-b
        step *= 2
    best = -1
    for w in range(n):
        x = g[w]
        if x == 0: return 'INF'   # some word makes F = 0 exactly
        v2 = (x & -x).bit_length() - 1
        if v2 > best: best = v2
    return best

for h in (16, 32):
    print(f"h={h}: (parity,u,v) -> v2(u-v) | max_w v2(F)   [death needs F=0; mod-4 line survivable iff max>=3]")
    rows = {}
    for parity in (0,1):
        others = [c for c in range(h) if c % 2 != parity]
        for u, v in combinations(others, 2):
            if (u-v) % 8: continue   # only the mod-8 survivors matter now
            d2 = ((v-u) & -(v-u)).bit_length() - 1
            mv = member_profile(h, parity, u, v)
            rows.setdefault((d2), []).append(mv)
    for d2 in sorted(rows):
        from collections import Counter
        print(f"   v2(u-v)={d2}: max_w v2(F) distribution: {dict(Counter(rows[d2]))}")
