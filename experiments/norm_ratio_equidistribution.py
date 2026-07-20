"""
Test the distributional core of the norm framing (4b773f4).

4b773f4: a signed sum alpha = sum +-zeta^{k_i} splits alpha = alpha_0 + zeta*alpha_1
(even/odd exponent parts, alpha_i in the level-(s/2) span), and the beyond-antipodal
mod-p vanishing is EXACTLY  zeta = -alpha_0/alpha_1.

So the accident count is  #{configs : ratio(C) = zeta},  ratio(C) := -alpha_0/alpha_1.
Annealed expectation = #configs / p.  Questions:
  Q1  is the ratio equidistributed over F_p, or does it concentrate?
  Q2  does it over-weight the multiplicative subgroup mu_s (the accident locus)?
  Q3  is the count GALOIS-UNIFORM across the s/2 primitive s-th roots, or is the
      specific zeta anomalous?   <- decides whether bounding the (Galois-stable)
      TOTAL over primitive roots suffices to bound the individual count.
"""
import math
from collections import Counter

def proot(p):
    fac={};n=p-1;d=2
    while d*d<=n:
        while n%d==0: fac[d]=1;n//=d
        d+=1
    if n>1: fac[n]=1
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g

def signed_sum_hist(p, S, k):
    """histogram over F_p of  sum_{i<k} eps_i * s_i,  s_i in S, eps_i in {+-1}."""
    H = Counter({0:1})
    for _ in range(k):
        H2 = Counter()
        for v,c in H.items():
            for x in S:
                H2[(v+x)%p]+=c; H2[(v-x)%p]+=c
        H = H2
    return H

def run(p, s, k0=3, k1=3):
    g = proot(p); zeta = pow(g,(p-1)//s,p)           # primitive s-th root
    mu_s  = {pow(zeta,i,p) for i in range(s)}
    mu_h  = [pow(zeta,2*i,p) for i in range(s//2)]   # level s/2
    prim  = [pow(zeta,i,p) for i in range(s) if math.gcd(i,s)==1]  # primitive s-th roots
    A = signed_sum_hist(p, mu_h, k0)
    B = signed_sum_hist(p, mu_h, k1)
    Av = [0]*p
    for v,c in A.items(): Av[v]=c
    # R[r] = #{configs : alpha_0 = -r*alpha_1}  (alpha_1 != 0)
    R = [0]*p
    for y,cy in B.items():
        if y==0: continue
        ny = (-y) % p
        for r in range(p):
            R[r] += cy*Av[(r*ny)%p]
    tot = sum(R); mean = tot/p
    onmu = sum(R[x] for x in mu_s)/ (len(mu_s)*mean)
    pv = [R[x]/mean for x in prim]
    print(f"\np={p} s={s}  (k0={k0},k1={k1})  #configs={tot}  annealed mean={mean:.1f}")
    print(f"  Q1 ratio spread : max/mean={max(R)/mean:6.2f}   min/mean={min(R)/mean:5.2f}")
    print(f"  Q2 on mu_s      : avg/mean={onmu:6.3f}   (1.0 = no preference for the subgroup)")
    print(f"  Q3 primitive rts: R(zeta)/mean={R[zeta]/mean:6.3f}  "
          f"spread over {len(prim)} prim roots: min={min(pv):.3f} max={max(pv):.3f} "
          f"stdev/mean={ (sum((x-sum(pv)/len(pv))**2 for x in pv)/len(pv))**0.5:.3f}")

for p,s in [(1153,32),(4289,64)]:
    run(p,s)
