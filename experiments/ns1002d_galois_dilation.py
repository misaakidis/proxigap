"""Exact check in Q(zeta_n): for disjoint M-blocks with distinct products, the Galois
   dilation sigma_a sends the pencil (Fh, Gstar) to the pencil of the dilated blocks and
       rho_a(x^a) = rho(x)^a   for every x in the blocks,
   where rho = (-1)^{M+1} Fh/Gstar and rho_a = (-1)^{M+1} X^s G_a / G_a^*."""
import sys, itertools, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from ns1002b_tiling_search import Cyc, poly_from_roots
from fractions import Fraction

def sigma(c, el):
    """apply sigma_a: zeta^k -> zeta^{ak} on an element of Q(zeta_n) in basis 1..zeta^{h-1}"""
    n=el.n; h=n//2
    out=Cyc.zero(n)
    for i,v in enumerate(el.c):
        if v==0: continue
        out=out+Cyc.mono((c*i)%n, n, 1).scal(v)
    return out

def sigpoly(c,P): return [sigma(c,x) for x in P]
def peval(P,x):
    r=Cyc.zero(x.n)
    for co in P: r=r*x+co
    return r
def cpow(x,k):
    r=Cyc.mono(0,x.n)
    for _ in range(k): r=r*x
    return r

random.seed(3)
for n,M in [(16,2),(16,4),(32,4),(32,2)]:
    sgn=(-1)**M; eps=(-1)**(M+1)
    trials=0
    while trials<6:
        pts=list(range(n)); random.shuffle(pts)
        B1=sorted(pts[:M]); B2=sorted(pts[M:2*M])
        w1=sum(B1)%n; w2=sum(B2)%n
        if w1==w2: continue
        trials+=1
        V1=poly_from_roots(B1,n); V2=poly_from_roots(B2,n)
        dd=(Cyc.mono(w1,n)-Cyc.mono(w2,n)).inv()
        Gs=[(a-b)*dd for a,b in zip(V1,V2)]
        if sgn<0: Gs=[-e for e in Gs]
        Fh=[a-(Cyc.mono(w1,n)*e).scal(sgn) for a,e in zip(V1,Gs)]
        for a in [3,5,7,9,11,13,15]:
            if a% 2==0: continue
            Fa=sigpoly(a,Fh); Ga=sigpoly(a,Gs)
            # dilated blocks must be the fibres of the dilated pencil
            for B,w in ((B1,w1),(B2,w2)):
                Ba=[(a*b)%n for b in B]; wa=(a*w)%n
                Va=poly_from_roots(sorted(Ba),n)
                pred=[f+(Cyc.mono(wa,n)*g).scal(sgn) for f,g in zip(Fa,Ga)]
                assert all((p-q).is_zero() for p,q in zip(Va,pred)), (n,M,a,"sigma_a(pencil) != pencil of dilated blocks")
                for x in B:
                    zx=Cyc.mono(x,n); zxa=Cyc.mono((a*x)%n,n)
                    # rho(x) = eps*Fh(x)/Gs(x) ; rho_a(x^a) = eps*Fa(x^a)/Ga(x^a)
                    rho  = (peval(Fh,zx)*peval(Gs,zx).inv()).scal(eps)
                    rhoa = (peval(Fa,zxa)*peval(Ga,zxa).inv()).scal(eps)
                    assert (rhoa - cpow(rho,a)).is_zero(), (n,M,a,x,"rho_a(x^a) != rho(x)^a")
    print(f"  n={n:3d} M={M}: sigma_a-equivariance and rho_a(x^a)=rho(x)^a verified for a=3,5,...,15 on 6 random block pairs")
print("Galois dilation lemma PASS (exact in Q(zeta_n))")
