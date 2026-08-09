from itertools import combinations
from collections import Counter

def gen(n,p):
    for g in range(2,p):
        if pow(g,(p-1)//n,p)!=1 and all(pow(g,(p-1)//n*k,p)!=1 for k in range(1,n)):
            pass
    # primitive n-th root
    for w in range(2,p):
        if pow(w,n,p)==1 and all(pow(w,d,p)!=1 for d in range(1,n)):
            return w
    return None

def run(n,m,p,w):
    om=gen(n,p); assert om, (n,p)
    mu=[pow(om,j,p) for j in range(n)]
    G=Counter()
    for S in combinations(range(n),m):
        z=tuple(sum(pow(mu[j],r,p) for j in S)%p for r in range(1,w+1))
        G[z]+=1
    zero=tuple([0]*w)
    mx=max(G.values())
    args=[z for z,v in G.items() if v==mx]
    return dict(n=n,m=m,p=p,w=w,pop=sum(G.values()),cells=len(G),
                G0=G.get(zero,0), maxG=mx, nargmax=len(args),
                zero_is_max=(G.get(zero,0)==mx), argmax_sample=args[:3])

for (n,m,p,w) in [(16,6,97,2),(16,6,193,2),(16,4,97,2),(16,8,97,2),
                  (16,6,97,3),(32,6,97,2),(32,4,193,2),(16,5,97,2)]:
    try:
        r=run(n,m,p,w)
        flag = "ZERO IS MAX" if r['zero_is_max'] else "zero NOT max"
        print(f"n={r['n']:>3} m={r['m']} p={r['p']:>4} w={r['w']}  pop={r['pop']:>9}  "
              f"cells={r['cells']:>6}  G(0)={r['G0']:>6}  max={r['maxG']:>6}  "
              f"#argmax={r['nargmax']:>4}   {flag}")
    except AssertionError:
        print(f"n={n} p={p}: no primitive n-th root (n does not divide p-1)")
