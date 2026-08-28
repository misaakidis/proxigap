# R628 SectionL -- THE CERTIFIER LAW (the value unification), verified on the whole habitat.
#
#   Member: S = Z/h \ (B \ P);  B = beta + 2^a Z (scale a);  P = {p,p'} inside ONE half-ball H of B;
#           Hbar = B \ H the complementary half-ball;  t = v2(p'-p) >= a+1.
#
#   THE LAW.  At dual scale 2^t the kernel classes of the digit-1 system are exactly the window
#             rho = 3 beta (mod 2^a)  [2^{t-a} classes], and the class rho = 3 beta + 2^a j has value
#                             val(j) = j + hb  (mod 2),        hb = the half-ball index,
#             so the CERTIFIERS are exactly the classes with
#                             rho = 3 x  (mod 2^{a+1}),  x in Hbar
#             -- THE TERNARY SHADOW OF THE HALF-BALL THE DEFECT AVOIDS.
#   Corollary (root): summing the window gives 2^{t-a-1} mod 2, so the ROOT certificate fires
#             exactly for t = a+1.
from itertools import combinations
from collections import Counter
import random

def rows(h,S):
    S=sorted(S); m=len(S)
    N=[0]*h; K=[0]*h; deg=[[0]*m for _ in range(h)]
    for T in combinations(range(m),3):
        cs=S[T[0]]+S[T[1]]+S[T[2]]; r=cs%h
        N[r]+=1; K[r]^=(cs//h)&1
        for i in T: deg[r][i]+=1
    assert all(v%2==0 for v in N)
    return [([d&1 for d in deg[r]],((N[r]//2)+K[r])&1) for r in range(h)]
def klass(h,rr,g,rho):
    vec=None; val=0
    for r in range(rho%g,h,g):
        col,c=rr[r]
        vec=col[:] if vec is None else [x^y for x,y in zip(vec,col)]
        val^=c
    return (not any(vec)),val

def members(h):
    out=[]; k=h.bit_length()-1
    for a in range(1,k):
        size=h>>a
        if size<4: continue
        for beta in range(1<<a):
            B=[beta+(i<<a) for i in range(size)]
            for hb in (0,1):
                H =[x for x in B if ((x>>a)&1)==hb]
                Hb=[x for x in B if ((x>>a)&1)!=hb]
                for P in combinations(H,2):
                    out.append((a,beta,hb,H,Hb,P,tuple(sorted(set(range(h))-(set(B)-set(P))))))
    return out

for h,cap in ((16,None),(32,None),(64,None),(128,80)):
    ms=members(h)
    if cap and len(ms)>cap:
        random.seed(11); ms=random.sample(ms,cap)
    okwin=okval=okcert=okroot=0
    for a,beta,hb,H,Hb,P,S in ms:
        p,pp=P; t=((pp-p)&-(pp-p)).bit_length()-1
        rr=rows(h,list(S)); g=1<<t
        kers=[rho for rho in range(g) if klass(h,rr,g,rho)[0]]
        win =[rho for rho in range(g) if (rho-3*beta)%(1<<a)==0]
        if sorted(kers)==sorted(win): okwin+=1
        vals={}
        good=True
        for j in range(1<<(t-a)):
            rho=(3*beta+(j<<a))%g
            k2,v=klass(h,rr,g,rho); vals[j]=v
            if not k2 or v!=((j+hb)&1): good=False
        okval+=good
        cert=set(rho for rho in range(g) if klass(h,rr,g,rho)==(True,1))
        pred=set(rho for rho in range(g) if any((rho-3*x)%(1<<(a+1))==0 for x in Hb)) & set(win)
        if cert==pred and cert: okcert+=1
        if klass(h,rr,1,0)==(True, 1 if t==a+1 else 0): okroot+=1
    n=len(ms)
    tag='' if cap is None else ' (sampled)'
    print(f"h={h:4d}, n={n}{tag}:  kernel=window {okwin}/{n};  val(j)=j+hb {okval}/{n};  "
          f"cert = 3*Hbar mod 2^(a+1) {okcert}/{n};  root fires iff t=a+1 {okroot}/{n}")

# degenerate class: B two-element, M = B; the law's boundary case
print("-- degenerate class (2-element ball): root certificate --")
for h in (16,32,64,128):
    ok=sum(1 for c in range(h//2)
           if klass(h,rows(h,sorted(set(range(h))-{c,c+h//2})),1,0)==(True,1))
    print(f"  h={h:4d}: {ok}/{h//2}")
