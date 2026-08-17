#!/usr/bin/env python3
"""R261b: tangency scaling of the partial-sum family w0 = (1-z^a)/(1-z) at levels 16/32/64.
Also rank accounting: #vectors <= 3^(t - unitrank)-grade; accumulation threshold at 256."""
import time

def make_level(n):
    N = n//2   # degree of Q(zeta_n) over Q = phi(n) = n/2
    def mulmat(a):
        M = [[0]*N for _ in range(N)]
        for j in range(N):
            for i, c in enumerate(a):
                if not c: continue
                k = i+j; s = 1
                while k >= N: k -= N; s = -s
                M[k][j] += s*c
        return M
    def det_int(Mm):
        A = [row[:] for row in Mm]; m = len(A); sign = 1; prev = 1
        for k in range(m-1):
            if A[k][k] == 0:
                for i in range(k+1, m):
                    if A[i][k]: A[k], A[i] = A[i], A[k]; sign = -sign; break
                else: return 0
            for i in range(k+1, m):
                for j in range(k+1, m):
                    A[i][j] = (A[i][j]*A[k][k] - A[i][k]*A[k][j])//prev
                A[i][k] = 0
            prev = A[k][k]
        return sign*A[m-1][m-1]
    def tv(j):
        j %= n; a = [0]*N
        if j < N: a[j] = 1
        else: a[j-N] = -1
        return a
    def norm(a): return det_int(mulmat(a))
    return N, tv, norm

def is2p(v):
    v = abs(v); return v != 0 and (v & (v-1)) == 0

def tangency(n, w0, tv, norm):
    t = 0; hits = []
    for j in range(n):
        d = [x-y for x,y in zip(w0, tv(j))]
        if all(x == 0 for x in d): return -1, []   # torsion
        if is2p(norm(d)): t += 1; hits.append(j)
    return t, hits

for n in (16, 32, 64):
    N, tv, norm = make_level(n)
    t0 = time.time()
    best = 0; best_a = None
    # partial-sum family: w0 = 1 + z + ... + z^(a-1) = (1-z^a)/(1-z), a = 2..n-1, + torsion translates z^b * w0 (tangency invariant under rotation? w0*z^b - z^j = z^b(w0 - z^(j-b)): SAME tangency: skip translates)
    results = {}
    for a in range(2, n):
        w0 = [0]*N
        for i in range(a):
            j = i % n
            if j < N: w0[j] += 1
            else: w0[j-N] -= 1
        t, hits = tangency(n, w0, tv, norm)
        results[a] = t
        if t > best: best, best_a = t, a
    unitrank = N//2 - 1   # unit rank of Q(zeta_n): r2 - 1 = N/2 - 1
    s2rank = unitrank + 1
    print(f"n={n:3d} (deg {N}): partial-sum family tangencies: max = {best} at a={best_a}; "
          f"all: {sorted(set(results.values()), reverse=True)[:6]}...")
    print(f"        S2-unit-group rank = {s2rank}; kernel rank at max tangency ~ {max(0, best - s2rank)}; "
          f"h - 2 = {n//2 - 2}; 3h/4 = {3*n//8}  [{time.time()-t0:.0f}s]")
