#!/usr/bin/env python3
"""Window sum of Exc at large n, via numpy over ORDERED triples.

The window sum Sum_{p in W} Exc(p) is the only statistic that was stable at n <= 128
(0.176, 0.668, 0.659, 0.281 -- see GAP_LEDGER I4/M1).  This pushes it out an octave.
Ordered triples avoid the o(A) multiset weights entirely: R_3 = sum_z G_ord(z)^2.

Usage: python3 experiments/window_sum_numpy.py n [n ...]
"""
import sys, numpy as np

def isprime(m):
    if m < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if m % q == 0: return m == q
    d, r = m-1, 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, m)
        if x in (1, m-1): continue
        for _ in range(r-1):
            x = x*x % m
            if x == m-1: break
        else: return False
    return True

def mu(n, p):
    for a in range(2, p):
        g = pow(a, (p-1)//n, p)
        if pow(g, n//2, p) != 1 and pow(g, n, p) == 1:
            return np.array([pow(g, i, p) for i in range(n)], dtype=np.int64)

def R3(n, p, U=None, V=None):
    """sum_z G_ord(z)^2 for the map (sum U_i, sum V_i); default V = U^2."""
    if U is None: U = mu(n, p)
    if V is None: V = (U*U) % p
    s2 = (U[:, None] + U[None, :]) % p
    q2 = (V[:, None] + V[None, :]) % p
    tot = 0
    parts = []
    for i in range(n):
        k = (((s2 + U[i]) % p) * p + ((q2 + V[i]) % p)).ravel()
        parts.append(k)
    allk = np.concatenate(parts)
    allk.sort(kind='stable')
    # run lengths
    brk = np.flatnonzero(np.diff(allk))
    idx = np.concatenate(([-1], brk, [len(allk)-1]))
    cnt = np.diff(idx)
    return int((cnt.astype(np.int64)**2).sum())

if __name__ == "__main__":
    for n in [int(a) for a in sys.argv[1:]] or [256]:
        W = [q for q in range(n*n+1, 4*n*n, n) if isprime(q)]
        D3 = 6*n**3 - 9*n**2 + 4*n
        tot = 0; mx = 0; zeros = 0
        for j, p in enumerate(W):
            e = R3(n, p) - D3
            tot += e; mx = max(mx, e); zeros += (e == 0)
            if j % 10 == 0:
                print(f"  [{n}] {j+1}/{len(W)}  p={p}  Exc={e}  running Sum/n^3={tot/n**3:.4f}",
                      flush=True)
        print(f"RESULT n={n}: |W|={len(W)}  zero={zeros}({100*zeros/len(W):.0f}%)  "
              f"max/n^3={mx/n**3:.4f}  SUM/n^3={tot/n**3:.4f}", flush=True)
