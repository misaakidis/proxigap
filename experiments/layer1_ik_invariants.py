"""Rank of F^{(i,k)}_j via MOMENTS (max|T| converges to rank far too slowly).

For G_geom = SU(r)/SL_r equidistributed, the normalised trace K = T/sqrt(p) has
    E|K|^2 = 1  (any r, irreducible)
    E|K|^4 = 2  (any r >= 2)
    E|K|^6 = 5  if r = 2,   6  if r >= 3      <-- SEPARATES rank 2 from rank >= 3
    E|K|^8 = 14 if r = 2,  23  if r = 3,  24 if r >= 4
(moments of |tr| on SU(r); for r >= m, E|tr|^{2m} = m!.)

PRE-REGISTERED: if rank(F^{(i,k)}) = k for i < k, then
    (1,2) -> m6 ~ 5,  m8 ~ 14        [CALIBRATION -- known rank 2]
    (i,k) with k >= 3 -> m6 ~ 6, m8 ~ 23-24
FALSIFIER: m6 ~ 5 for k >= 3 would mean rank 2 regardless of k.

BUGFIX vs previous run: the guard was `p % i == 0`, which is TRUE for i = 1 and
silently dropped every i=1 case -- including the calibration row.  Correct guard
is `i % p == 0`.
"""
import numpy as np
def proot(p):
    def pf(n):
        f=set(); d=2
        while d*d<=n:
            while n%d==0: f.add(d); n//=d
            d+=1
        if n>1: f.add(n)
        return f
    return next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in pf(p-1)))

def moments(p,d,j,i,k):
    g=proot(p); log=np.zeros(p,dtype=np.int64); x=1
    for e in range(p-1): log[x]=e; x=x*g%p
    a=np.arange(1,p)
    rho=np.exp(2j*np.pi*((j*log[a])%d)/d)
    ai=np.array([pow(int(v),i,p) for v in a]); ak=np.array([pow(int(v),k,p) for v in a])
    E=np.exp(2j*np.pi*np.outer(ak,np.arange(p))/p)
    K=np.abs(((rho*np.exp(2j*np.pi*ai/p))@E))/np.sqrt(p)
    return [np.mean(K**(2*m)) for m in (1,2,3,4)], np.max(K)

print(f"{'p':>5}{'d':>3}{'j':>3}{'i':>3}{'k':>3}{'m2':>7}{'m4':>7}{'m6':>7}{'m8':>8}"
      f"{'max':>7}   rank read-off")
for (p,d,j,i,k) in [(1009,4,1,1,2),(2017,4,1,1,2),(4093,4,1,1,2),
                    (1009,4,1,1,3),(2017,4,1,1,3),(4093,4,1,1,3),
                    (1009,4,1,2,3),(2017,4,1,2,3),
                    (1009,4,1,1,4),(2017,4,1,1,4),(1009,4,1,3,4),
                    (1009,8,3,1,5),(1009,8,3,2,5),(2017,8,3,1,4)]:
    if (p-1)%d or i%p==0 or k%p==0: continue
    (m2,m4,m6,m8),mx=moments(p,d,j,i,k)
    if m6<5.5: rk="rank 2"
    elif m8<23.5: rk="rank 3"
    else: rk="rank >= 4"
    note=" (CALIBRATION: known rank 2)" if (i,k)==(1,2) else ""
    print(f"{p:>5}{d:>3}{j:>3}{i:>3}{k:>3}{m2:>7.3f}{m4:>7.3f}{m6:>7.3f}{m8:>8.3f}"
          f"{mx:>7.3f}   {rk}{note}")
