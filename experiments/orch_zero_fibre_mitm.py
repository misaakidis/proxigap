from itertools import combinations
n,m=32,6
def proot(n,p):
    for x in range(2,p):
        if pow(x,n,p)==1 and all(pow(x,d,p)!=1 for d in range(1,n)): return x
# INDEPENDENT ROUTE: build the p1=0 layer by meet-in-the-middle on 3+3, then filter p2.
def count_mitm(p):
    om=proot(n,p); mu=[pow(om,j,p) for j in range(n)]; mu2=[x*x%p for x in mu]
    from collections import defaultdict
    half=defaultdict(list)
    for T in combinations(range(n),3):
        s1=sum(mu[j] for j in T)%p; s2=sum(mu2[j] for j in T)%p
        half[s1].append((s2,T))
    tot=0
    for T in combinations(range(n),3):
        s1=sum(mu[j] for j in T)%p; s2=sum(mu2[j] for j in T)%p
        for (s2b,U) in half[(-s1)%p]:
            if (s2+s2b)%p: continue
            if set(T)&set(U): continue
            if T<U: tot+=1
    return tot
for p in [97,193,257,353,449,577]:
    print(f"p={p:>4}  MITM count = {count_mitm(p):>5}")
