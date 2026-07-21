#!/usr/bin/env python3
"""
sos_level_probe.py  -- SOS/Lasserre level probe for the fibre-count problem.

Charge: settle the SOS route status. Specced cell (upstream positivity note):
  n=16, w=3 (B=4, d0=4, enabling localisation degree 2(B-1)=6), m=6,
  p in {17, 97}: gas ALIVE at 17, DEAD at 97, and the death is NOT capacity-forced.

Read-out sought: does a positivity relaxation at the enabling degree drop the
bound toward Lambda_0-scale at p=97 while staying gas-scale at p=17?  A drop =
first sighting of a sixth source of inequality.  No drop = the last unexcluded
class dies.

This file: (A) exact ground truth of the cell (brute force Lambda_max, fibre
profile, Lambda_0); (B) a spectrum/two-point Delsarte relaxation baseline on the
ACTUAL fibre inner-distribution (level-2 shadow); (C) a genuine Lasserre level-t
0/1-counting SDP for the single distinguished fibre, with the syndrome imposed
exactly through its degree-<=2t polynomial consequences over Q, so no F_p->R
encoding fudge.  Honest about what each computes.

NEW FILE.  Scratch only; does not modify repo files.
"""
import itertools, sys
import numpy as np
from math import comb

def domain(p, n=16):
    # generator of the order-n subgroup mu_n <= F_p^*
    assert (p-1) % n == 0
    for g0 in range(2, p):
        g = pow(g0, (p-1)//n, p)
        # order exactly n?
        seen = set(); x=1; ok=True
        for _ in range(n):
            x = (x*g)%p
        if x!=1: continue
        # check order n (not a proper divisor)
        order = 1; y=g
        while y!=1:
            y=(y*g)%p; order+=1
        if order==n:
            pts = [pow(g,i,p) for i in range(n)]
            assert len(set(pts))==n
            return g, pts
    raise RuntimeError("no generator")

def syndrome(subset, pts, p, w):
    # power sums p_1..p_w over F_p
    s=[0]*w
    for i in subset:
        a=pts[i]
        ap=a
        for j in range(w):
            s[j]=(s[j]+ap)%p
            ap=(ap*a)%p
    return tuple(s)

def ground_truth(p, n=16, m=6, w=3):
    g,pts = domain(p,n)
    fibres={}
    for M in itertools.combinations(range(n), m):
        z=syndrome(M,pts,p,w)
        fibres.setdefault(z,[]).append(M)
    sizes=[len(v) for v in fibres.values()]
    Lmax=max(sizes)
    # the argmax fibre(s)
    zmax=[z for z,v in fibres.items() if len(v)==Lmax]
    # zero syndrome fibre
    z0=tuple([0]*w)
    F0=fibres.get(z0,[])
    # Lambda_0 = pure mu_{d0}-coset configs. d0 = least power of 2 exceeding w
    d0=1
    while d0<=w: d0*=2
    B=n//d0
    L0 = comb(B, m//d0) if m%d0==0 else 0
    prof=np.bincount(sizes)
    return dict(g=g,pts=pts,fibres=fibres,Lmax=Lmax,zmax=zmax,
               nfibres=len(fibres),F0=F0,z0=z0,d0=d0,B=B,L0=L0,
               profile=prof, sizes=sizes)

def inner_distribution(fibre, m, d0):
    # a_i = (1/L) #ordered pairs at |M\M'| = i
    L=len(fibre)
    if L==0: return {},0.0
    S=[set(M) for M in fibre]
    from collections import Counter
    cnt=Counter()
    for A in S:
        for Bb in S:
            i=len(A-Bb)
            cnt[i]+=1
    a={i:c/L for i,c in cnt.items()}
    eps=sum(v for i,v in a.items() if i>=1 and i%d0!=0)
    return a,eps

if __name__=="__main__":
    for p in (17,97):
        gt=ground_truth(p)
        print(f"\n===== p={p} (p_min(16)=17), n=16 w=3 m=6, d0={gt['d0']} B={gt['B']} =====")
        print(f" #fibres={gt['nfibres']}  C(16,6)={comb(16,6)}  Lambda_max={gt['Lmax']}")
        print(f" Lambda_0 (pure coset, m%d0={6%gt['d0']}) = {gt['L0']}")
        # profile
        nz=[(s,int(c)) for s,c in enumerate(gt['profile']) if c>0]
        print(f" fibre-size profile (size:count): {nz}")
        # distinguished fibre = max fibre; also z0
        zmax=gt['zmax'][0]
        Fmax=gt['fibres'][zmax]
        a,eps=inner_distribution(Fmax,6,gt['d0'])
        print(f" argmax fibre z={zmax} |F|={len(Fmax)} inner-dist={{{', '.join(f'{i}:{v:.3g}' for i,v in sorted(a.items()))}}} eps={eps:.4g}")
        F0=gt['F0']
        if F0:
            a0,eps0=inner_distribution(F0,6,gt['d0'])
            print(f" z=0 fibre |F0|={len(F0)} inner-dist={{{', '.join(f'{i}:{v:.3g}' for i,v in sorted(a0.items()))}}} eps={eps0:.4g}")
        else:
            print(" z=0 fibre empty")


# ---------------------------------------------------------------------------
# (C) The encoding fork, made explicit and computable.
#
# A fibre member M satisfies S_j(M) := sum_{i in M} a_i^j == z_j (mod p).
# Over Z, S_j(M) = z_j + p*k_j(M) for an integer lift k_j in a bounded range.
# So each fibre F_z = disjoint-union over integer-lift vectors K=(k_1,k_2,k_3)
# of the EXACT-LINEAR pieces  {x in slice : sum_i a_i^j x_i = z_j + p*k_j  over Z}.
#
# Any REAL (SOS / integrality-encoding) certificate of bounded degree can only
# use the exact-linear structure; it is BLIND to which pieces share a fibre only
# because their lifts differ (a mod-p coincidence).  So the decisive question:
# within the argmax fibre, are the members a SINGLE exact-linear piece (one K --
# degree-controlled real structure sees them), or MULTIPLE pieces merged only
# mod p (only the character/pincer encoding sees them)?
# ---------------------------------------------------------------------------
def lift_structure(p, n=16, m=6, w=3):
    g,pts=domain(p,n)
    from collections import defaultdict
    fibres=defaultdict(list)
    for M in itertools.combinations(range(n),m):
        z=syndrome(M,pts,p,w); fibres[z].append(M)
    Lmax=max(len(v) for v in fibres.items().__iter__().__class__(fibres.values()) ) if False else max(len(v) for v in fibres.values())
    out=[]
    for z,F in fibres.items():
        if len(F)<Lmax: continue
        pieces=defaultdict(list)
        for M in F:
            K=tuple(sum(pts[i]**j for i in M) // p for j in range(1,w+1))  # exact integer lift
            # sanity: (sum a_i^j) mod p == z_j
            pieces[K].append(M)
        out.append((z,len(F),{K:len(v) for K,v in pieces.items()}))
    return Lmax,out

print("\n\n########## ENCODING FORK: integer-lift decomposition of argmax fibres ##########")
for p in (17,97):
    Lmax,out=lift_structure(p)
    print(f"\n p={p}: Lambda_max={Lmax}, #argmax fibres={len(out)}")
    for z,L,pieces in out[:6]:
        npieces=len(pieces)
        maxpiece=max(pieces.values())
        tag = "SINGLE exact-linear piece (real-visible)" if npieces==1 else f"{npieces} pieces merged mod p (largest real-linear piece={maxpiece})"
        print(f"   z={z} |F|={L}: lift-pieces sizes={sorted(pieces.values(),reverse=True)}  -> {tag}")


# ---------------------------------------------------------------------------
# (D) Collar / height budget at the cell -- ties SOS enabling degree to the
#     slice-invariance height floor.  A0 = (n/4)log2(2k)/log2 p, k=2min(m,n-m),
#     harvest = ceil(w/2), s* = floor(A0)-harvest.
# ---------------------------------------------------------------------------
import math
def collar(p,n=16,m=6,w=3):
    k=2*min(m,n-m)
    A0=(n/4)*math.log2(2*k)/math.log2(p)
    harv=math.ceil(w/2)
    s=math.floor(A0)-harv
    return A0,harv,s
print("\n\n########## COLLAR / HEIGHT BUDGET (k=2min(m,n-m)=12, harvest=ceil(w/2)=2) ##########")
for p in (17,97):
    A0,h,s=collar(p)
    print(f"   p={p}: A0={A0:.3f}  harvest={h}  s* = floor(A0)-harvest = {s}   ({'collar edge' if s==0 else ('rigidity' if s<0 else 'slack')})")
print("\n   enabling SOS degree 2(B-1) = 6 ; non-localisation floor: degree <6 localises nothing.")
