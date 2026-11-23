import random
def smooth(p,n):
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in range(2,p) if (p-1)%q==0 and all(q%r for r in range(2,q))):
            w=pow(g,(p-1)//n,p); return [pow(w,i,p) for i in range(n)]
cases=[(73,8,4,[2,3]),(89,8,4,[2,3]),(97,8,4,[2,3]),(97,16,12,[2,3]),(113,16,12,[2,3])]
for p,n,k,es in cases:
    doms=[('smooth',smooth(p,n))]+[(f'rand{s}',random.Random(s*7919+p*n).sample(range(1,p),n)) for s in (1,2,3)]
    for tag,d in doms:
        for e in es:
            print(f"./lines {p} {k} {e} {' '.join(map(str,d))} | sed s/^/{tag}_/")
