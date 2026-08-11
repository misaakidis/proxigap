import itertools, math, statistics
from collections import Counter
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=16;m=8;P3=3**m
H=list(itertools.product((-1,0,1),repeat=4))   # 81 half-vectors
print("DIRECT ATTACK ON THE RESIDUAL: N for every admissible p, R = N*p/3^m (model E[R]=1)")
print("meet-in-the-middle over the two halves of the ternary box\n")
best=[]; nz=0
for p in range(17,120000):
    if (p-1)%u or not isp(p): continue
    # element of order u: g^((p-1)/u) for the first g that works
    om=None
    for g in range(2,p):
        cand=pow(g,(p-1)//u,p)
        if cand==1: continue
        ok=all(pow(cand,u//q,p)!=1 for q in (2,))
        if ok: om=cand; break
    pw=[pow(om,j,p) for j in range(m)]
    A=Counter((sum(h[i]*pw[i] for i in range(4)))%p for h in H)
    N=0
    for h in H:
        s=sum(h[i]*pw[4+i] for i in range(4))%p
        N+=A.get((-s)%p,0)
    N-=1                      # remove the all-zero vector
    if N: nz+=1
    best.append((N*p/P3,p,N))
best.sort(reverse=True)
tot=len(best); rs=[r for r,_,_ in best]
print(f"primes tested: {tot}   N>0: {nz} ({100*nz/tot:.1f}%)   N=0: {tot-nz}")
print(f"mean R = {statistics.mean(rs):.4f} (model 1)   MAX R = {max(rs):.3f}   #R>2: {sum(1 for r in rs if r>2)}")
print(f"\ntop 8 by R:")
for r,p,N in best[:8]:
    print(f"   p={p:>7}  N={N:>5}  R={r:>6.3f}   orbits N/u={N//u}")
print(f"\nmax R by window (does it creep?):")
for lo,hi in [(17,5000),(5000,20000),(20000,50000),(50000,120000)]:
    w=[r for r,p,_ in best if lo<=p<hi]
    if w: print(f"   p in [{lo:>6},{hi:>6}): n={len(w):>4}  maxR={max(w):.3f}  meanR={statistics.mean(w):.3f}  frac(N=0)={sum(1 for x in w if x==0)/len(w):.3f}")
