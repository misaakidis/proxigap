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
def e_r(gs,r,h):
    dp=[[0]*h for _ in range(r+1)]; dp[0][0]=1
    for g in gs:
        for s in range(r,0,-1):
            p=mul(dp[s-1],g,h)
            dp[s]=[a^b for a,b in zip(dp[s],p)]
    return dp[r]
def val(v,h):
    for i,c in enumerate(v):
        if c: return i
    return h
def lowbit(x): return (x & -x) if x else 0

# CLAIM: with depths L_i = lowbit(x_i) sorted, S_r = L_1+..+L_r,
#   v(e_r(g)) = S_r   iff   C(b, r-a) is ODD,
# where L = r-th smallest depth, a = #(depth < L), b = #(depth == L).
h=32; rng=random.Random(1)
ok=deeper_ok=0; bad=0; N=0
for _ in range(4000):
    m=rng.randint(3,9); r=rng.randint(1,min(4,m))
    xs=rng.sample(range(1,2*h), m)
    Ls=sorted(lowbit(x) for x in xs)
    S=sum(Ls[:r]); L=Ls[r-1]
    a=sum(1 for x in Ls if x<L); b=sum(1 for x in Ls if x==L)
    pred_eq = (comb(b, r-a)%2==1)
    v=val(e_r([gvec(x,h) for x in xs],r,h),h)
    if S>=h: continue
    N+=1
    if pred_eq:
        if v==S: ok+=1
        else: bad+=1
    else:
        if v>S: deeper_ok+=1
        else: bad+=1
print("ultrametric Hadamard equality, Lucas as tie-breaker:")
print("  tested %d configs |  equality predicted & held: %d |  strict-deeper predicted & held: %d |  FAILURES: %d"
      %(N,ok,deeper_ok,bad))

# specialisation: all-odd case, r=3  ->  C(e,3) odd
bad2=0; n2=0
for _ in range(2000):
    m=rng.randint(3,9); xs=rng.sample(range(1,2*h), m)
    e=sum(1 for x in xs if x%2)
    if e<3: continue
    n2+=1
    v=val(e_r([gvec(x,h) for x in xs],3,h),h)
    if (v==3) != (comb(e,3)%2==1): bad2+=1
print("  specialisation r=3, depth-1 tie of size e:  v=3 <=> C(e,3) odd  |  tested %d, failures %d"%(n2,bad2))
