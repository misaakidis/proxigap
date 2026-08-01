#!/usr/bin/env python3
"""C1's ACTUAL inequality, measured -- plus the nucleation prediction that a deeper gouge fits better.

C1 (STATUS_convolution_residual_inequality.md s3) asks, for every z != 0:
        W(z) := Sum_{j=1}^{K} N_{4j}(z) * C(N-j-1, K-j)  <=  C(N,K) = Lambda_0,
with N = n/4, K = m/4, and N_{4j} counted on BLOCK-FREE sets.  This has apparently never
been measured.  It is a nucleation-barrier inequality: N_{4j}(z) are nuclei of seed size
4j at supersaturation z, C(N-j-1,K-j) is the bulk completion count, Lambda_0 the
un-nucleated population, and dividing through gives Sum_j N_{4j}(z) f_j <= 1 with

        f_j = C(N-j-1,K-j)/C(N,K) = (N-K) (K)_j / (N)_{j+1}       (falling factorials)

THE SHAPE FACTOR IS A CONE MEASURE.  For large N at fixed fill fraction x = m/n,
f_j ~ (1-x) x^j -- geometric in the seed size -- and EXACTLY Sum_{j=1}^{K} f_j = x = m/n.
So f_j/x is a probability measure pi on shells and C1 reads E_pi[N_{4j}(z)] <= n/m, which
is where the corpus's (n/4-m/4+1)/(m/4) bound comes from.  Checked below.

THE NUCLEATION PREDICTIONS BEING TESTED.  Potency is lattice registry: a seed nucleates on
the mu_4-block lattice to the extent it FILLS cosets.  Block-free (at most 3 of 4 per
coset) is high mismatch; truncating deeper is higher mismatch still.  The generating
function stratifies by exactly this, since prod_blocks (1 + e_1 T + ... + e_d T^d) with
truncation degree d means "at most d elements from each coset".  So:
  P1  DEEPER GOUGE FITS BETTER: the annealed ratio should improve monotonically as
      d goes 4 (all subsets) -> 3 (block-free) -> 2 -> 1 (at most one per coset).
  P2  If it does, the residual excess is carried by the HIGH-OCCUPANCY strata and is
      localised rather than diffuse.
"""
import sys
import numpy as np
from math import comb

def pf(x):
    f, d = [], 2
    while d*d <= x:
        while x % d == 0: f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p**0.5)+1))
def window(n): return [p for p in range(n*n, 4*n*n+1) if p % n == 1 and isprime(p)]
def mun(n, p):
    for c in range(2, p):
        if all(pow(c, (p-1)//q, p) != 1 for q in set(pf(p-1))):
            z = pow(c, (p-1)//n, p)
            xs = [pow(z, j, p) for j in range(n)]
            if len(set(xs)) == n: return np.array(xs, dtype=np.int64)
    raise RuntimeError

def grids(n, p, m, d, xs, x2, E, u, want):
    """Coefficient grids e_k(u,v) for k in `want`, truncating each block at degree d."""
    step = n//4
    B = [[a + t*step for t in range(4)] for a in range(step)]
    G = {k: np.empty((p, p), dtype=np.complex128) for k in want}
    for v in range(p):
        acc = [np.zeros(p, dtype=np.complex128) for _ in range(m+1)]
        acc[0][:] = 1.0
        for blk in B:
            s = [np.zeros(p, dtype=np.complex128) for _ in range(d+1)]
            s[0][:] = 1.0
            for idx in blk:
                ph = E[(u*int(xs[idx]) + v*int(x2[idx])) % p]
                for k in range(min(d, 4), 0, -1):
                    s[k] += s[k-1]*ph
            new = [np.zeros(p, dtype=np.complex128) for _ in range(m+1)]
            for a in range(m+1):
                if not acc[a].any(): continue
                for b in range(d+1):
                    if a+b <= m: new[a+b] += acc[a]*s[b]
            acc = new
        for k in want: G[k][:, v] = acc[k]
    return G

def C_trunc(n, m, d):
    """Number of m-subsets with at most d per mu_4-coset, by the same product, at u=v=0."""
    step = n//4
    poly = np.zeros(m+1, dtype=object); poly[0] = 1
    blk = [comb(4, k) for k in range(min(d, 4)+1)]
    for _ in range(step):
        new = np.zeros(m+1, dtype=object)
        for a in range(m+1):
            if poly[a] == 0: continue
            for b in range(len(blk)):
                if a+b <= m: new[a+b] += poly[a]*blk[b]
        poly = new
    return int(poly[m])

if __name__ == "__main__":
    print("(C) SHAPE-FACTOR IDENTITY:  sum_{j=1}^{K} f_j  =  m/n  ?")
    for n, m in ((32, 8), (32, 16), (64, 8), (64, 32), (256, 64)):
        N, K = n//4, m//4
        fs = [comb(N-j-1, K-j)/comb(N, K) for j in range(1, K+1)]
        print(f"   n={n:>4} m={m:>3}: sum f_j = {sum(fs):.10f}   m/n = {m/n:.10f}"
              f"   f_1..f_min(4) = {[round(t,5) for t in fs[:4]]}")

    print("\n(A) C1's INEQUALITY, BLOCK-FREE (d=3):  max_{z != 0} W(z)  vs  Lambda_0 = C(N,K)")
    print(f"   {'n':>4} {'m':>3} {'p':>7} {'Lambda_0':>9} {'max_{z!=0} W':>13} {'W/Lambda_0':>11}"
          f" {'W(0)':>12} {'holds?':>7}")
    for n, ms in ((16, [8]), (32, [8, 12, 16])):
        for m in ms:
            N, K = n//4, m//4
            L0 = comb(N, K)
            wts = {4*j: comb(N-j-1, K-j) for j in range(1, K+1)}
            for p in window(n)[:6 if n == 16 else 3]:
                xs = mun(n, p); x2 = (xs*xs) % p
                E = np.exp(2j*np.pi*np.arange(p)/p); u = np.arange(p, dtype=np.int64)
                G = grids(n, p, m, 3, xs, x2, E, u, list(wts))
                W = np.zeros((p, p))
                for k, w in wts.items():
                    W += w*np.fft.ifft2(G[k]).real
                w0 = W[0, 0]; W[0, 0] = -np.inf
                mx = W.max()
                print(f"   {n:>4} {m:>3} {p:>7} {L0:>9} {mx:>13.2f} {mx/L0:>11.4f}"
                      f" {w0:>12.1f} {str(mx <= L0):>7}")
                sys.stdout.flush()

    print("\n(B) GOUGE DEPTH: annealed ratio vs truncation degree d (d=4 all, 3 block-free, 2, 1)")
    print(f"   {'n':>4} {'p':>7} {'d':>2} {'count':>12} {'frac':>7} {'sumN2/ann':>10}")
    for n in (16, 32):
        for p in window(n)[:5 if n == 16 else 3]:
            xs = mun(n, p); x2 = (xs*xs) % p
            E = np.exp(2j*np.pi*np.arange(p)/p); u = np.arange(p, dtype=np.int64)
            base = comb(n, 8)
            for d in (4, 3, 2, 1):
                G = grids(n, p, 8, d, xs, x2, E, u, [8])[8]
                s2 = (np.abs(G)**2).sum()/p**2
                c = C_trunc(n, 8, d)
                assert abs(G[0, 0].real - c) < 1e-3*max(c, 1), f"{G[0,0].real} != {c}"
                ann = c + c*c/p**2
                print(f"   {n:>4} {p:>7} {d:>2} {c:>12} {c/base:>7.4f} {s2/ann:>10.4f}")
                sys.stdout.flush()
            print()
