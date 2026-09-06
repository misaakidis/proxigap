r"""NS1002 S21 fence: exhaustive search for tilings of mu_n by M-blocks with collinear locators.

Exact arithmetic in Q(zeta_n) (n a power of two), basis 1, z, ..., z^{n/2-1} with z^{n/2} = -1.
For every ordered pair of disjoint M-subsets (B1, B2) of mu_n with distinct products (B1 containing
1, by rotation), the pencil V = Fh + (-1)^M w Gs through their locators is formed and every point
of mu_n is assigned the unique w with V_w(x) = 0; the pair is kept iff every such w lies in mu_n
and the n/M fibres all have size M.  Output: the distinct tilings found and the value
s = ord_0 Fh for each.  Cosets are s = M.

Usage: python3 ns1002b_tiling_search.py n M
Results at head:  (8,2), (16,2), (16,4)  ->  exactly one tiling each, s = M (the cosets).
"""

import itertools, sys
from fractions import Fraction

def make(n):
    h = n//2
    def mul_mono(k):  # zeta^k -> (index, sign)
        k %= n
        if k >= h: return (k-h, -1)
        return (k, 1)
    return h, mul_mono

class Cyc:
    __slots__=('c','n','h')
    def __init__(self, c, n):
        self.c=c; self.n=n; self.h=n//2
    @staticmethod
    def zero(n): return Cyc([Fraction(0)]*(n//2), n)
    @staticmethod
    def mono(k, n, coef=1):
        h=n//2; k%=n; v=[Fraction(0)]*h
        if k>=h: v[k-h]=Fraction(-coef)
        else: v[k]=Fraction(coef)
        return Cyc(v,n)
    def __add__(a,b): return Cyc([x+y for x,y in zip(a.c,b.c)], a.n)
    def __sub__(a,b): return Cyc([x-y for x,y in zip(a.c,b.c)], a.n)
    def __neg__(a): return Cyc([-x for x in a.c], a.n)
    def __mul__(a,b):
        n=a.n; h=a.h
        out=[Fraction(0)]*h
        for i,x in enumerate(a.c):
            if x==0: continue
            for j,y in enumerate(b.c):
                if y==0: continue
                k=i+j
                if k>=h: out[k-h]-= x*y
                else: out[k]+= x*y
        return Cyc(out,n)
    def scal(a,f): return Cyc([x*f for x in a.c], a.n)
    def is_zero(a): return all(x==0 for x in a.c)
    def __eq__(a,b): return all(x==y for x,y in zip(a.c,b.c))
    def __hash__(a): return hash(tuple(a.c))
    def __repr__(a): return "Cyc"+str([str(x) for x in a.c])
    def inv(a):
        # invert in Q(zeta_n) by solving linear system: multiplication matrix
        n=a.n; h=a.h
        # build matrix of mult by a in basis
        Mx=[[Fraction(0)]*h for _ in range(h)]
        for j in range(h):
            e=Cyc.mono(j,n)
            p=a*e
            for i in range(h): Mx[i][j]=p.c[i]
        # solve Mx * y = e_0
        A=[row[:]+[Fraction(1) if i==0 else Fraction(0)] for i,row in enumerate(Mx)]
        # gaussian
        r=0
        for col in range(h):
            piv=None
            for rr in range(r,h):
                if A[rr][col]!=0: piv=rr;break
            if piv is None: continue
            A[r],A[piv]=A[piv],A[r]
            pv=A[r][col]
            A[r]=[x/pv for x in A[r]]
            for rr in range(h):
                if rr!=r and A[rr][col]!=0:
                    f=A[rr][col]
                    A[rr]=[x-f*y for x,y in zip(A[rr],A[r])]
            r+=1
        y=[A[i][h] for i in range(h)]
        return Cyc(y,n)

def poly_from_roots(exps, n):
    """locator prod (X - zeta^e); returns coeff list highest-first, entries Cyc"""
    P=[Cyc.mono(0,n)]
    for e in exps:
        newP=[Cyc.zero(n)]*(len(P)+1)
        r=Cyc.mono(e,n)
        for i,c in enumerate(P):
            newP[i]=newP[i]+c
            newP[i+1]=newP[i+1]-c*r
        P=newP
    return P

def search(n, M, verbose=True):
    N=n//M
    assert N*M==n
    h=n//2
    pts=list(range(n))
    results=[]
    sign=(-1)**M
    one=Cyc.mono(0,n)
    # precompute
    found=0
    B1_choices=[(0,)+c for c in itertools.combinations(range(1,n), M-1)]
    for B1 in B1_choices:
        rest=[x for x in pts if x not in B1]
        w1=sum(B1)%n
        V1=poly_from_roots(B1,n)
        for B2 in itertools.combinations(rest, M):
            w2=sum(B2)%n
            if w2==w1: continue
            V2=poly_from_roots(B2,n)
            d=Cyc.mono(w2,n)-Cyc.mono(w1,n)
            dinv=d.inv()
            # Eh = (V1 - V2)/(w1 - w2) * ??? ; from V_j = Fh + sign*w_j*Eh
            # V1 - V2 = sign*(w1-w2)*Eh  => Eh = (V1-V2)/(sign*(w1-w2))
            dd=(Cyc.mono(w1,n)-Cyc.mono(w2,n)).inv()
            Eh=[ (a-b)*dd for a,b in zip(V1,V2)]
            if sign<0: Eh=[-e for e in Eh]
            Fh=[ a - (Cyc.mono(w1,n)*e).scal(sign) for a,e in zip(V1,Eh)]
            # now for each x in mu_n, need omega(x) in mu_n with Fh(x) + sign*w*Eh(x)=0
            ok=True
            blocks={}
            for x in pts:
                zx=Cyc.mono(x,n)
                # eval
                fv=Cyc.zero(n); ev=Cyc.zero(n)
                for c in Fh: fv=fv*zx+c
                for c in Eh: ev=ev*zx+c
                if ev.is_zero():
                    ok=False;break
                # omega = -Fh(x)/(sign*Eh(x)) ; need in mu_n
                q=(fv*ev.inv())
                q=q.scal(Fraction(-1)/sign)
                # is q a root of unity zeta^k?
                nz=[i for i,v in enumerate(q.c) if v!=0]
                if len(nz)!=1 or abs(q.c[nz[0]])!=1: ok=False;break
                k=nz[0] if q.c[nz[0]]==1 else nz[0]+h
                blocks.setdefault(k,[]).append(x)
            if not ok: continue
            if len(blocks)!=N or any(len(v)!=M for v in blocks.values()): continue
            # compute s = ord_0 Fh  (Fh coeff list highest first, length M+1)
            s=0
            for c in reversed(Fh):
                if c.is_zero(): s+=1
                else: break
            found+=1
            results.append((B1,B2,s,tuple(sorted(tuple(sorted(v)) for v in blocks.values()))))
    return results

if __name__=="__main__":
    n=int(sys.argv[1]); M=int(sys.argv[2])
    res=search(n,M)
    tilings={}
    for B1,B2,s,blocks in res:
        tilings.setdefault(blocks,set()).add(s)
    print(f"n={n} M={M} N={n//M}: distinct tilings with collinear locators = {len(tilings)}")
    from collections import Counter
    cnt=Counter()
    for blocks,ss in tilings.items():
        cnt[tuple(sorted(ss))]+=1
    for k,v in sorted(cnt.items()): print("  s-values",k,"count",v)
    # print examples with s==1
    ex=[b for b,ss in tilings.items() if 1 in ss]
    for b in ex[:10]: print("   s=1 example:",b)
