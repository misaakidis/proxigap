"""R84 -- AUDIT: is the near-flip count decay exponent alpha ~ q or ~ 2?
Clean measurement of #{sporadic (non-condensate) near-flip killers} vs p, across q, fixed n.
A sporadic killer = a band-killer that is NOT a full coset-union (block) -- the dangerous ones.
"""
import itertools, collections, math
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
def is_block(M,n,B):
    S=set(M)
    return all(((x+B)%n) in S for x in S)
def sporadic_killers(n,q,t,p):
    """#same-fibre pairs where at least one member is NON-block (sporadic)."""
    D=1
    while D<=q: D*=2
    B=n//D
    h=n//2; g=proot(n,p)
    pw=[[pow(g,(r*i)%n,p) for i in range(n)] for r in range(1,q+1)]
    fib=collections.defaultdict(list)
    for M in itertools.combinations(range(n),t):
        fib[tuple(sum(pw[r][i] for i in M)%p for r in range(q))].append(M)
    cnt=0
    for mem in fib.values():
        if len(mem)<2: continue
        nb=[M for M in mem]
        for A,Bs in itertools.combinations(mem,2):
            # sporadic if the DIFFERENCE is not coset-constant, i.e. not both blocks giving block diff
            if not (is_block(A,n,B) and is_block(Bs,n,B)):
                cnt+=1
    return cnt
def fit(pts):
    xs=[math.log2(p) for p,c in pts if c>0]; ys=[math.log2(c) for p,c in pts if c>0]
    if len(xs)<2: return None
    mx=sum(xs)/len(xs); my=sum(ys)/len(ys)
    den=sum((x-mx)**2 for x in xs)
    if den==0: return None
    a=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/den
    return -a
PRIMES=[p for p in range(2,4000) if is_prime(p)]
print("=== alpha(q) audit: #sporadic near-flip killers ~ p^(-alpha) ===",flush=True)
print("  n   q   t   alpha    (p:count trend)",flush=True)
for n in (32,):
    for q,t in [(1,4),(2,4),(3,4),(4,6),(5,8)]:
        pts=[]
        for p in PRIMES:
            if (p-1)%n==0 and proot(n,p):
                c=sporadic_killers(n,q,t,p)
                if c>0: pts.append((p,c))
                if len(pts)>=6: break
        a=fit(pts)
        tr=" ".join("%d:%d"%(p,c) for p,c in pts[:6])
        print("  %2d  %d  %2d   %s   %s"%(n,q,t,("%.2f"%a) if a else "n/a",tr),flush=True)
