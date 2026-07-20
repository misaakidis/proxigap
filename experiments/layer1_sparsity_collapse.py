"""Is the w=2 'quasi-homogeneous collapse' really about w, or about SPARSITY?

T_j(xi) = sum_{a in F_p^*} rho^j(a) psi(sum_k xi_k a^k).   Substituting a -> a/c,
   T_j(xi_1,...,xi_w) = rho^{-j}(c) * T_j(xi_1/c, xi_2/c^2, ..., xi_w/c^w).
So on a stratum with support S, |S| = r, normalising one coordinate leaves r-1
free parameters -- INDEPENDENT of w.

  r = 1 -> 0 params (explicit, closed form)
  r = 2 -> 1 param  (a t-LINE: FKM Prop 1.1 applies, same as w=2)
  r >= 3 -> >= 2 params (genuinely higher-dimensional)

CHECK: on a support-{i,k} stratum, |T_j(xi)| must depend only on the invariant
xi_k^i / xi_i^k.  Counted here by collapsing the value multiset.
"""
import numpy as np, itertools
from math import gcd

def primitive_root(p):
    def pf(n):
        f=set(); d=2
        while d*d<=n:
            while n%d==0: f.add(d); n//=d
            d+=1
        if n>1: f.add(n)
        return f
    return next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in pf(p-1)))

def check(p,d,i,k,j):
    g=primitive_root(p); log={}; x=1
    for e in range(p-1): log[x]=e; x=x*g%p
    a=np.arange(1,p)
    rho=np.exp(2j*np.pi*((j*np.array([log[v] for v in a]))%d)/d)
    ai=np.array([pow(int(v),i,p) for v in a]); ak=np.array([pow(int(v),k,p) for v in a])
    buckets={}
    for xi_i in range(1,p):
        for xi_k in range(1,p):
            ph=(xi_i*ai+xi_k*ak)%p
            T=np.sum(rho*np.exp(2j*np.pi*ph/p))
            inv=(pow(xi_k,i,p)*pow(pow(xi_i,k,p),p-2,p))%p     # xi_k^i / xi_i^k
            buckets.setdefault(inv,[]).append(abs(T))
    spreads=[max(v)-min(v) for v in buckets.values()]
    minsize=min(len(v) for v in buckets.values())
    return len(buckets), max(spreads), minsize

import sys; sys.path.insert(0, "experiments")
from vacuity import Harness

# A class with ONE member has spread 0 trivially: "collapses" would be vacuous.
H = Harness("r=2 sparsity collapse",
            informative="every invariant class has >= 2 members (spread is a real test)")
H.expect("p=41,i=1,k=2")          # the known w=2 support

print("support {i,k}: does |T_j| depend ONLY on the invariant xi_k^i/xi_i^k ?")
print(f"{'p':>5}{'d':>4}{'i':>3}{'k':>3}{'j':>3}{'#classes':>10}{'min|class|':>11}{'max spread':>12}  verdict")
for (p,d,i,k,j) in [(41,4,1,2,1),(41,4,1,3,1),(41,4,2,3,1),(41,8,1,4,3),
                    (73,8,1,2,1),(73,8,1,3,2),(73,8,2,5,3),(73,8,3,4,1)]:
    if (p-1)%d: continue
    nc,sp,ms=check(p,d,i,k,j)
    ok = sp < 1e-9
    H.row(f"p={p},i={i},k={k}", informative=(ms >= 2), ok=ok,
          data={"classes": nc, "min|class|": ms, "spread": f"{sp:.1e}"})
    print(f"{p:>5}{d:>4}{i:>3}{k:>3}{j:>3}{nc:>10}{ms:>11}{sp:>12.2e}  "
          f"{'COLLAPSES (1 param)' if ok else '*** does not collapse ***'}"
          + ("" if ms >= 2 else "   <-- VACUOUS: singleton classes"))
raise SystemExit(H.report(verbose=False))
