import itertools
from collections import Counter

def is_prime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o

u=16; m=8; m2=4
for p in [97,353,881]:
    if not is_prime(p) or (p-1)%u: continue
    om=next(c for c in range(2,p) if order(c,p)==u)
    omp=(om*om)%p; lam=(-om)%p
    pw2=[pow(omp,j,p) for j in range(m2)]
    r=Counter()
    for w in itertools.product((-1,0,1),repeat=m2):
        r[sum(a*b for a,b in zip(w,pw2))%p]+=1
    def rho(l): return sum(r[(l*c)%p]*r[c] for c in r if c!=0)
    rhos={l:rho(l) for l in range(1,p)}
    total=sum(rhos.values()); mean=total/(p-1)
    # group by multiplicative order
    byord={}
    for l,v in rhos.items():
        byord.setdefault(order(l,p),[]).append(v)
    print(f"p={p}  omega={om}  lambda=-omega={lam} (ord {order(lam,p)})   mean rho={mean:.1f}   rho(1)={rhos[1]} (PSD peak)")
    print(f"   rho(-omega)={rhos[lam]}   global max={max(rhos.values())} at l with ord={order(max(rhos,key=rhos.get),p)}")
    rank=sum(1 for v in rhos.values() if v>rhos[lam])
    print(f"   rank of rho(-omega) among all {p-1} twists: {rank} values strictly larger")
    hi=sorted(byord)
    line="   by order: " + "  ".join(f"d={d}:max={max(byord[d])},mu={sum(byord[d])/len(byord[d]):.0f}" for d in hi if d<=16 or max(byord[d])>2*mean)
    print(line)
    print()

# invariance checks: A invariant under mult by omega' (mu_{u/2}); B = A ^ lambda A invariant under mult by lambda
import itertools as it
print("INVARIANCE CHECKS")
for p in [97,353,881]:
    om=next(c for c in range(2,p) if order(c,p)==16)
    omp=(om*om)%p; lam=(-om)%p
    pw2=[pow(omp,j,p) for j in range(4)]
    A=set()
    for w in it.product((-1,0,1),repeat=4):
        c=sum(a*b for a,b in zip(w,pw2))%p
        if c: A.add(c)
    invA = all((omp*a)%p in A for a in A)
    B={a for a in A if (lam*a)%p in A}
    invB = all((lam*b)%p in B for b in B)
    print(f"  p={p}: A mu8-invariant: {invA}   |B|={len(B)}  B lambda-invariant (mu16-orbits): {invB}  |B|/16={len(B)/16}")
