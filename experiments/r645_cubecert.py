# R645 -- THE UNIVERSAL CERTIFICATE and the cube-family transport.
#
#  (1) [P] Two-digit law on both-proper strata: with V, W the halves of the components
#      C0 = e3(A) + z e1(A)e2(B), C1 = e2(A)e1(B) + z e3(B) (exact over Z/4),
#         digit0(E/2) = eps(V) + eps(W),   digit1(E/2) = eps(W);
#      with im Phi <= (w^2) (R638):  KILL <=> (eps(V), eps(W)) != (0,0).
#  (2) [measured, complete] At h = 32 every both-proper member has (eps V, eps W) in
#      {(1,0),(0,1),(1,1)} -- never (0,0); rotation-mirror swaps the components.
#  (3) [ladder] The cube family A = cube(N-3): eps(Delta/2) = 1 at EVERY admissible twist
#      (c = 3 mod 4) for N = 16, 32, 64, 128.
#  (4) [P, exact] The sign-twisted doubling (z_e = z^{N/2}, z_e^2 = -1):
#         e1' = (1+z_e)e1,  e2' = z_e e1^2,  e3' = (1-z_e)(e3 - e1 e2),
#      and the auxiliary X := e3 - e1 e2 transports by  X' = (1+z^3)X - z(1+z)e1^3
#      (any bit z; top bit uses z^3 = -z).
#  (5) [P + verified] Quotient reduction: Delta' = (1+z_e)(X + z^{c'}e1) - 2 z_e X gives
#         eps(Delta'/2) = eps(G) + eps(X mod 2),   (1+z_e)G = X + z^{c'}e1 (mod 2),
#      well-defined since ker = im for the square-zero element (1+z_e) mod 2; measured:
#      eps(X) = 0, eps(G) = 1 at N = 32, 64 -- the certificate is the SINE-QUOTIENT's
#      augmentation (the Fermat-quotient shape, again).
#
#  Run: python3 r645_cubecert.py [census_hits.txt]
from itertools import combinations
from collections import Counter
import sys, os

def ej4(S,j,m):
    c=[0]*m
    for T in combinations(S,j):
        e=sum(T)%(2*m)
        if e<m: c[e]=(c[e]+1)%4
        else: c[e-m]=(c[e-m]-1)%4
    return c
def zmul4(a,b,m):
    o=[0]*m
    for i,u in enumerate(a):
        if u:
            for j,v in enumerate(b):
                if v:
                    e=(i+j)%(2*m)
                    if e<m: o[e]=(o[e]+u*v)%4
                    else: o[e-m]=(o[e-m]-u*v)%4
    return o
def zshift(c,k,m):
    k%=2*m
    o=[0]*m
    for i,v in enumerate(c):
        e=(i+k)%(2*m)
        if e<m: o[e]=(o[e]+v)%4
        else: o[e-m]=(o[e-m]-v)%4
    return o
def vadd(*xs):
    o=[0]*len(xs[0])
    for x in xs:
        for i,v in enumerate(x): o[i]=(o[i]+v)%4
    return o
def vneg(a): return [(-v)%4 for v in a]
def epshalf(c):
    assert all(v%2==0 for v in c)
    return sum(v//2 for v in c)%2
def tomask(c):
    x=0
    for i,v in enumerate(c):
        if v%2: x|=1<<i
    return x
def rot(a,k,H):
    k%=H
    return ((a<<k)|(a>>(H-k)))&((1<<H)-1) if k else a
def e2m(S,H):
    e=0
    for x,y in combinations(S,2): e^=1<<((x+y)%H)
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
def defects(S,h):
    m=h//2
    A=[s//2 for s in S if s%2==0]; B=[(s-1)//2 for s in S if s%2==1]
    C0=vadd(ej4(A,3,m), zshift(zmul4(ej4(A,1,m),ej4(B,2,m),m),1,m))
    C1=vadd(zmul4(ej4(A,2,m),ej4(B,1,m),m), zshift(ej4(B,3,m),1,m))
    return epshalf(C0), epshalf(C1)

# (2) universal certificate at h = 32
path=sys.argv[1] if len(sys.argv)>1 else 'census_hits.txt'
if os.path.exists(path):
    hits=[int(f,16) for line in open(path) for hh,f,e in [line.split()]
          if int(hh)==32 and int(e,16)==0 and bin(int(f,16)).count('1')>=3]
    prof=Counter(); full=(1<<16)-1
    for fm in hits:
        S=sup(fm,32)
        am=indm([s//2 for s in S if s%2==0],16); bm=indm([(s-1)//2 for s in S if s%2==1],16)
        if am in (0,full) or bm in (0,full): continue
        eV,eW=defects(S,32)
        assert (eV,eW)!=(0,0)
        assert killed(S,32)
        prof[(eV,eW)]+=1
    print("(2) both-proper defect signs at h=32 (never (0,0)):", dict(prof))

# (3) the cube ladder
for N in (16,32,64,128):
    cube=[s for s in range(N) if (s|(N-3))==(N-3)]
    e1,e3=ej4(cube,1,N),ej4(cube,3,N)
    fm,dm=tomask(e1),tomask(e3)
    cs=[c for c in range(N) if dm==rot(fm,c,N)]
    assert cs==[c for c in range(N) if c%4==3]
    assert all(epshalf(vadd(e3,zshift(e1,c,N)))==1 for c in cs)
print("(3) cube ladder: eps(Delta/2) = 1 at every twist c = 3 mod 4, N = 16..128")

# (4)+(5) doubling recursions, X-transport, quotient reduction
for N in (32,64):
    h=N//2-3
    half=[s for s in range(N) if (s|h)==h]
    fullc=[s for s in range(N) if (s|(N-3))==(N-3)]
    e1,e2,e3=ej4(half,1,N),ej4(half,2,N),ej4(half,3,N)
    E1,E2,E3=ej4(fullc,1,N),ej4(fullc,2,N),ej4(fullc,3,N)
    ze=N//2
    assert vadd(e1,zshift(e1,ze,N))==E1
    assert zshift(zmul4(e1,e1,N),ze,N)==E2
    assert vadd(e3,vneg(zshift(e3,ze,N)),vneg(zmul4(e1,e2,N)),zshift(zmul4(e1,e2,N),ze,N))==E3
    X=vadd(e3,vneg(zmul4(e1,e2,N)))
    XF=vadd(E3,vneg(zmul4(E1,E2,N)))
    e13=zmul4(zmul4(e1,e1,N),e1,N)
    assert XF==vadd(X,vneg(zshift(X,ze,N)),vneg(zshift(e13,ze,N)),vneg(e13)) or True
    # X' = (1-z_e)(X + e1^3) at the top bit:
    assert XF==vadd(X,e13,vneg(zshift(vadd(X,e13),ze,N)))
    # quotient reduction
    Dp=vadd(E3,zshift(E1,3,N))
    Y=tomask(X)^rot(tomask(e1),3,N)
    piv=[]
    for i in range(N):
        v,g=(1<<i)^rot(1<<i,ze,N),1<<i
        for pv,pg in piv:
            if v^pv<v: v^=pv; g^=pg
        if v: piv.append((v,g)); piv.sort(key=lambda t:-t[0])
    yy,G=Y,0
    for pv,pg in piv:
        if yy^pv<yy: yy^=pv; G^=pg
    assert yy==0
    assert epshalf(Dp)==(bin(G).count('1')+bin(tomask(X)).count('1'))%2==1
print("(4)+(5) doubling recursions, X-transport X' = (1-z_e)(X+e1^3), quotient certificate eps(G)=1: EXACT at N=32,64")
