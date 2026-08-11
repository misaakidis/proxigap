import itertools, cmath, math, random, statistics
random.seed(19)
def isp(n):
    if n<2 or (n%2==0 and n!=2): return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
u=32; m=16
H=list(itertools.product((-1,0,1),repeat=8))
Z=[cmath.exp(2j*cmath.pi*k/u) for k in range(1,u,2)]
def profile(v):
    x=[abs(sum(v[j]*z**j for j in range(m)))**2 for z in Z]
    mu=sum(x)/len(x)
    return [xi-mu for xi in x]
def orbit_reps(p,om):
    pw=[pow(om,j,p) for j in range(m)]
    A={}
    for h in H: A.setdefault(sum(h[i]*pw[i] for i in range(8))%p,[]).append(h)
    accs=[]
    for h in H:
        r=(-sum(h[i]*pw[8+i] for i in range(8)))%p
        for g in A.get(r,[]):
            v=list(g)+list(h)
            if any(v): accs.append(tuple(v))
    seen=set(); reps=[]
    for v in accs:
        w=list(v); canon=None
        for _ in range(u):
            w=[-w[-1]]+w[:-1]; t=tuple(w)
            if canon is None or t<canon: canon=t
        if canon not in seen:
            seen.add(canon); reps.append(list(v))
    return reps
def corr(a,b):
    num=sum(x*y for x,y in zip(a,b))
    da=math.sqrt(sum(x*x for x in a)); db=math.sqrt(sum(y*y for y in b))
    return num/(da*db) if da>0 and db>0 else 0.0
same=[]; cross_pool=[]; primes_multi=0
for p in [x for x in range(200000,500000) if (x-1)%u==0 and isp(x)][:120]:
    om=None
    for g in range(2,p):
        c=pow(g,(p-1)//u,p)
        if c!=1 and pow(c,u//2,p)!=1: om=c; break
    reps=orbit_reps(p,om)
    if len(reps)<2:
        if reps: cross_pool.append(profile(reps[0]))
        continue
    primes_multi+=1
    profs=[profile(v) for v in reps]
    for i in range(len(profs)):
        for j in range(i+1,len(profs)):
            same.append(corr(profs[i],profs[j]))
    cross_pool.append(profs[0])
cross=[]
for _ in range(4000):
    a,b=random.sample(cross_pool,2); cross.append(corr(a,b))
print(f"CO-RESIDENT ORBIT REPULSION (m=16 wet, {primes_multi} primes with >=2 orbits)")
print(f"  same-prime co-resident pair correlation: n={len(same)} mean={statistics.mean(same):+.4f} median={statistics.median(same):+.4f}")
print(f"  cross-prime independent baseline:        n={len(cross)} mean={statistics.mean(cross):+.4f}")
print(f"  DIFFERENCE (same-cross) = {statistics.mean(same)-statistics.mean(cross):+.4f}  (<0 => co-resident orbits REPEL)")
neg=sum(1 for c in same if c<0)
print(f"  anti-correlated co-resident pairs: {neg}/{len(same)} = {neg/len(same)*100:.1f}%")
