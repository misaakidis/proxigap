import itertools, random
from math import comb
from collections import Counter

def gvec(x,h): 
    v=[(comb(x,d)%2 if d<=x else 0) for d in range(h)]; v[0]^=1; return v
def mul(a,b,h):
    r=[0]*h
    for i,ai in enumerate(a):
        if ai:
            for k in range(h-i): r[i+k]^=b[k]
    return r
def e3(gs,h):
    d1=[0]*h; d2=[0]*h; d3=[0]*h
    for g in gs:
        d3=[a^b for a,b in zip(d3,mul(d2,g,h))]
        d2=[a^b for a,b in zip(d2,mul(d1,g,h))]
        d1=[a^b for a,b in zip(d1,g)]
    return d3
def val(v,h):
    for i,c in enumerate(v):
        if c: return i
    return h
def pairfree(xs,n):
    h=n//2; S=set(xs)
    return all(((x+h)%n) not in S for x in xs)

for n,m in [(16,6),(32,6)]:
    h=n//2; dist=Counter(); tot=0; deep=0
    for xs in itertools.combinations(range(n),m):
        if not pairfree(xs,n): continue
        tot+=1
        v=val(e3([gvec(x,h) for x in xs],h),h)
        dist[v]+=1
        if v>=h: deep+=1
    print("n=%2d m=%2d : pair-free configs=%d ; v(e_3(g)) distribution=%s ; reaching v>=h(=%d): %d"
          %(n,m,tot,dict(sorted(dist.items())),h,deep))

# larger masses at n=32 by exhaustive-with-pruning on m=10 is too big: sample
n,m,h=32,10,16
random.seed(0); tot=0; dist=Counter()
while tot<300000:
    xs=tuple(sorted(random.sample(range(n),m)))
    if not pairfree(xs,n): continue
    tot+=1
    dist[val(e3([gvec(x,h) for x in xs],h),h)]+=1
print("n=32 m=10 (300k random pair-free): v(e_3(g)) dist=%s ; v>=16: %d"%(dict(sorted(dist.items())),dist[16]))
