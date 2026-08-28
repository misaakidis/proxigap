# R644 -- THE TOWER KILL THEOREM: one W2 certificate kills the delta-odd sporadic family
#         at EVERY conductor.
#
#  Reduction [P]: for the pair-sibling member S = 2A u (2B+1), B = {0,delta}, the exact
#  char-0 component split gives E := e3(S) = C0(x^2) + x C1(x^2) with
#      C0 = e3(A) + z^{delta+1} e1(A)   (the W2-defect of (P1)),
#      C1 = (1 + z^delta) e2(A)          (the W2-defect of (P2)),
#  both = 0 mod 2, so E/2 = V(x^2) + x W(x^2), V = C0/2, W = C1/2 (intrinsic mod 2), and
#      digit0(E/2) = eps(V) + eps(W).
#  With |S| = 2 mod 4 and both classes even, im Phi <= (w^2) (R638 [P]), so
#      digit0(E/2) = 1  =>  KILLED.
#
#  THE THEOREM [P + base constant]:
#   (K1) eps(W) = eps(1+z^delta) * eps(e2(A)/2) = 0            -- one line, unconditional.
#   (K2) A = 2Y+1 exactly: e_j(A) = z^j iota(e_j(Y)), hence C0 = z^3 iota(Delta_Y) with
#        Delta_Y := e3(Y) + y^c e1(Y) (the eigenset's own W2-defect), so
#        eps(V) = eps(Delta_Y / 2); and under pure parity lifts Y' = 2Z(+1) and translations,
#        Delta_{Y'} = monomial * iota(Delta_Z): eps(Delta/2) is a TOWER INVARIANT.
#   (K3) Base constant: eps(Delta/2) = 1 at the conductor-16 assembly (machine constant).
#  Hence digit0(E/2) = 1 for every member of the norm-born tower at every conductor: the
#  delta-odd sporadic family is killed mod 4 UNIFORMLY.  (Verified here at h = 64, 128.)
#
#  Run: python3 r644_towerkill.py [y_hits.txt]
from itertools import combinations
import sys, os

def ej4(S,j,m):
    c=[0]*m
    for T in combinations(S,j):
        e=sum(T)%(2*m)
        if e<m: c[e]=(c[e]+1)%4
        else: c[e-m]=(c[e-m]-1)%4
    return c
def zmul(c,k,m):
    k%=2*m
    o=[0]*m
    for i,v in enumerate(c):
        e=(i+k)%(2*m)
        if e<m: o[e]=(o[e]+v)%4
        else: o[e-m]=(o[e-m]-v)%4
    return o
def vadd(a,b): return [(x+y)%4 for x,y in zip(a,b)]
def iota(c,m2):
    # embed conductor m -> 2m:  y -> z^2 (exact ring hom)
    o=[0]*m2
    for i,v in enumerate(c): o[2*i]=v
    return o
def epshalf(c):
    assert all(v%2==0 for v in c)
    return sum(v//2 for v in c)%2

def Delta(Y,c,m):
    return vadd(ej4(Y,3,m), zmul(ej4(Y,1,m),c,m))

def rot(a,k,H):
    k%=H
    return ((a<<k)|(a>>(H-k)))&((1<<H)-1) if k else a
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
def sup(f,H): return [s for s in range(H) if (f>>s)&1]
def killed(S,h):
    f=indm(S,h); e2=e2m(S,h); c=ej4(S,3,h)
    tgt=0
    for r,x in enumerate(c):
        if (x//2)%2: tgt^=1<<r
    basis=[]
    for s in S:
        r=rot(e2,s,h)^rot(f,2*s,h)^(1<<((3*s)%h))
        for b in basis: r=min(r,r^b)
        if r: basis.append(r); basis.sort(reverse=True)
    t=tgt
    for b in basis: t=min(t,t^b)
    return t!=0

# C0 = z^3 iota(Delta_Y) with Delta_Y at twist c (e3(Y) = y^c e1(Y))

# (K2) transport laws.  Pure lifts: representatives stay in range -- EXACT monomial laws.
Y0=[1,3,4,5,6,7,9,10,11,12,13,15]; c0=0; m0=16
D0=Delta(Y0,c0,m0)
Y1=[(2*y+1)%32 for y in Y0]; c1=(2*c0+2)%32
assert Delta(Y1,c1,32)==zmul(iota(D0,32),3,32)      # odd lift:  Delta -> z^3 iota(Delta)
Y1e=[(2*y)%32 for y in Y0]
assert Delta(Y1e,(2*c0)%32,32)==iota(D0,32)          # even lift: Delta -> iota(Delta)
print("(K2a) pure-lift transport (odd = z^3 iota, even = iota): EXACT")
# Translation WRAPS: set-translation = z-multiplication on the SIGNED configuration plus a
# sign flip at the wrapped element; covariance Delta(z*config) = z^3 Delta(config) is exact
# on signed configs, and the flip changes eps(Delta/2) by C(|Y|-1,2)+1 = 0 for |Y| = 0 mod 4
# [P: C(4k-1,2) = (4k-1)(2k-1) odd].  Witness: eps(Delta/2) = 1 on ALL translates:
for t in range(16):
    Yt=[(y+t)%16 for y in Y0]
    d3=None
    # find its mod-2 twist
    from_mask=0
    for y in Yt: from_mask^=1<<y
    e3m2=0
    for T in combinations(Yt,3): e3m2^=1<<(sum(T)%16)
    ct=[cc for cc in range(16) if e3m2==rot(from_mask,cc,16)]
    assert len(ct)==1 and epshalf(Delta(Yt,ct[0],m0))==1, (t,ct)
print("(K2b) translation invariance of the certificate: eps(Delta/2) = 1 on all 16 translates")
print("(K3) base constant eps(Delta/2) =", epshalf(D0))

# assemble members and confirm the theorem's conclusion at h = 64 and (if available) 128
def member2(Y,c,mY):
    m=2*mY; h=4*mY; delta=(2*c+1)%m
    A=[(2*y+1)%m for y in Y]
    S=sorted([2*a for a in A]+[1,(2*delta+1)%h])
    C0=vadd(ej4(A,3,m), zmul(ej4(A,1,m),delta+1,m))
    assert C0==zmul(iota(Delta(Y,c,mY),m),3,m)   # C0 = z^3 iota(Delta_Y)
    C1=vadd(ej4(A,2,m), zmul(ej4(A,2,m),delta,m))
    return epshalf(C0), epshalf(C1), killed(S,h)

mY=16; n=ok=0
for f in range(1,(1<<mY)-1):
    S=sup(f,mY)
    if e2m(S,mY)==0:
        d3=e3m(S,mY)
        for c in range(mY):
            if d3==rot(f,c,mY):
                eV,eW,k=member2(S,c,mY)
                n+=1; ok+= (eV==1 and eW==0 and k)
print(f"h=64: members {n}, with (eps V, eps W) = (1,0) and killed: {ok}")
path=sys.argv[1] if len(sys.argv)>1 else 'y_hits.txt'
if os.path.exists(path):
    n=ok=0
    for line in open(path):
        cc,ff=line.split(); cc=int(cc); ff=int(ff,16)
        eV,eW,k=member2(sup(ff,32),cc,32)
        n+=1; ok+=(eV==1 and eW==0 and k)
    print(f"h=128: members {n}, with (eps V, eps W) = (1,0) and killed: {ok}")
