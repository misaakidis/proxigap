# Final check of the parametric certificate: CERT = { r = u + 2*eps (mod g) }, g = 2^{v2(v-u)},
# eps = family parity class (0: P even / u,v odd; 1: P odd / u,v even).
# Verify: kernel identity AND rhs = 1, for EVERY mod-8 survivor at h = 16, 32, 64.
from itertools import combinations
from math import comb

def check(h, parity, u, v):
    P = [c for c in range(h) if c % 2 == parity]
    S = P + [u, v]; m = len(S)
    Kr = [0]*h; deg = [[0]*m for _ in range(h)]; Nr = [0]*h
    for T in combinations(range(m), 3):
        cs = S[T[0]] + S[T[1]] + S[T[2]]
        r = cs % h
        Nr[r] += 1; Kr[r] += (cs // h) & 1
        for i in T: deg[r][i] += 1
    g = 1 << (((v-u) & -(v-u)).bit_length() - 1)
    base = u + 2*parity
    R = [r for r in range(h) if (r - base) % g == 0]
    vec = [0]*m; b = 0
    for r in R:
        vec = [x ^ (d & 1) for x, d in zip(vec, deg[r])]
        b ^= ((Nr[r]//2) + Kr[r]) & 1
    return all(x == 0 for x in vec) and b == 1

for h in (16, 32, 64):
    n_ok = n_tot = 0
    for parity in (0,1):
        others = [c for c in range(h) if c % 2 != parity]
        for u, v in combinations(others, 2):
            if (u-v) % 8: continue
            n_tot += 1
            if check(h, parity, u, v): n_ok += 1
    print(f"h={h}: CERT certifies {n_ok}/{n_tot} mod-8 survivors")
