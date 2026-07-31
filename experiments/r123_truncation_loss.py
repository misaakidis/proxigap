import itertools
from collections import defaultdict
def gen(p,n):
    for a in range(2,p):
        g=pow(a,(p-1)//n,p)
        if g!=1 and pow(g,n//2,p)!=1: return g
    raise RuntimeError
def trunc(n,t,p,q):
    g=gen(p,n); pts=[pow(g,x,p) for x in range(n)]
    B=defaultdict(list)
    for S in itertools.combinations(range(n),t):
        e=[1]+[0]*t
        for x in S:
            v=pts[x]
            for k in range(t,0,-1): e[k]=(e[k]+v*e[k-1])%p
        B[tuple(e[1:q+1])].append((S,e[t]))
    coll=disj=0; ex=None
    for lst in B.values():
        if len(lst)<2: continue
        for i in range(len(lst)):
            for j in range(i+1,len(lst)):
                if lst[i][1]==lst[j][1]: continue
                coll+=1
                if not set(lst[i][0])&set(lst[j][0]):
                    disj+=1
                    if ex is None: ex=(lst[i][0],lst[j][0])
    return coll,disj,ex
print("(C) q = t-1 TRUNCATION LOSS -- the #46 postdiction test")
print("    By Newton (p > t always here) the first t-1 power sums determine e_1..e_{t-1},")
print("    so a q=t-1 collision is a pair of t-sets whose monic polynomials differ ONLY")
print("    in the constant term.  Counting pairs with equal e_1..e_{t-1} but DIFFERENT e_t.")
for (n,t) in [(8,4),(16,4),(16,8),(32,4)]:
    for p in [17,97,113,193,449]:
        if p%n!=1: continue
        q=t-1
        c,d,ex=trunc(n,t,p,q)
        print(f"  n={n:>3} t={t} p={p:>4} q=t-1={q}: collisions(diff e_t)={c:>6}  disjoint={d:>5}"
              + (f"   e.g. {ex[0]} vs {ex[1]}" if ex else ""))
