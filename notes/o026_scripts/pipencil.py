# The pi-pencil at small conductor: labels mu_N (N=16), polygon mu_2N, pair parts S of size m, 4-twists c in mu_2N pair-free with c^2 disjoint from S.
# pencil on F[Y]_{<= m+2}: phi1(f) = [Y^0]f + alpha [Y^{m+1}]f ; phi2(f) = f(y3) + beta f(y4), y3 in mu_N, y4 = alpha/pi0 (odd polygon point).
import itertools, random, sys, sympy
from collections import defaultdict
N=16; m=int(sys.argv[1]) if len(sys.argv)>1 else 6
p=sympy.nextprime(random.randrange(2**40,2**41))
while (p-1)%(2*N): p=sympy.nextprime(p)
g=pow(random.randrange(2,p-1),(p-1)//(2*N),p)
while pow(g,N,p)==1: g=pow(random.randrange(2,p-1),(p-1)//(2*N),p)
mu2N=[pow(g,a,p) for a in range(2*N)]; muN=[mu2N[2*a] for a in range(N)]
inv=lambda x: pow(x,p-2,p)
def pmul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%p
    return c
def loc(pts):
    f=[1]
    for x in pts: f=pmul(f,[(-x)%p,1])
    return f
def ev(f,y):
    r=0
    for c in reversed(f): r=(r*y+c)%p
    return r
D=m+2
alpha=mu2N[3]; pi0=muN[5]; y3=muN[2]; y4=alpha*inv(pi0)%p; beta=random.randrange(1,p)
assert y4 in mu2N and y4 not in muN
def coef(f,k): return f[k] if k<len(f) else 0
def phi1(f): return (coef(f,0)+alpha*coef(f,m+1))%p
def phi2(f): return (ev(f,y3)+beta*ev(f,y4))%p
twists=[c for c in itertools.combinations(range(2*N),4) if all((a+N)%(2*N) not in c for a in c)]
tw=[]
for c in twists:
    pts=[mu2N[a] for a in c]; C=loc(pts); A=C[0::2]; B=C[1::2]; labels=set(pow(x,2,p) for x in pts); tw.append((c,A,B,labels))
def census(Slist):
    certs=set(); pierced=0
    for S in Slist:
        W=loc([muN[a] for a in S]); Sl=set(muN[a] for a in S)
        for c,A,B,labels in tw:
            if labels & Sl: continue
            WA=pmul(W,A); WB=pmul(W,B)
            M=[[phi1(WA),phi2(WA)],[phi1(WB),phi2(WB)]]
            if (M[0][0]*M[1][1]-M[0][1]*M[1][0])%p==0:
                pierced+=1
                # certificate: psi = l1 phi1 + l2 phi2 killing WA (and WB): ratio l2/l1 = -phi1(WA)/phi2(WA) (or from WB)
                if M[0][1]: certs.add((-M[0][0]*inv(M[0][1]))%p)
                elif M[1][1]: certs.add((-M[1][0]*inv(M[1][1]))%p)
                else: certs.add('inf')
    return pierced,len(certs)
allS=[S for S in itertools.combinations(range(N),m)]
fam=[S for S in allS if 2 in S and (lambda pr: pr==pi0)(eval('*'.join(str(muN[a]) for a in S))%p)]
print("N=%d m=%d: sets with y3 in S and product pi0: %d (of C(15,%d)=%d)"%(N,m,len(fam),m-1,len([S for S in allS if 2 in S])))
pf,cf=census(fam); print("family: pierced pairs %d, distinct certificates %d"%(pf,cf))
# predicted: kappa=-y4 reflection twists compatible
kappa=(-y4)%p
pred=0
for S in fam:
    Sl=set(muN[a] for a in S)
    cnt=0
    for c,A,B,labels in tw:
        pts=[mu2N[a] for a in c]
        if labels & Sl: continue
        if all((kappa*inv(x))%p in pts for x in pts): cnt+=1
    pred+=cnt
print("predicted reflection twists (sets) compatible: %d -> classes %d"%(pred,pred//2))
others=[S for S in allS if S not in fam]; random.shuffle(others); others=others[:60]
po,co=census(others); print("60 random other sets: pierced pairs %d, distinct certs %d"%(po,co))
