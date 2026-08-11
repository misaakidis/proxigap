import numpy as np, itertools
from collections import Counter
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
def halfsums(pw, p):
    H=np.zeros(1,dtype=np.int64)
    for a in pw:
        H=np.concatenate(((H-a)%p,H%p,(H+a)%p))
    return H
def N_mitm(p,om,m):
    pw=[pow(om,j,p) for j in range(m)]
    h=m//2
    H1=halfsums(pw[:h],p); H2=np.sort(halfsums(pw[h:],p))
    q=(-H1)%p
    lo=np.searchsorted(H2,q,'left'); hi=np.searchsorted(H2,q,'right')
    return int((hi-lo).sum())-1
# brute (itertools) for m=16, u=32
def N_brute(p,om,m):
    pw=[pow(om,j,p) for j in range(m)]
    h=m//2
    A=Counter()
    for v in itertools.product((-1,0,1),repeat=h):
        A[sum(v[j]*pw[j] for j in range(h))%p]+=1
    N=0
    for v in itertools.product((-1,0,1),repeat=h):
        s=sum(v[j]*pw[h+j] for j in range(h))%p
        c=A.get((-s)%p)
        if c: N+=c
    return N-1
m=16;u=32
for p in (32993,51137,55009):
    for g in range(2,p):
        c=pow(g,(p-1)//u,p)
        if c!=1 and pow(c,u//2,p)!=1: om=c; break
    a=N_mitm(p,om,m); b=N_brute(p,om,m)
    print(f"p={p}: numpy-MITM={a}  brute={b}  {'OK' if a==b else 'MISMATCH'}")
