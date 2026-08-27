import itertools
def pairfree(U,n):
    h=n//2; S=set(U)
    return all(((x+h)%n) not in S for x in U)
n=8; h=4; U=[0,1,2,3]
print("U =",U,"  pair-free:",pairfree(U,n))
for j in [1,2]:
    for A in itertools.combinations(U,j):
        rest=[u for u in U if u not in A]
        for B in itertools.combinations(rest,j):
            if (sum(A)-sum(B))%n==h:
                print("  COUNTEREXAMPLE j=%d : A=%s B=%s -> products are opposite"%(j,A,B))
print()
for n,jlist,mmax in [(8,[2],4),(16,[2,3],6)]:
    h=n//2
    for j in jlist:
        tot=ok=0
        for m in range(2*j, mmax+1):
            for U in itertools.combinations(range(n),m):
                if not pairfree(U,n): continue
                tot+=1
                prods=[sum(A)%n for A in itertools.combinations(U,j)]
                sp=set(prods)
                if all((p+h)%n not in sp for p in prods): ok+=1
        print("n=%2d j=%d : %5d pair-free configs | j-products pair-free in %d (%.1f%%)"%(n,j,tot,ok,100*ok/tot if tot else 0))
