import itertools, random
from collections import Counter
def run(N,m,j,samples=12,maxsup=60):
    H=N//2
    def ejvec(U):
        c=[0]*H
        for A in itertools.combinations(U,j):
            s=sum(A)%N
            if s<H: c[s]+=1
            else:   c[s-H]-=1
        return c
    def allzero(S):
        cnt=[0]*H
        for A in itertools.combinations(S,j): cnt[sum(A)%H]^=1
        return not any(cnt)
    bad=[]
    for S in itertools.combinations(range(H),m):
        if allzero(S):
            bad.append(S)
            if len(bad)>=maxsup: break
    if not bad: return None
    rng=random.Random(1); lev=Counter(); zero=0; tot=0
    for S in bad:
        for _ in range(samples):
            U=[s+H*rng.randint(0,1) for s in S]
            v=ejvec(U); tot+=1; d=0
            while any(v) and all(x%2==0 for x in v): v=[x//2 for x in v]; d+=1
            if not any(v): zero+=1
            else: lev[d]+=1
    return len(bad),tot,zero,dict(sorted(lev.items()))
for (N,m,j) in [(32,8,4),(32,10,5),(32,12,6),(32,12,2)]:
    r=run(N,m,j)
    if r is None: print("n=%2d (m,j)=(%2d,%d): no failing supports"%(N,m,j)); continue
    b,t,z,lv=r
    print("n=%2d (m,j)=(%2d,%d): %3d failing supports, %5d configs | e_j=0 in %d | halvings needed: %s"%(N,m,j,b,t,z,lv))
