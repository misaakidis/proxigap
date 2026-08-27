# Test the candidate certificate R* = { r : r = u (mod 2^{v2(v-u)}) } on all mod-8 survivors.
from itertools import combinations
from math import comb

def test_member(h, parity, u, v):
    P = [c for c in range(h) if c % 2 == parity]
    S = P + [u, v]; m = len(S)
    Kr = [0]*h; deg = [[0]*m for _ in range(h)]; Nr = [0]*h
    for T in combinations(range(m), 3):
        cs = S[T[0]] + S[T[1]] + S[T[2]]
        r = cs % h
        Nr[r] += 1; Kr[r] += (cs // h) & 1
        for i in T: deg[r][i] += 1
    g = 1 << (((v-u) & -(v-u)).bit_length() - 1)   # 2^{v2(v-u)}
    R = [r for r in range(h) if (r - u) % g == 0]
    vec = [0]*m; b = 0
    for r in R:
        vec = [x ^ (d & 1) for x, d in zip(vec, deg[r])]
        b ^= ((Nr[r]//2) + Kr[r]) & 1
    kernel_ok = all(x == 0 for x in vec)
    return kernel_ok, b

for h in (16, 32, 64):
    stats = {}
    for parity in (0,1):
        others = [c for c in range(h) if c % 2 != parity]
        for u, v in combinations(others, 2):
            if (u-v) % 8: continue
            k_ok, b = test_member(h, parity, u, v)
            d2 = ((v-u) & -(v-u)).bit_length() - 1
            stats.setdefault((d2, k_ok, b), 0); stats[(d2, k_ok, b)] += 1
    print(f"h={h}: (v2(v-u), kernel_ok, rhs) -> count:", dict(sorted(stats.items())),
          "  [certificate works iff kernel_ok=True and rhs=1]")
