"""R84 -- which SPORADIC sub-family binds (slowest decay)?  Measure the count decay alpha
for near-flip killers stratified by c_fold weight, across q.  The binding family = smallest alpha.
Also measure genuine-row count per weight class to confirm alpha = min genuine.
"""
import itertools, collections, math, cmath
def is_prime(x):
    if x<2: return False
    if x%2==0: return x==2
    d=3
    while d*d<=x:
        if x%d==0: return False
        d+=2
    return True
def proot(n,p):
    for g in range(2,p):
        if pow(g,n,p)==1 and pow(g,n//2,p)!=1: return g
    return None
def char0zero(c,n,r):
    return abs(sum(c[x]*cmath.exp(2j*cmath.pi*r*x/n) for x in range(n) if c[x]))<1e-9
def strat(n,q,t,p):
    """counts by c_fold weight, and min genuine-rows within each weight."""
    h=n//2; g=proot(n,p)
    pw=[[pow(g,(r*i)%n,p) for i in range(n)] for r in range(1,q+1)]
    fib=collections.defaultdict(list)
    for M in itertools.combinations(range(n),t):
        fib[tuple(sum(pw[r][i] for i in M)%p for r in range(q))].append(M)
    cnt=collections.Counter(); gmin=collections.defaultdict(lambda:999)
    for mem in fib.values():
        if len(mem)<2: continue
        for A,B in itertools.combinations(mem,2):
            c=[0]*n
            for a in A: c[a]+=1
            for b in B: c[b]-=1
            w=sum((c[y]+c[y+h])&1 for y in range(h))
            cnt[w]+=1
            gg=sum(1 for r in range(1,q+1) if not char0zero(c,n,r))
            gmin[w]=min(gmin[w],gg)
    return cnt,gmin
def fit(pts):
    xs=[math.log2(p) for p,c in pts if c>0]; ys=[math.log2(c) for p,c in pts if c>0]
    if len(xs)<2: return None
    mx=sum(xs)/len(xs); my=sum(ys)/len(ys); den=sum((x-mx)**2 for x in xs)
    return -sum((x-mx)*(y-my) for x,y in zip(xs,ys))/den if den else None
PRIMES=[p for p in range(2,2000) if is_prime(p)]
n=32; h=16
print("=== binding sub-family: alpha by c_fold-weight class, and min genuine rows ===",flush=True)
for q,t in [(2,6),(3,6),(4,6)]:
    series=collections.defaultdict(list); gm={}
    got=0
    for p in PRIMES:
        if (p-1)%n==0 and proot(n,p):
            cnt,gmin=strat(n,q,t,p)
            for w,c in cnt.items(): series[w].append((p,c))
            for w,gg in gmin.items(): gm.setdefault(w,gg)
            got+=1
            if got>=5: break
    print(" q=%d t=%d:"%(q,t),flush=True)
    for w in sorted(series):
        a=fit(series[w][:5])
        print("   wt=%2d : alpha=%s  min_genuine=%s  counts %s"
              %(w,("%.2f"%a) if a is not None else "n/a",gm.get(w),
                " ".join("%d:%d"%(p,c) for p,c in series[w][:5])),flush=True)
    print(flush=True)
