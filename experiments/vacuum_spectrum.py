import itertools, math
from collections import Counter
def negmul(a,b,mm):
    r=[0]*(2*mm)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: r[i+j]+=ai*bj
    return [r[i]-r[i+mm] for i in range(mm)]
def tnorm(v,mm):
    cur=v[:]
    while mm>1:
        neg=[(-1)**i*x for i,x in enumerate(cur)]
        pr=negmul(cur,neg,mm)
        cur=[pr[2*i] for i in range(mm//2)]; mm//=2
    return cur[0]
def isprimepow(n):
    n=abs(n)
    if n<2: return None
    d=2; base=None
    while d*d<=n:
        if n%d==0:
            base=d; e=0
            while n%d==0: n//=d; e+=1
            if n==1: return (base,e)
            return None
        d+=1
    return (n,1)
for m in (8,16):
    u=2*m
    spec=Counter()      # category
    normctr=Counter()
    units=[]
    total=0
    for v in itertools.product((-1,0,1),repeat=m):
        if not any(v): continue
        total+=1
        N=abs(tnorm(list(v),m))
        if N==1:
            spec['unit']+=1; 
            if m==8: units.append(v)
        else:
            pp=isprimepow(N)
            if pp and pp[1]==1: spec['prime']+=1
            elif pp: spec['prime_power']+=1
            else: spec['composite']+=1
    print(f"m={m} (u={u}): {total} nonzero ternary vectors")
    for k in ('unit','prime','prime_power','composite'):
        print(f"   {k:12s}: {spec[k]:7d}  ({100*spec[k]/total:.3f}%)")
    # windows: eta_a = 1+z+...+z^{a-1}, a=1..m-1, times monomials times signs -> orbit
    if m==8:
        # count how many of the units are single-window-orbit (Galois+shift+sign of some eta_a)
        nwin=0
        wins=set()
        for a in range(1,m):
            w=[1]*a+[0]*(m-a)
            for c in range(1,u,2):     # galois
                g=[0]*m
                for j in range(m):
                    if w[j]:
                        e=(c*j)%u; g[e%m]+=(1 if e<m else -1)
                ww=g[:]
                for _ in range(u):     # shift
                    ww=[-ww[-1]]+ww[:-1]
                    for sgn in (1,-1):
                        wins.add(tuple(sgn*x for x in ww))
        inwin=sum(1 for v in units if v in wins)
        print(f"   of {len(units)} units, {inwin} lie in a window orbit; {len(units)-inwin} are NON-window units")
