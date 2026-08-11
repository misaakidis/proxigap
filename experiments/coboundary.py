import math, itertools
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o
u=16;m=8
def S(a,p): return math.sin(math.pi*(a%p)/p)

for p in [97,353,881,2113]:
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    def P(c): 
        r=1.0
        for j in range(m): r*=S(c*pw[j],p)
        return r
    def sig(c):
        r=1.0
        for j in range(m): r*=1+2*math.cos(2*math.pi*((c*pw[j])%p)/p)
        return r
    def D(c): return sum((3*((c*pw[j])%p))//p for j in range(m))
    # (1) P well-defined on cosets
    wd=all(abs(P(c)-P((c*om)%p))<1e-12*max(1e-30,P(c)) for c in range(1,min(p,60)))
    # (2) |sigma_c| = P(3c)/P(c)   (3) sign = (-1)^D(c)
    cob=True; sgn=True
    for c in range(1,p):
        s=sig(c); pred=P((3*c)%p)/P(c)
        if abs(abs(s)-pred)>1e-8*max(1,pred): cob=False
        if (s<0)!=(D(c)%2==1): sgn=False
    # (4) prod over cosets of P^2 = p/2^{p-1}
    seen=set(); pr=0.0
    for t in range(1,p):
        if t in seen: continue
        seen|={(t*pow(om,k,p))%p for k in range(u)}
        pr+=2*math.log(P(t))
    lhs=pr; rhs=math.log(p)-(p-1)*math.log(2)
    print(f"p={p:>5}: P coset-welldefined={wd}  |sigma_c|=P(3c)/P(c) all c={cob}  sign=(-1)^sum floor(3a/p)={sgn}  prod P^2 = p/2^(p-1): {abs(lhs-rhs)<1e-6}")

# (5) second moment = weighted quinary count  =>  moments ARE the alphabet ladder
w={-2:1,-1:2,0:3,1:2,2:1}
print()
for p in [97,353]:
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    seen=set(); T2=0.0
    for t in range(1,p):
        if t in seen: continue
        seen|={(t*pow(om,k,p))%p for k in range(u)}
        r=1.0
        for j in range(m): r*=1+2*math.cos(2*math.pi*((t*pw[j])%p)/p)
        T2+=r*r
    W=0
    for k in itertools.product((-2,-1,0,1,2),repeat=m):
        if sum(ki*a for ki,a in zip(k,pw))%p==0:
            pr=1
            for ki in k: pr*=w[ki]
            W+=pr
    print(f"p={p}: 9^m + u*Tr(eta^2) = {9**m+u*T2:.1f}   p*W = {p*W}   match={abs(9**m+u*T2-p*W)<1e-3}  (W={W}, quinary-weighted accident count)")
