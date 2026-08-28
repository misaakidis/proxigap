# R640 -- THE COUSIN SYSTEM (depth 2 of the decorated tower) and the branch calculus.
#
#  (1) [P, verified] LEVEL-k DIGEST FORMULA: splitting U <= mu_n by exponent class mod 2^k
#      into blocks U_i at conductor n/2^k,
#          e3(U) = sum over multisets M = {i,j,l} in Z/2^k of  d_M * zeta^{i+j+l},
#      d_M = e3(U_i) [i=j=l], e2(U_i)e1(U_l) [i=j!=l], e1e1e1 [distinct].
#      The depth-k system = the 2^k components over Z[zeta_{n/2^k}]: the top equation with
#      points replaced by digest blocks.  k=1 is R639's sibling system; k = kappa is the raw
#      ternary-coordinate problem: depth is a dial between algebra and combinatorics.
#  (2) [P, verified] MOD-2 DEPTH-2 (the cousin system): with grandchildren P,Q,R,T of S
#      (classes 0,2,1,3 mod 4), p = f_P etc., V = e2(P)+y*e2(Q), W = e2(R)+y*e2(T), in
#      F2[y]/(y^{m/2}+1):   e3(S) = 0  <=>
#        (Eev)  e3(P) + y[p*e2(Q) + p*rt + q*W] = 0
#        (Eod)  q*e2(P) + y*e3(Q) + p*W + y*q*rt = 0
#        (Oev)  y*t*e2(R) + y^2*e3(T) + r*V + y*t*pq = 0
#        (Ood)  e3(R) + y*r*e2(T) + r*pq + t*V = 0
#      Each grandchild's e3 is bilinear in ALL FOUR subtrees' digests (cousin coupling).
#  (3) [P, verified on census] BRANCH CALCULUS:
#      (0,2)-branch (R empty):  t*V = 0  and  y*e3(T) = t*p*q  -- factorizations: rung-2
#      transparency returns on degenerate branches; products in the chain ring = valuation
#      demands (v(t)+v(V) >= m/2 etc.).
#      (1,1)-branch (R,T singletons y^{r0}, y^{t0}):  V*(1 + y^{2(t0-r0)+1}) = 0, so
#      v(V) >= m/2 - 1 (socle pin) and v(p)+v(q) >= m/2 - 1; and (P,Q) satisfy the SIBLING
#      system with monomial-shifted carries:
#          e3(P) = y*p*(e2(Q) + y^{r0+t0}),   y*e3(Q) = q*(e2(P) + y^{1+r0+t0})
#      -- the universal equation's lambda-Z decoration, derived.
#
#  Run: python3 r640_cousins.py [census_hits.txt]
from itertools import combinations
import random, sys, os

# ---------- exact char-0 rings Z[z]/(z^M+1) ----------
def pmul(a,b,M):
    o=[0]*M
    for i,u in enumerate(a):
        if u:
            for j,v in enumerate(b):
                if v:
                    k=i+j
                    if k<M: o[k]+=u*v
                    else: o[k-M]-=u*v
    return o
def padd(*xs):
    M=len(xs[0]); o=[0]*M
    for x in xs:
        for i in range(M): o[i]+=x[i]
    return o
def mono(k,s,M):
    o=[0]*M; k%=2*M
    if k<M: o[k]+=s
    else: o[k-M]-=s
    return o
def ej(points,j,M):
    o=[0]*M
    for T in combinations(range(len(points)),j):
        k=sum(points[t][0] for t in T); s=1
        for t in T: s*=points[t][1]
        o=padd(o,mono(k,s,M))
    return o
def embed(g,step,M):
    # Z[w]/(w^{M/step}+1) -> Z[z]/(z^M+1), w -> z^step
    o=[0]*M
    for i,u in enumerate(g):
        if u: o=padd(o,mono(step*i,u,M))
    return o

random.seed(11)
h=16
for k in (1,2):
    cls=1<<k; sub=h//cls
    for trial in range(200):
        S=random.sample(range(h),random.randint(3,10))
        U=[(s,random.choice([1,-1])) for s in S]
        blocks={i:[((s-i)//cls,e) for s,e in U if s%cls==i] for i in range(cls)}
        tot=[0]*h
        for Mset in combinations(list(range(cls))*3,3):
            pass
        # enumerate multisets {i,j,l}
        seen=set()
        for i in range(cls):
            for j in range(i,cls):
                for l in range(j,cls):
                    if (i,j,l) in seen: continue
                    seen.add((i,j,l))
                    if i==j==l: d=ej(blocks[i],3,sub)
                    elif i==j: d=pmul(ej(blocks[i],2,sub),ej(blocks[l],1,sub),sub)
                    elif j==l: d=pmul(ej(blocks[j],2,sub),ej(blocks[i],1,sub),sub)
                    else: d=pmul(pmul(ej(blocks[i],1,sub),ej(blocks[j],1,sub),sub),ej(blocks[l],1,sub),sub)
                    tot=padd(tot,pmul(embed(d,cls,h),mono(i+j+l,1,h),h))
        assert tot==ej(U,3,h),(k,U)
print("(1) level-k digest formula exact, k=1,2: 200/200 each")

# ---------- mod-2 cousin system ----------
def rot(a,s,H):
    s%=H
    return ((a<<s)|(a>>(H-s)))&((1<<H)-1) if s else a
def mul2(a,b,H):
    o=0
    for i in range(H):
        if (a>>i)&1: o^=rot(b,i,H)
    return o
def e2m(S,H):
    e=0
    for x,y in combinations(S,2): e^=1<<((x+y)%H)
    return e
def e3m(S,H):
    e=0
    for T in combinations(S,3): e^=1<<(sum(T)%H)
    return e
def indm(S,H):
    f=0
    for s in S: f^=1<<s
    return f
def val(mask,H):
    if mask==0: return H
    return min(kk for kk in range(H) if sum(1 for s in range(H) if (mask>>s)&1 and (s&kk)==kk)%2)

def cousin_eqs(S,h):
    # S <= Z/h; grandchildren at h/4; classes 0,2,1,3 -> P,Q,R,T
    g=h//4
    P=[s//4 for s in S if s%4==0]; Q=[(s-2)//4 for s in S if s%4==2]
    R=[(s-1)//4 for s in S if s%4==1]; T=[(s-3)//4 for s in S if s%4==3]
    p,q,r,t=(indm(X,g) for X in (P,Q,R,T))
    e2P,e2Q,e2R,e2T=(e2m(X,g) for X in (P,Q,R,T))
    e3P,e3Q,e3R,e3T=(e3m(X,g) for X in (P,Q,R,T))
    y=lambda a,k=1: rot(a,k,g)
    V=e2P^y(e2Q); W=e2R^y(e2T)
    rt=mul2(r,t,g); pq=mul2(p,q,g)
    Eev=e3P ^ y(mul2(p,e2Q,g)^mul2(p,rt,g)^mul2(q,W,g))
    Eod=mul2(q,e2P,g) ^ y(e3Q) ^ mul2(p,W,g) ^ y(mul2(q,rt,g))
    Oev=y(mul2(t,e2R,g)) ^ y(e3T,2) ^ mul2(r,V,g) ^ y(mul2(t,pq,g))
    Ood=e3R ^ y(mul2(r,e2T,g)) ^ mul2(r,pq,g) ^ mul2(t,V,g)
    return (Eev,Eod,Oev,Ood),(p,q,r,t,V,W,e2P,e2Q,e2T,e3P,e3Q,e3T,P,Q,R,T)

h=16
for mask in range(1<<h):
    S=[s for s in range(h) if (mask>>s)&1]
    eqs,_=cousin_eqs(S,h)
    assert (e3m(S,h)==0)==(eqs==(0,0,0,0)),(S,)
print("(2) cousin system <=> collision: exhaustive at h=16 (2^16)")
random.seed(3)
for _ in range(300):
    S=sorted(random.sample(range(32),random.randint(0,20)))
    eqs,_=cousin_eqs(S,32)
    assert (e3m(S,32)==0)==(eqs==(0,0,0,0))
print("    ... and 300 random at h=32")

# ---------- branch laws on the census ----------
path=sys.argv[1] if len(sys.argv)>1 else 'census_hits.txt'
if not os.path.exists(path):
    print(f"[skip census branch checks: no {path}]"); sys.exit(0)
coll=[]
for line in open(path):
    hh,f,e=line.split()
    if int(hh)==32 and int(e,16)==0 and bin(int(f,16)).count('1')>=3: coll.append(int(f,16))
g=8  # grandchild conductor at h=32
n11=n02=0; ok11=ok02=0
for fm in coll:
    S=[s for s in range(32) if (fm>>s)&1]
    m=16; full=(1<<m)-1
    am=indm([s//2 for s in S if s%2==0],m); bm=indm([(s-1)//2 for s in S if s%2==1],m)
    if am in (0,full) or bm in (0,full): continue
    B=[s for s in range(m) if (bm>>s)&1]
    if len(B)!=2: continue
    eqs,(p,q,r,t,V,W,e2P,e2Q,e2T,e3P,e3Q,e3T,P,Q,R,T)=cousin_eqs(S,32)
    assert eqs==(0,0,0,0)
    if len(R)==1 and len(T)==1:
        n11+=1
        r0,t0=R[0],T[0]
        pin = mul2(V, 1^rot(1,(2*(t0-r0)+1)%g,g), g)==0
        socle = val(V,g)>=g-1 and val(p,g)+val(q,g)>=g-1
        dec1 = e3P == rot(mul2(p, e2Q^rot(1,(r0+t0)%g,g), g),1,g)
        dec2 = rot(e3Q,1,g) == mul2(q, e2P^rot(1,(1+r0+t0)%g,g), g)
        if pin and socle and dec1 and dec2: ok11+=1
    if len(R)==0 and len(T)==2:
        n02+=1
        law1 = mul2(t,V,g)==0
        law2 = rot(e3T,1,g)==mul2(mul2(t,p,g),q,g)
        if law1 and law2: ok02+=1
print(f"(3) (1,1)-branch [socle pin + shifted-carry sibling system]: {ok11}/{n11}")
print(f"    (0,2)-branch [t*V = 0 and y*e3(T) = t*p*q]:            {ok02}/{n02}")
