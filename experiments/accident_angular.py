from itertools import product
from collections import defaultdict
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def count_N(p,w,u):
    h=u//2; pw=[pow(w,j,p) for j in range(u)]
    D=defaultdict(int)
    for x in product((-1,0,1),repeat=h):
        D[sum(xi*pw[j] for j,xi in enumerate(x))%p]+=1
    return sum(D[(-sum(xi*pw[h+j] for j,xi in enumerate(x)))%p] for x in product((-1,0,1),repeat=u-h))
u=12
print("Galois-equivariance test: is the accident count independent of which primitive u-th root omega?")
print("  p    N(omega) for each primitive omega (t coprime to u)     all equal?")
for p in [pp for pp in range(200,900) if pp%u==1 and isprime(pp)]:
    g=2
    while pow(g,(p-1)//2,p)==1 or pow(g,(p-1)//3,p)==1: g+=1
    w=pow(g,(p-1)//u,p)
    vals=[count_N(p,pow(w,t,p),u) for t in range(1,u) if __import__('math').gcd(t,u)==1]
    print("%5d  %-42s %s"%(p,vals,"YES" if len(set(vals))==1 else "*** NO ***"))
