import itertools, random
from math import comb, log2
from collections import Counter

def make(N):
    H=N//2
    binmod2=[[comb(i,r)%2 for r in range(H)] for i in range(H)]
    def e3vec(xs):
        c=[0]*H
        for a,b,d in itertools.combinations(xs,3):
            s=(a+b+d)%N
            if s<H: c[s]+=1
            else:   c[s-H]-=1
        return c
    def wval(c):
        v=[0]*H
        for i,ci in enumerate(c):
            if ci%2:
                row=binmod2[i]
                for r in range(H):
                    if row[r]: v[r]^=1
        for i,b in enumerate(v):
            if b: return i
        return H
    def full_val(c):
        depth=0
        while True:
            r=wval(c)
            if r<H: return depth*H+r
            if all(x==0 for x in c): return None
            c=[x//2 for x in c]; depth+=1
    return H,e3vec,full_val

for N,m,mode in [(32,6,'all'),(32,8,'sample'),(32,10,'sample'),(64,6,'sample'),(64,10,'sample')]:
    H,e3vec,full_val=make(N)
    vals=Counter(); zero=0; cnt=0
    if mode=='all':
        it=itertools.combinations(range(N),m)
    else:
        def gen():
            random.seed(7)
            while True: yield tuple(sorted(random.sample(range(N),m)))
        it=gen()
    for xs in it:
        S=set(xs)
        if any(((x+H)%N) in S for x in xs): continue
        fv=full_val(e3vec(xs))
        if fv is None: zero+=1
        else: vals[fv]+=1
        cnt+=1
        if mode=='sample' and cnt>=120000: break
    mx=max(vals) if vals else -1
    print("N=%2d m=%2d (%s, %d configs): max v_q(e_3)=%d   h=%d   exceeds h: %s   zeros: %d"
          %(N,m,mode,cnt,mx,H,"YES" if mx>H else "no",zero))
    print("     dist:", dict(sorted(vals.items())))
