import cmath, math, random
import numpy as np
random.seed(7)
def make(u):
    m=u//2
    Z=np.array([cmath.exp(2j*cmath.pi*k/u) for k in range(1,u,2)])
    P=np.array([[z**j for j in range(m)] for z in Z])
    return m,P
def logN(v,P):                      # log of |Norm| = sum log|V(zeta)|
    a=np.abs(P@v)
    if (a<=1e-12).any(): return -1e18
    return float(np.log(a).sum())
def climb(m,P,w,iters=6000,restarts=6):
    best=-1e18
    for _ in range(restarts):
        v=np.zeros(m); sup=random.sample(range(m),w)
        for j in sup: v[j]=random.choice((1.,-1.))
        cur=logN(v,P)
        for _ in range(iters):
            sup=[j for j in range(m) if v[j]!=0]
            free=[j for j in range(m) if v[j]==0]
            j=random.choice(sup)
            old=v[j]
            if free and random.random()<0.6:
                k=random.choice(free); s=random.choice((1.,-1.))
                v[j]=0; v[k]=s; new=logN(v,P)
                if new>cur: cur=new
                else: v[j]=old; v[k]=0
            else:
                v[j]=-old; new=logN(v,P)
                if new>cur: cur=new
                else: v[j]=old
        best=max(best,cur)
    return best
for u in (32,64,128):
    m,P=make(u)
    print(f"=== u={u}, m={m} ===   gamma_max(w) = max N^(2/m)/w  by hill-climb")
    print(f"{'w':>4} {'maxN^(2/m)':>12} {'gamma_max':>10}   need gamma >= p^(2/m)/w to admit weight-w accidents")
    for w in ([2,3,4,7,8,12,16,20,24] if m>=32 else []):
        if w>m: continue
        b=climb(m,P,w)
        g=math.exp(2*b/m)
        print(f"{w:>4} {g:>12.4f} {g/w:>10.4f}")
    print()
