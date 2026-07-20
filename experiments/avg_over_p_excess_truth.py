# Ground-truth excess(p,n) mod p, and the union-bound lossiness.
import numpy as np, math
def isp(m):
    d=2
    while d*d<=m:
        if m%d==0:return False
        d+=1
    return m>=2
def sub(n,p):
    for g in range(2,p):
        z=pow(g,(p-1)//n,p); S=[pow(z,i,p) for i in range(n)]
        if len(set(S))==n: return S
    raise RuntimeError
def excess(p,n):
    mu=sub(n,p)
    import itertools
    from collections import Counter
    C=Counter()
    for a in itertools.product(mu,repeat=3):
        C[(sum(a)%p, sum(x*x for x in a)%p)]+=1
    R=sum(c*c for c in C.values())        # #{(a,b)in mu^6: sum a=sum b, sum a^2=sum b^2}
    # diagonal = char-0 paired solutions = #{b is a permutation of a as multiset}
    # count multiset-equal pairs: sum over a of (#perm of a)
    D=0
    for a in itertools.product(mu,repeat=3):
        cc=Counter(a); m=1
        from math import factorial
        perms=factorial(3)//math.prod(factorial(v) for v in cc.values())
        D+=perms
    return R, D, R-D
print("ground-truth excess(p,n) = #(V cap mu_n^6 mod p) - diagonal")
print(f"  {'n':>3} {'p':>7} {'rho=n/sqrtp':>11} {'R=#V':>9} {'diag D':>8} {'excess':>9} {'exc/n^2':>8} {'exc/n^3':>9}")
for n in [8,16]:
    for p in [q for q in range(n*n-3*n, n*n+30*n) if q%n==1 and isp(q)][:5]:
        R,D,E=excess(p,n)
        print(f"  {n:>3} {p:>7} {n/math.sqrt(p):>11.3f} {R:>9} {D:>8} {E:>9} {E/n**2:>8.3f} {E/n**3:>9.4f}")
    print()
