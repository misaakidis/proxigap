import itertools
from collections import Counter
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=32;m=16
H=list(itertools.product((-1,0,1),repeat=8))
bad=[];tot=0;mx=0
for p in range(97,60000):
    if (p-1)%u or not isp(p): continue
    for g in range(2,p):
        c=pow(g,(p-1)//u,p)
        if c!=1 and pow(c,u//2,p)!=1: om=c; break
    pw=[pow(om,j,p) for j in range(m)]
    A=Counter()
    for h in H: A[sum(h[i]*pw[i] for i in range(8))%p]+=1
    N=-1
    for h in H:
        c=A.get((-sum(h[i]*pw[8+i] for i in range(8)))%p)
        if c: N+=c
    if N<=0: continue
    tot+=1
    if N%u: bad.append((p,N,N%u))
    mx=max(mx,N//u)
print(f"u=32: primes with N>0: {tot};  N NOT divisible by u: {len(bad)}")
if bad: print("  exceptions:",bad[:12])
print(f"  max number of orbits N/u = {mx}")
