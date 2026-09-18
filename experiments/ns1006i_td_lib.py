import sys, itertools, random, math, collections
sys.path.insert(0,'experiments')
from ns1006g_two_metrics import val, INF
def v2(k): return (k&-k).bit_length()-1
def mulx(n,a,e):  # multiply ring element by zeta^e
    h=n//2; out=[0]*h
    for k,c in enumerate(a):
        if c:
            q=(k+e)%n
            if q>=h: out[q-h]-=c
            else: out[q]+=c
    return out
def es(n,T):
    h=n//2; one=[0]*h; one[0]=1
    e=[one]
    for x in T:
        new=[one]+[[0]*h for _ in range(len(e))]
        for j in range(1,len(e)+1):
            a=e[j] if j<len(e) else [0]*h
            b=mulx(n,e[j-1],x)
            new[j]=[p+q for p,q in zip(a,b)]
        e=new
    return e
