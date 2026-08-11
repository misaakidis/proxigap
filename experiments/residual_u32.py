import itertools, math, statistics
from collections import Counter
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=32;m=16;P3=3**m
H=list(itertools.product((-1,0,1),repeat=8))   # 6561 half-vectors
print(f"u=32, m=16: ternary box 3^16={P3}, norm ceiling <= m^(m/2)=16^8={16**8:.3g} = 2^32")
print("ALL tested primes sit FAR BELOW the norm ceiling -- the prize-analogous regime")
print("(at u=16 every p>2401 had N=0 for the trivial reason p > ceiling; that sample was uninformative)\n")
best=[]; nz=0
for p in range(97,60000):
    if (p-1)%u or not isp(p): continue
    om=None
    for g in range(2,p):
        cand=pow(g,(p-1)//u,p)
        if cand!=1 and pow(cand,u//2,p)!=1: om=cand; break
    pw=[pow(om,j,p) for j in range(m)]
    A=Counter()
    for h in H: A[(h[0]*pw[0]+h[1]*pw[1]+h[2]*pw[2]+h[3]*pw[3]+h[4]*pw[4]+h[5]*pw[5]+h[6]*pw[6]+h[7]*pw[7])%p]+=1
    N=0
    for h in H:
        s=(h[0]*pw[8]+h[1]*pw[9]+h[2]*pw[10]+h[3]*pw[11]+h[4]*pw[12]+h[5]*pw[13]+h[6]*pw[14]+h[7]*pw[15])%p
        c=A.get((-s)%p)
        if c: N+=c
    N-=1
    if N: nz+=1
    best.append((N*p/P3,p,N))
best.sort(reverse=True)
tot=len(best); rs=[r for r,_,_ in best]
print(f"primes tested: {tot}   N>0: {nz} ({100*nz/tot:.1f}%)   N=0: {tot-nz}")
print(f"mean R = {statistics.mean(rs):.4f} (model 1)   MAX R = {max(rs):.3f}   #R>2: {sum(1 for r in rs if r>2)}   #R>3: {sum(1 for r in rs if r>3)}")
print(f"\ntop 10 by R = N*p/3^m:")
for r,p,N in best[:10]:
    print(f"   p={p:>7}  N={N:>7}  R={r:>6.3f}  orbits N/u={N//u}")
print(f"\nmax R by window (creep test):")
for lo,hi in [(97,5000),(5000,15000),(15000,30000),(30000,60000)]:
    w=[r for r,p,_ in best if lo<=p<hi]
    if w: print(f"   p in [{lo:>5},{hi:>5}): n={len(w):>4}  maxR={max(w):.3f}  meanR={statistics.mean(w):.3f}")
