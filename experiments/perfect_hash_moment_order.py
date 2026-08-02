#!/usr/bin/env python3
"""Is the syndrome map a PERFECT HASH -- and what moment order proves it?

THE REFRAMING.  The syndrome map sends C(n,m) keys into p^2 buckets.  "Perfect hash" in the
balanced-load sense means every fibre has ceil or floor of C(n,m)/p^2, i.e.
        max_z N_m(z) = ceil( C(n,m)/p^2 )   -- perfect balance
and (R) is exactly that up to poly(n).  So the target IS an equidistribution statement, and
rho := max_z N_m(z) / (C(n,m)/p^2) is the load factor.

WHAT IS UNCONDITIONALLY TRUE, AND KILLS PERFECT BALANCE AT SMALL m.  Block-unions always have
syndrome 0, so max_z N_m >= Lambda_0 = C(n/4, m/4) WITH NO HYPOTHESIS.  Perfect balance
therefore requires Lambda_0 <= ceil(C(n,m)/p^2).  At n = 32, m = 8, p = 1153 that reads
28 <= 8: FALSE by 3.5x.  At the prize with m = 8 it reads 2^35 <= 2^64.7: TRUE, so the block
sector does NOT obstruct balance there.

THE TOOL IS THE MOMENT METHOD, AND IT IS THE ONE THE CORPUS ALREADY NAMES.  For every k,
        max_z N_m(z)  <=  T_k^{1/k},     T_k := sum_z N_m(z)^k
and T_k is the k-wise collision count.  Writing lambda = C(n,m)/p^2 and rho = max/lambda, the
bulk contributes about p^2 lambda^k and the peak about (rho lambda)^k, so the bound becomes
tight once (rho)^k > p^2, i.e. once
        k  >  2 log p / log rho .
THAT IS "a minimum moment order that grows" -- FRI_TRANSFER.md:85's own proof-technique message
-- and with rho bounded it is k ~ log p, exactly the one factor log n that exponent_race calls
the entire residual.

MEASURED BELOW: the exact fibre histogram at n = 32, the moments T_k, the bound T_k^{1/k}, the
k at which it becomes tight, and rho as m runs to n/2 where the map should be nearly perfect.
"""
import sys
import numpy as np
from math import comb, log, ceil

def pf(x):
    f,d=[],2
    while d*d<=x:
        while x%d==0: f.append(d); x//=d
        d+=1
    if x>1: f.append(x)
    return f
def isprime(p): return p>1 and all(p%d for d in range(2,int(p**0.5)+1))
def mun(n,p):
    for c in range(2,p):
        if all(pow(c,(p-1)//q,p)!=1 for q in set(pf(p-1))):
            z=pow(c,(p-1)//n,p)
            xs=np.array([pow(z,j,p) for j in range(n)],dtype=np.int64)
            if len(set(xs.tolist()))==n: return xs

def hist(n,p,m):
    xs=mun(n,p); x2=(xs*xs)%p
    dp=np.zeros((m+1,p,p),dtype=np.int64); dp[0,0,0]=1
    for x,y in zip(xs.tolist(),x2.tolist()):
        for k in range(min(m,n),0,-1):
            dp[k]+=np.roll(np.roll(dp[k-1],x,axis=0),y,axis=1)
    return dp[m]

n,p=32,1153
print(f"n={n}, p={p}.  Lambda_0 = C(n/4,m/4);  lambda = C(n,m)/p^2;  rho = max/lambda")
print(f"{'m':>4} {'C(n,m)':>12} {'lambda':>10} {'Lambda_0':>9} {'max_z':>7} {'rho':>8}"
      f" {'perfect?':>9} {'blocks obstruct?':>17}")
for m in (4,6,8,10,12,16):
    H=hist(n,p,m); cn=comb(n,m); lam=cn/p**2; mx=int(H.max()); L0=comb(n//4,m//4) if m%4==0 else 0
    print(f"{m:>4} {cn:>12} {lam:>10.4f} {L0:>9} {mx:>7} {mx/lam:>8.3f} {str(mx==ceil(lam)):>9}"
          f" {str(L0>ceil(lam)):>17}")
    sys.stdout.flush()
    if m==8: H8=H
    if m==16: H16=H

print(f"\nMOMENT METHOD at m=8: max_z N <= T_k^(1/k),  T_k = sum_z N(z)^k")
cn=comb(n,8); lam=cn/p**2; mx=int(H8.max())
print(f"  true max_z = {mx},  lambda = {lam:.3f},  rho = {mx/lam:.3f}")
print(f"  predicted tight order k > 2 log p / log rho = {2*log(p)/log(mx/lam):.2f}")
print(f"  {'k':>3} {'T_k':>22} {'T_k^(1/k)':>12} {'/ true max':>11}")
F=H8.astype(np.float64).ravel(); F=F[F>0]
for k in range(1,13):
    Tk=float((F**k).sum())
    print(f"  {k:>3} {Tk:>22.4e} {Tk**(1.0/k):>12.2f} {Tk**(1.0/k)/mx:>11.3f}")

print(f"\nAND AT m = n/2 = 16, where occupancy is high:")
cn=comb(n,16); lam=cn/p**2; mx=int(H16.max())
print(f"  C(n,m) = {cn}, lambda = {lam:.2f}, max_z = {mx}, rho = {mx/lam:.4f},"
      f" perfect would be {ceil(lam)}")
print(f"  predicted tight order k > 2 log p / log rho = {2*log(p)/log(mx/lam):.1f}")
print("\n=> the map is NOT a perfect hash at small m (blocks pile at z=0) and becomes NEARLY")
print("   one as occupancy grows; and the moment order needed is 2 log p / log rho.")
