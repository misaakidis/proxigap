import itertools, math
from collections import Counter
src=open("cubicperm.py").read(); exec(src.split("\nseen=set()\nfor n")[0])
def args(a,b,c,d,y,n):
    P=[2*a,2*b,2*y[0],None]; out=[]
    for i in (1,2):
        P=[2*a,2*b,2*y[0],2*y[i]]; Q=[d,c,y[0],y[i]]
        s=lambda E,p,q: E[p]-E[q]
        out.append(([s(P,0,2),s(P,1,3),s(Q,0,3),s(Q,1,2)],[s(Q,0,2),s(Q,1,3),s(P,0,3),s(P,1,2)]))
    return out
def canon_type(cfg,n):
    a,b,c,d,y=fold(cfg,n); best=None
    for (A,B,C,D) in ((a,b,c,d),(b,a,d,c)):
        for A2 in (A,(A+n//2)%n):          # which of +-a is called a (A=a^2 unchanged, kept for completeness)
            for yy in itertools.permutations(y):
                key=tuple(sorted(tuple(sorted(match_types(l,r,n))) for l,r in args(A2,B,C,D,list(yy),n)))
                if best is None or key<best: best=key
    return best
seen=set()
for n in (16,32,64):
    L=cache(n); T=Counter(canon_type(cfg,n) for cfg in L)
    new=set(T)-seen; seen|=set(T)
    print(f"n={n}: configurations {len(L)}, canonical matching types {len(T)}, new {len(new)}")
