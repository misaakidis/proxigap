import itertools
from math import comb
from collections import Counter

def gvec(x,h):                       # g = (1+w)^x + 1
    v=[(comb(x,d)%2 if d<=x else 0) for d in range(h)]; v[0]^=1; return v
def mul(a,b,h):
    r=[0]*h
    for i,ai in enumerate(a):
        if ai:
            for k in range(h-i): r[i+k]^=b[k]
    return r
def inv(a,h):                        # inverse of a unit (a[0]=1) in F2[w]/(w^h)
    r=[0]*h; r[0]=1
    for k in range(1,h):
        s=0
        for i in range(1,k+1): s^=a[i]*r[k-i]
        r[k]=s
    return r
def reflect(g,h):                    # g -> g/(1+g)   (the x -> -x involution)
    f=[c for c in g]; f[0]^=1        # f = 1+g = (1+w)^x
    return mul(g, inv(f,h), h)
def e3(gs,h):
    d1=[0]*h; d2=[0]*h; d3=[0]*h
    for g in gs:
        d3=[a^b for a,b in zip(d3,mul(d2,g,h))]
        d2=[a^b for a,b in zip(d2,mul(d1,g,h))]
        d1=[a^b for a,b in zip(d1,g)]
    return d3

# sanity: reflect is an involution, and reflect(g_x) == g_{-x}
h=16
ok=all(reflect(reflect(gvec(x,h),h),h)==gvec(x,h) for x in range(1,2*h))
ok2=all(reflect(gvec(x,h),h)==gvec((-x)%(2*h) if (-x)%(2*h)<2*h else 0,h) for x in range(1,h))
print("reflect is an involution:",ok,"| reflect(g_x)=g_(-x):",ok2)

# THE TEST: at n=16,m=6 the mod-2 ladder had 256 survivors. How many survive the MIRROR too?
n,m,h=16,6,8
surv=[];both=[]
for xs in itertools.combinations(range(n),m):
    S=set(xs)
    if any(((x+h)%n) in S for x in xs): continue
    gs=[gvec(x,h) for x in xs]
    if any(e3(gs,h)): continue
    surv.append(xs)
    gr=[reflect(g,h) for g in gs]
    if not any(e3(gr,h)): both.append(xs)
print("n=16 m=6 : ladder survivors %d ; also surviving the MIRROR ladder %d"%(len(surv),len(both)))

# same at n=32, m=6
n,m,h=32,6,16
s2=b2=0
for xs in itertools.combinations(range(n),m):
    S=set(xs)
    if any(((x+h)%n) in S for x in xs): continue
    gs=[gvec(x,h) for x in xs]
    if any(e3(gs,h)): continue
    s2+=1
    if not any(e3([reflect(g,h) for g in gs],h)): b2+=1
print("n=32 m=6 : ladder survivors %d ; also surviving the MIRROR ladder %d"%(s2,b2))
