import itertools
from math import comb

def poly_mul(a,b,h):
    r=[0]*h
    for i,ai in enumerate(a):
        if ai:
            for k in range(h-i):
                r[i+k]^=b[k]
    return r
def gvec(x,h):           # g = (1+w)^x + 1  in F2[w]/(w^h)
    v=[(comb(x,d)%2 if d<=x else 0) for d in range(h)]; v[0]^=1; return v
def e_r(gs,r,h):         # elementary symmetric fn of the g's
    dp=[[0]*h for _ in range(r+1)]; dp[0][0]=1
    for g in gs:
        for s in range(min(r,len(gs)),0,-1):
            p=poly_mul(dp[s-1],g,h)
            dp[s]=[a^b for a,b in zip(dp[s],p)]
    return dp[r]

h=16
print("=== rung formulas: [t^j][w^d]P = sum_r C(m-r,j-r)[w^d]e_r(g) ===")
import random
random.seed(1)
ok=True
for _ in range(200):
    m=random.randint(3,7); j=random.randint(1,m)
    xs=random.sample(range(2*h),m); gs=[gvec(x,h) for x in xs]
    lhs=[0]*h
    for r in range(0,m+1):
        c=comb(m-r,j-r)%2 if j>=r else 0
        if c: lhs=[a^b for a,b in zip(lhs, e_r(gs,r,h) if r>0 else ([1]+[0]*(h-1)))]
    # direct: [t^j] prod(1+t f_i) = e_j(f), f=g+1
    fs=[[x for x in g] for g in gs]
    for f in fs: f[0]^=1
    rhs=e_r(fs,j,h)
    if lhs!=rhs: ok=False; print("  MISMATCH",m,j,xs); break
print("  identity e_j(1+g) = sum_r C(m-r,j-r) e_r(g):", "OK (200 random)" if ok else "FAILED")

print("\n=== j=3, m = 2 mod 4  =>  [t^3]P collapses to e_3(g) ===")
bad=0; tot=0
for m in [6,10,14,18,22]:
    c1,c2 = comb(m-1,2)%2, comb(m-2,1)%2
    tot+=1
    if (c1,c2)!=(0,0): bad+=1
    print("   m=%2d : C(m-1,2)=%d  C(m-2,1)=%d  -> ladder = e_3(g) alone: %s"%(m,c1,c2,(c1,c2)==(0,0)))

print("\n=== leading rung: [w^3] e_3(g) = C(e,3) mod 2, e = #odd addresses ===")
bad=0
for _ in range(400):
    m=random.randint(3,9); xs=random.sample(range(1,2*h),m)
    gs=[gvec(x,h) for x in xs]; e3=e_r(gs,3,h)
    e=sum(1 for x in xs if x%2)
    if e>=3 and e3[3]!=(comb(e,3)%2): bad+=1
print("   mismatches:", bad, "/400   (so e_3(U)=0 with m=2 mod 4 forces C(e,3) even, i.e. e != 3 mod 4)")
