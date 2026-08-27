# For each mod-8-surviving family member: is R590's [LIN] (first sign layer) solvable?
# [LIN]: for every r: N_r^-(w) = N_r/2 (mod 2), with N_r^-(w) mod 2 affine-linear in w.
# N_r^-(w) = #{T in fiber r : kappa_T + <w,1_T> odd};  mod 2 = sum_T (kappa_T + <w,1_T>)
#          = K_r + <w, deg_r> (mod 2),  K_r = sum_T kappa_T,  deg_r(a) = #{T in fiber r containing a}.
from itertools import combinations
from math import comb

def lin_solvable(h, parity, u, v):
    P = [c for c in range(h) if c % 2 == parity]
    S = P + [u, v]; m = len(S)
    # fibers by cellsum mod h; parity data
    Kr = [0]*h; deg = [[0]*m for _ in range(h)]; Nr = [0]*h
    for T in combinations(range(m), 3):
        cs = S[T[0]] + S[T[1]] + S[T[2]]
        r = cs % h
        Nr[r] += 1
        Kr[r] += (cs // h) & 1
        for i in T: deg[r][i] += 1
    # death needs N_r even (Boolean, holds) and layer-1: <w, deg_r> = N_r/2 + K_r (mod 2) for all r
    rows = []; rhs = []
    for r in range(h):
        if Nr[r] == 0: 
            if (0 != 0): pass
            continue
        rows.append([d & 1 for d in deg[r]]); rhs.append(((Nr[r]//2) + Kr[r]) & 1)
    # solve over GF(2)
    A = [row[:] + [b] for row, b in zip(rows, rhs)]
    n = len(A); cols = m
    piv = 0
    for c in range(cols):
        p = next((i for i in range(piv, n) if A[i][c]), None)
        if p is None: continue
        A[piv], A[p] = A[p], A[piv]
        for i in range(n):
            if i != piv and A[i][c]:
                A[i] = [x ^ y for x, y in zip(A[i], A[piv])]
        piv += 1
    for i in range(piv, n):
        if A[i][cols]: return False   # 0 = 1: insoluble
    return True

for h in (16, 32):
    res = {}
    for parity in (0,1):
        others = [c for c in range(h) if c % 2 != parity]
        for u, v in combinations(others, 2):
            if (u-v) % 8: continue
            d2 = ((v-u) & -(v-u)).bit_length() - 1
            ok = lin_solvable(h, parity, u, v)
            res.setdefault((d2, ok), 0)
            res[(d2, ok)] += 1
    print(f"h={h}: (v2(u-v), [LIN] solvable) -> count: {dict(sorted(res.items()))}")
