# Identity checks for §167: (1) forced <=> prod_{x in c} mu(x) on the mu-curve, with parameter -y ; (2) hubs: q | B_F <=> Prod_F mu = (1,1);
# (3) F\x and F+x' forced for a 5-hub; (4) certificate = class of the odd part mod K.  Over F_p, conductor 32 (labels mu_16).
import random, itertools, sympy
p=sympy.nextprime(random.randrange(2**40,2**41))
while (p-1)%32: p=sympy.nextprime(p)
g=pow(random.randrange(2,p-1),(p-1)//32,p)
while pow(g,16,p)==1: g=pow(random.randrange(2,p-1),(p-1)//32,p)
mu32=[pow(g,a,p) for a in range(32)]; inv=lambda x: pow(x,p-2,p)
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
def pmod(f,q):  # remainder mod monic q
    f=f[:]; 
    while len(f)>=len(q):
        c=f[-1]
        if c:
            for i in range(len(q)): f[len(f)-len(q)+i]=(f[len(f)-len(q)+i]-c*q[i])%p
        f.pop()
    return f
# pick s, s' random; q(Y) = (Y - s^2)(Y - s'^2)
s=random.randrange(2,p); s2=random.randrange(2,p)
z1=s*s%p; z2=s2*s2%p; q=pmul([(-z1)%p,1],[(-z2)%p,1])
def mu(x): return ((x+s)*inv((x-s)%p)%p, (x+s2)*inv((x-s2)%p)%p)
def forced_direct(c):
    C=loc([mu32[a] for a in c]); A=C[0::2]; B=C[1::2]
    Am=pmod(A,q); Bm=pmod(B,q); Am=Am+[0]*(2-len(Am)); Bm=Bm+[0]*(2-len(Bm))
    return (Am[0]*Bm[1]-Am[1]*Bm[0])%p==0
def on_curve(P):
    # P=(u,v) on Gamma = {(mu_s(y), mu_s'(y))}: y = mu_s^{-1}(u) = s(u+1)/(u-1), check mu_s'(y)=v
    u,v=P
    if u==1: return v==1
    y=s*(u+1)%p*inv((u-1)%p)%p
    return (y+s2)*inv((y-s2)%p)%p==v
mism=0; tot=0
twists=[c for c in itertools.combinations(range(32),4) if all((a+16)%32 not in c for a in c)]
for c in twists[:5000]:
    prod=(1,1)
    for a in c:
        m=mu(mu32[a]); prod=(prod[0]*m[0]%p, prod[1]*m[1]%p)
    tot+=1; mism+=(forced_direct(c)!=on_curve(prod))
print("(1) forced <=> mu-product on curve: %d twists, mismatches %d"%(tot,mism))
# (2),(3): five-hub: pick F, set q=B_F, check Prod_F mu = (1,1) with s,s' roots of B_F(X^2)... need sqrt of roots: instead check q|B_F and forced sub-twists/supersets via forced_direct with q=B_F
F=[0,1,2,5,9]; CF=loc([mu32[a] for a in F]); BF=CF[1::2]; BF=[x*inv(BF[-1])%p for x in BF]
q=BF
def forced_q(c,q):
    C=loc([mu32[a] for a in c]); A=C[0::2]; B=C[1::2]
    Am=pmod(A,q); Bm=pmod(B,q); Am=Am+[0]*(2-len(Am)); Bm=Bm+[0]*(2-len(Bm))
    return (Am[0]*Bm[1]-Am[1]*Bm[0])%p==0
subs=[tuple(sorted(set(F)-{x})) for x in F]
sups=[tuple(sorted(F+[x])) for x in range(32) if x not in F and (x+16)%32 not in F]
print("(3) five-hub q=B_F: sub-twists forced %d/5 ; one-point supersets forced %d/%d ; random 4-twists forced %d/2000"%(sum(forced_q(c,q) for c in subs),sum(forced_q(c,q) for c in sups),len(sups),sum(forced_q(c,q) for c in random.sample(twists,2000))))
# (4) certificate = class of odd part mod K: for K = q F[Y], certificate ratio = [O_T mod q] projectively; check on pierced (S,c) that psi kills O_T iff psi kills the class
# pencil functionals phi_i(f) = coefficient i of (f mod q)
m=6
Ss=[S for S in itertools.combinations(range(16),m)]
random.shuffle(Ss); bad=0; cnt=0
for S in Ss[:40]:
    W=loc([mu32[2*a] for a in S])
    for c in subs:
        if set(pow(mu32[a],2,p) for a in c)&set(mu32[2*a] for a in S): continue
        C=loc([mu32[a] for a in c]); A=C[0::2]; B=C[1::2]
        E=pmul(W,A); O=pmul(W,B); Em=pmod(E,q)+[0]; Om=pmod(O,q)+[0]; Em=Em[:2]; Om=Om[:2]
        # pierced iff Em || Om ; certificate = ratio Om[1]/Om[0]; the psi = (Om[1], -Om[0]) kills O and E
        det=(Em[0]*Om[1]-Em[1]*Om[0])%p; cnt+=1
        if det!=0: bad+=1
print("(4) five-hub sub-twists: pierced pairs %d/%d (E_T parallel to O_T mod q)"%(cnt-bad,cnt))
