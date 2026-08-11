import itertools, cmath, math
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
Z=[cmath.exp(2j*cmath.pi*k/u) for k in range(1,u,2)]
def negmul(a,b):
    r=[0]*(2*m)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: r[i+j]+=ai*bj
    return [r[i]-r[i+m] for i in range(m)]
def tnorm(v):
    cur=v[:]; mm=m
    while mm>1:
        neg=[(-1)**i*c for i,c in enumerate(cur)]
        r=[0]*(2*mm)
        for i,ai in enumerate(cur):
            if ai:
                for j,bj in enumerate(neg):
                    if bj: r[i+j]+=ai*bj
        pr=[r[i]-r[i+mm] for i in range(mm)]
        cur=[pr[2*i] for i in range(mm//2)]; mm//=2
    return cur[0]
def profile(v): return [abs(sum(v[j]*z**j for j in range(m)))**2 for z in Z]
def accidents(p,om):
    pw=[pow(om,j,p) for j in range(m)]
    A={}
    for h in H: A.setdefault(sum(h[i]*pw[i] for i in range(8))%p,[]).append(h)
    out=[]
    for h in H:
        r=(-sum(h[i]*pw[8+i] for i in range(8)))%p
        for g in A.get(r,[]):
            v=list(g)+list(h)
            if any(v): out.append(v)
    return out
print("THE MODULE CAGE:  p_ideal = (gamma) principal with ternary gamma  =>  every accident is alpha*gamma")
print("   and ||alpha||^2 <= m / min_b |gamma(zeta_b)|^2.   If min > m/2 then alpha = +-zeta^j: N = u.\n")
print(f"{'p':>7} {'N':>6} {'N/u':>5} {'w(g)':>5} {'min|g_b|^2':>11} {'m/2':>5} {'flat?':>6} {'||a||^2 cap':>11} {'pred N':>7}")
for p in [x for x in range(15000,60000) if (x-1)%u==0 and isp(x)][:60]:
    om=None
    for g in range(2,p):
        c=pow(g,(p-1)//u,p)
        if c!=1 and pow(c,u//2,p)!=1: om=c; break
    accs=accidents(p,om)
    if not accs: continue
    # find a principal generator: |Norm| == p exactly
    gen=None
    for v in accs:
        if abs(tnorm(v))==p: gen=v; break
    if gen is None: continue
    N=len(accs)
    pr=profile(gen); mn=min(pr); w=sum(1 for x in gen if x)
    cap=m/mn
    flat = mn> m/2
    # count alpha in Z^m with ||alpha||^2 <= cap  (=2m+1 if cap<2, i.e. only 0,+-e_j)
    predN = u if flat else -1
    print(f"{p:>7} {N:>6} {N//u:>5} {w:>5} {mn:>11.3f} {m/2:>5.1f} {'YES' if flat else 'no':>6} {cap:>11.2f} {predN if predN>0 else '-':>7}")
