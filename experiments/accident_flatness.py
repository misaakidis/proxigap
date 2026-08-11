import itertools, math, random, statistics
random.seed(5)
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=32;m=16;w_id=lambda h:sum(1 for x in h if x)
def negmulmod(a,b,mm):
    r=[0]*(2*mm)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: r[i+j]+=ai*bj
    return [r[i]-r[i+mm] for i in range(mm)]
def tower_norm(v):
    cur=v[:]; mm=len(cur)
    while mm>1:
        neg=[(-1)**i*c for i,c in enumerate(cur)]
        prod=negmulmod(cur,neg,mm)
        cur=[prod[2*i] for i in range(mm//2)]; mm//=2
    return cur[0]
def delta(v):
    acc=[0]*m
    idx=[j for j in range(m) if v[j]]
    for i in idx:
        for j in idx:
            if i==j: continue
            e=(i-j)%u
            acc[e%m]+=(1 if e<m else -1)*v[i]*v[j]
    return sum(a*a for a in acc[1:])
H=list(itertools.product((-1,0,1),repeat=8))
print("u=32, m=16: MIN-WEIGHT accident vectors -- forced flatness vs random baseline")
print(f"{'p':>7} {'w':>3} {'Delta':>6} {'E=w(w-1)':>9} {'GM2/AM':>8} {'floor p^(1/8)/w':>15} {'rnd med GM2/AM':>15}")
rows=[]
for p in [x for x in range(97,60000) if (x-1)%u==0 and isp(x)][::22]:
    for g in range(2,p):
        c=pow(g,(p-1)//u,p)
        if c!=1 and pow(c,u//2,p)!=1: om=c; break
    pw=[pow(om,j,p) for j in range(m)]
    A={}
    for h in H:
        r=sum(h[i]*pw[i] for i in range(8))%p
        wt=w_id(h)
        if r not in A or A[r][0]>wt: A[r]=(wt,h)
    bestv=None;bw=99
    for h in H:
        r=(-sum(h[i]*pw[8+i] for i in range(8)))%p
        if r in A:
            wt=A[r][0]+w_id(h)
            if wt and wt<bw:
                bw=wt; bestv=list(A[r][1])+list(h)
    if bestv is None: continue
    v=bestv; wv=bw
    N=abs(tower_norm(v)); D=delta(v)
    gm2am=(N**(1.0/8))/wv   # GM of |V|^2 = N^(2/m) = N^(1/8); AM = w
    floor=(p**(1.0/8))/wv
    # random baseline: same weight
    rvals=[]
    for _ in range(300):
        rv=[0]*m
        for j in random.sample(range(m),wv): rv[j]=random.choice((1,-1))
        rN=abs(tower_norm(rv))
        if rN: rvals.append((rN**(1.0/8))/wv)
    med=statistics.median(rvals)
    rows.append((p,wv,D,wv*(wv-1),gm2am,floor,med))
    print(f"{p:>7} {wv:>3} {D:>6} {wv*(wv-1):>9} {gm2am:>8.3f} {floor:>15.3f} {med:>15.3f}")
fl=[r[4] for r in rows]; md=[r[6] for r in rows]; dd=[r[2]/r[3] for r in rows]
print(f"\nsummary over {len(rows)} primes:")
print(f"  accident GM2/AM: median {statistics.median(fl):.3f}   random-baseline median {statistics.median(md):.3f}")
print(f"  Delta/w(w-1) of accidents: median {statistics.median(dd):.3f}  (random mean = 1 by the identity)")
