"""
The next check: impose the Sum a^2 constraint and re-measure the coset split.

Target E object: pairs of triples (T,T') from mu_n with q(T)=q(T') (the Sum a^2
match) AND alpha := sum T - sum T' = 0. Writing alpha = alpha_0 + zeta*alpha_1
(even/odd exponent split, 4b773f4):
    alpha = 0  <=>  (alpha_1 = 0 and alpha_0 = 0)      [char-0 / structural]
                or (alpha_1 != 0 and ratio := -alpha_0/alpha_1 = zeta)  [accident]
so R_3 = #structural + #{ratio = zeta}.  VALIDATION: that total must equal the
known R_3 (187520 at n=32/p=1153; 1536256 at n=64/p>=4289).

Then: among Q-satisfying pairs with alpha_1 != 0, how does the ratio distribute
over the cosets mu_{n/2} vs zeta*mu_{n/2} (the accident locus)?
"""
import math
from collections import defaultdict

def proot(p):
    fac={};m=p-1;d=2
    while d*d<=m:
        while m%d==0: fac[d]=1;m//=d
        d+=1
    if m>1: fac[m]=1
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g

def run(p,n):
    g=proot(p); z=pow(g,(p-1)//n,p); zinv=pow(z,p-2,p)
    G=[pow(z,k,p) for k in range(n)]
    par=[k%2 for k in range(n)]                 # exponent parity
    red=[G[k] if k%2==0 else G[k]*zinv%p for k in range(n)]  # contribution to s0 or s1
    # bucket ordered triples by q = sum a^2
    B=defaultdict(list)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                q=(G[i]*G[i]+G[j]*G[j]+G[k]*G[k])%p
                s0=s1=0
                for t in (i,j,k):
                    if par[t]: s1=(s1+red[t])%p
                    else:      s0=(s0+red[t])%p
                B[q].append((s0,s1))
    mu_h={pow(z,2*i,p) for i in range(n//2)}
    struct=0; hist=defaultdict(int)
    for q,mem in B.items():
        for (a0,a1) in mem:
            for (b0,b1) in mem:
                d0=(a0-b0)%p; d1=(a1-b1)%p
                if d1==0:
                    if d0==0: struct+=1
                else:
                    hist[(-d0)*pow(d1,p-2,p)%p]+=1
    tot=sum(hist.values()); mean=tot/p
    acc=hist.get(z,0)
    even=sum(hist.get(x,0) for x in mu_h)/(len(mu_h)*mean)
    odd =sum(hist.get(x*z%p,0) for x in mu_h)/(len(mu_h)*mean)
    R3=struct+acc
    print(f"\np={p} n={n}")
    print(f"  VALIDATION  R_3 = structural {struct} + accident {acc} = {R3}")
    print(f"  ratio-defined pairs = {tot}   annealed mean = {mean:.1f}")
    print(f"  coset mu_{{n/2}}      : {even:6.3f} x annealed")
    print(f"  coset zeta*mu_{{n/2}} : {odd:6.3f} x annealed   <- ACCIDENT LOCUS")
    print(f"  at zeta itself      : {acc/mean:6.3f} x annealed")

run(1153,32)
run(4289,64)
