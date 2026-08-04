from itertools import combinations, product
n=16
def dark_exact(d,r):
    """sum_x d_x zeta^{rx} = 0 exactly in Z[zeta_16], using zeta^8 = -1
    so 1..zeta^7 is a Z-basis."""
    c=[0]*8
    for x in range(n):
        if not d[x]: continue
        e=(r*x)%16
        if e<8: c[e]+=d[x]
        else:   c[e-8]-=d[x]
    return all(v==0 for v in c)
def period(d,n):
    for pr in range(1,n):
        if n%pr: continue
        if all(d[i]==d[(i+pr)%n] for i in range(n)): return pr
    return n
core=[]
for sup in range(2,n+1,2):
    for pos in combinations(range(n),sup):
        for signs in product([1,-1],repeat=sup):
            if sum(signs)!=0: continue
            d=[0]*n
            for x,s in zip(pos,signs): d[x]=s
            if dark_exact(d,1) and dark_exact(d,2): core.append(tuple(d))
core=sorted(set(core))
print("EXACT char-0 dark (rows 0,1,2), n=16:",len(core))
from collections import Counter
print("periods:",Counter(period(list(d),n) for d in core))
print("supports:",Counter(sum(1 for x in d if x) for d in core))
nb=[d for d in core if period(list(d),n)==n]
print("non-block members:",len(nb))

from fractions import Fraction
def rankQ(rows,m):
    M=[[Fraction(x) for x in r] for r in rows]; rk=0
    for c in range(m):
        piv=None
        for i in range(rk,len(M)):
            if M[i][c]!=0: piv=i;break
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]
        inv=M[rk][c]; M[rk]=[x/inv for x in M[rk]]
        for i in range(len(M)):
            if i!=rk and M[i][c]!=0:
                f=M[i][c]; M[i]=[M[i][j]-f*M[rk][j] for j in range(m)]
        rk+=1
    return rk
s8=[d for d in core if sum(1 for x in d if x)==8]
s16=[d for d in core if sum(1 for x in d if x)==16]
print()
print("rank(support-8 twelve) =",rankQ(s8,16))
print("rank(support-16 six)   =",rankQ(s16,16))
print("rank(all eighteen)     =",rankQ(core,16))
print()
print("=> the 6 full-support words add NO rank: they lie in the span of the 12.")
print("=> and being char-0 dark they are in the code at EVERY admissible p,")
print("   so they are CORE, not accidental.")
