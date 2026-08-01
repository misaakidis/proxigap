#!/usr/bin/env python3
"""Lattice tools on the short-vector count -- and the count IS a complete exponential sum.

The sporadic condition was reduced to short vectors in two index-p lattices,
    Lambda_1 = {c in Z^16 : sum_{r<16} c_r zeta^r = 0 mod p},  box {-1,0,1}^16
    Lambda_2 = {b in Z^8  : sum_{s<8}  b_s eta^s  = 0 mod p},  box {-2..2}^8,  eta = zeta^2
both of covolume p.  Three tools, applied.

(A) MINKOWSKI.  Minkowski's first theorem forces a nonzero point when a symmetric convex
body has volume >= 2^d det(Lambda).  For Lambda_2 the box [-2,2]^8 has volume 4^8 = 65536
against 2^8 p = 256p, so existence is FORCED only for p <= 256.  Our window is p >= 1024,
so MINKOWSKI GUARANTEES NOTHING HERE -- consistent with N_sp = 0 occurring at fifteen of
twenty-three window primes.  Same check for Lambda_1: 2^16 = 65536 vs 2^16 p, forced never.

(B) THE COUNT IS EXACTLY A COMPLETE EXPONENTIAL SUM, WITH DIRICHLET KERNELS.  By additive
orthogonality, with D_L(x) := sum_{v=-(L-1)/2}^{(L-1)/2} e_p(v x) = sin(pi L x/p)/sin(pi x/p),

        #{b in {-2..2}^8 : sum b_s eta^s = 0 mod p}  =  (1/p) sum_{t=0}^{p-1} prod_{s<8} D_5(t eta^s)

EXACTLY.  The t = 0 term is 5^8/p -- the annealed/Gaussian main term -- and everything else
is the error.  So bounding the short-vector count IS bounding a product of Dirichlet kernels
over the orbit {t eta^s} of a multiplicative subgroup.  Verified below against direct
enumeration.

(C) WHERE THE CONTRIBUTIONS COME FROM.  |D_5(x)| is 5 at x = 0 and decays like 1/|x|, so
prod_s D_5(t eta^s) is large only when MANY of the eight orbit points t*eta^s have SMALL
LEAST RESIDUE, i.e. lie in a narrow band at the two ends of {0,...,p-1}.  This measures
that directly: for every t, how many orbit points fall in the border band |rep| <= p/10,
and how that correlates with |prod|.  It is the concrete form of "conflicts gather in a band
toward the border".
"""
import itertools, sys
import numpy as np

def pf(x):
    f, d = [], 2
    while d*d <= x:
        while x % d == 0: f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p**0.5)+1))
def window(n): return [p for p in range(n*n, 4*n*n+1) if p % n == 1 and isprime(p)]
def zeta_of(n, p):
    for c in range(2, p):
        if all(pow(c, (p-1)//q, p) != 1 for q in set(pf(p-1))):
            z = pow(c, (p-1)//n, p)
            if len({pow(z, j, p) for j in range(n)}) == n: return z
    raise RuntimeError

n = 32
def rep(x, p):  # least residue in (-p/2, p/2]
    x %= p
    return x - p if x > p//2 else x

print("(A) MINKOWSKI: is a nonzero short vector FORCED?")
for p in (257, 1153, 4001):
    print(f"   p={p:>5}: Lambda_2 box vol 4^8 = 65536 vs 2^8 p = {256*p:>8}"
          f"  -> forced: {65536 >= 256*p}")
print("   => not forced anywhere in the window; existence is a genuine question. Good.\n")

print("(B) EXACT COUNTS vs THE GAUSSIAN MAIN TERM, and the exponential-sum identity")
print(f"   {'p':>6} {'K2 exact':>9} {'5^8/p':>9} {'ratio':>7} {'K1 exact':>10} {'3^16/p':>10}"
      f" {'ratio':>7} {'expsum err':>11}")
for p in window(n):
    z = zeta_of(n, p); eta = z*z % p
    ETA = [pow(eta, s, p) for s in range(8)]
    ZET = [pow(z, r, p) for r in range(16)]
    # K2 by direct enumeration over 5^8 = 390625
    V = np.array(list(itertools.product(range(-2, 3), repeat=8)), dtype=np.int64)
    K2 = int(((V @ np.array(ETA, dtype=np.int64)) % p == 0).sum())
    # K1 by meet in the middle over 3^16
    H = np.array(list(itertools.product((-1, 0, 1), repeat=8)), dtype=np.int64)
    lo = (H @ np.array(ZET[:8], dtype=np.int64)) % p
    hi = (H @ np.array(ZET[8:], dtype=np.int64)) % p
    cnt = np.bincount(lo, minlength=p)
    K1 = int(cnt[(-hi) % p].sum())
    # the exponential-sum identity for K2
    t = np.arange(p)
    prod = np.ones(p)
    for s in range(8):
        x = (t*ETA[s]) % p
        num = np.sin(np.pi*5*x/p); den = np.sin(np.pi*x/p)
        D = np.where(x == 0, 5.0, num/np.where(den == 0, 1, den))
        prod = prod*D
    K2e = prod.sum()/p
    print(f"   {p:>6} {K2:>9} {5**8/p:>9.1f} {K2/(5**8/p):>7.3f} {K1:>10} {3**16/p:>10.1f}"
          f" {K1/(3**16/p):>7.3f} {abs(K2e-K2):>11.2e}")
    sys.stdout.flush()

print("\n(C) WHERE THE CONTRIBUTIONS COME FROM: the border band")
for p in (1153, 4001):
    z = zeta_of(n, p); eta = z*z % p
    ETA = [pow(eta, s, p) for s in range(8)]
    t = np.arange(1, p)
    R = np.array([[abs(rep(int(tt)*e, p)) for e in ETA] for tt in t])
    prod = np.ones(len(t))
    for s in range(8):
        x = (t*ETA[s]) % p
        num = np.sin(np.pi*5*x/p); den = np.sin(np.pi*x/p)
        prod = prod*np.where(x == 0, 5.0, num/np.where(den == 0, 1, den))
    band = (R <= p//10).sum(axis=1)          # orbit points in the border band
    print(f"\n   p = {p}: band = #{{s : |rep(t*eta^s)| <= p/10}} (expected 8/10 = 0.8 at random)")
    print(f"   {'band':>5} {'#t':>7} {'mean |prod|':>13} {'max |prod|':>12} {'share of sum|prod|':>19}")
    tot = np.abs(prod).sum()
    for k in range(0, 9):
        sel = band == k
        if not sel.any(): continue
        print(f"   {k:>5} {int(sel.sum()):>7} {np.abs(prod[sel]).mean():>13.3f}"
              f" {np.abs(prod[sel]).max():>12.1f} {np.abs(prod[sel]).sum()/tot:>18.4f}")
    print(f"   mean band over all t = {band.mean():.3f};  correlation(band, log|prod|) ="
          f" {np.corrcoef(band, np.log(np.abs(prod)+1e-12))[0,1]:.4f}")
