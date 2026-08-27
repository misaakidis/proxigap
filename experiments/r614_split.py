# Which members does R* certify (rhs=1) vs not? Find the separating invariant, and the
# alternate certificate for the rhs=0 half.  Candidates for alternates: shifted classes
# R_c = { r : r = u + c (mod 2^{v2(v-u)}) } for each shift c.
from itertools import combinations
from math import comb

def build(h, parity, u, v):
    P = [c for c in range(h) if c % 2 == parity]
    S = P + [u, v]; m = len(S)
    Kr = [0]*h; deg = [[0]*m for _ in range(h)]; Nr = [0]*h
    for T in combinations(range(m), 3):
        cs = S[T[0]] + S[T[1]] + S[T[2]]
        r = cs % h
        Nr[r] += 1; Kr[r] += (cs // h) & 1
        for i in T: deg[r][i] += 1
    return deg, Nr, Kr, m

def class_test(deg, Nr, Kr, m, h, base, g):
    R = [r for r in range(h) if (r - base) % g == 0]
    vec = [0]*m; b = 0
    for r in R:
        vec = [x ^ (d & 1) for x, d in zip(vec, deg[r])]
        b ^= ((Nr[r]//2) + Kr[r]) & 1
    return all(x == 0 for x in vec), b

for h in (16, 32):
    print(f"== h={h} ==")
    for parity in (0,1):
        others = [c for c in range(h) if c % 2 != parity]
        for u, v in combinations(others, 2):
            if (u-v) % 8: continue
            deg, Nr, Kr, m = build(h, parity, u, v)
            g = 1 << (((v-u) & -(v-u)).bit_length() - 1)
            # scan all shifted g-classes: which have (kernel_ok, rhs=1)?
            good = []
            for c in range(g):
                k, b = class_test(deg, Nr, Kr, m, h, u + c, g)
                if k and b == 1: good.append(c)
            k0, b0 = class_test(deg, Nr, Kr, m, h, u, g)
            print(f"  p={parity} u={u:3d} v={v:3d} g={g:2d}: R* rhs={b0}; shifts c with certifying class: {good}")
    if h == 32: break
