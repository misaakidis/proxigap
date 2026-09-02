"""O026d -- A NEGATIVE: the rank-<=2 and odd-gap laws of the image are NOT conductor-4 universal.
Finite conductor-4 computation.
Halves A,B in Z/h with shadow records abar,bbar,E2bar and sign polynomials s,r; modulo W=w^{h/2}:
  E1 = E2bar s + abar s^2 + s3(s) + y abar bbar r + y abar r^2
  O1 = E2bar r + y bbar r^2 + y s3(r) + abar bbar s + bbar s^2
(the sign-linear top-octave parts of the pincer polynomials).  Mod w^3 everything is in R4 = F2[y]/(y^4-1),
s3 = inversion, squares = Frobenius.  Enumerate all class-count patterns (n_c mod 4, occupancy) for A and B,
restricted to patterns whose conductor-4 fold is phase-consistent, and check:
  (R) rank of L:(s,r)->(E1,O1) mod w^3 is <= 2 on realizable sign words;
  (G) relative depth min(2 v(E1+O1), 2 v(O1)+1) of every nonzero image element is in {2,4} (never 0,1,3,5).
RESULT: over the 27440 conductor-4 phase-consistent patterns, (R) holds on 20848 and (G) on 14128 only.  Both laws hold on
every census member (O026 §4), so they are consequences of the DEEP phase digits, not of any shallow finite check -- the
born mechanism cannot be a conductor-4 table.  Run: python3 experiments/o026d_conductor4_negative.py  (~1 minute)
"""
import itertools
from collections import Counter
N=4
def mul(u,v):
    r=[0]*N
    for i,a in enumerate(u):
        if a:
            for j,b in enumerate(v):
                if b: r[(i+j)%N]^=1
    return r
def add(u,v): return [a^b for a,b in zip(u,v)]
def frob(u): return [u[0],0,u[1],0] if True else None  # s(y^2): y^c -> y^{2c mod 4}
def frob(u):
    r=[0]*N
    for i,a in enumerate(u):
        if a: r[(2*i)%N]^=1
    return r
def inv3(u):
    r=[0]*N
    for i,a in enumerate(u):
        if a: r[(3*i)%N]^=1
    return r
def ymul(u): return [u[(i-1)%N] for i in range(N)]
def wdigits(f):  # digits d0,d1,d2 of f mod w^3
    return (f[0]^f[1]^f[2]^f[3], f[1]^f[3], f[2]^f[3])
def vw(f):
    d=wdigits(f); return next((i for i in range(3) if d[i]), 3)
def records(n):  # n: tuple of 4 multiplicities (as ints, occupancy encoded by n>=1)
    e1=[c%2 for c in n]
    e2=[0]*N; e3=[0]*N
    for c in range(N):
        if (n[c]*(n[c]-1)//2)%2: e2[(2*c)%N]^=1
        if (n[c]*(n[c]-1)*(n[c]-2)//6)%2: e3[(3*c)%N]^=1
        for d in range(c+1,N):
            if (n[c]*n[d])%2: e2[(c+d)%N]^=1
            if ((n[c]*(n[c]-1)//2)*n[d])%2: e3[(2*c+d)%N]^=1
            if ((n[d]*(n[d]-1)//2)*n[c])%2: e3[(c+2*d)%N]^=1
            for e in range(d+1,N):
                if (n[c]*n[d]*n[e])%2: e3[(c+d+e)%N]^=1
    return e1,e2,e3
states=[0,1,2,3,4]   # multiplicity representative; 4 = occupied with n = 0 mod 4
rank_ok=0; gap_ok=0; tot=0; rank_hist=Counter(); depth_hist=Counter(); bad=[]
for nA in itertools.product(states,repeat=N):
    if sum(nA)==0: continue
    a,e2A,e3A=records(nA)
    for nB in itertools.product(states,repeat=N):
        if sum(nB)==0: continue
        b,e2B,e3B=records(nB)
        # conductor-4 phase consistency: Ebar = e3A + y a e2B = 0 and Obar = e2A b + y e3B = 0 in R4
        if any(add(e3A, ymul(mul(a,e2B)))) or any(add(mul(e2A,b), ymul(e3B))): continue
        tot+=1
        E2=add(e2A, ymul(e2B)); ab=mul(a,b)
        vecs=[]
        for c in range(N):
            if nA[c]:
                s=[0]*N; s[c]=1
                E1=add(add(add(mul(E2,s), mul(a,frob(s))), inv3(s)), [0]*N)
                O1=add(mul(ab,s), mul(b,frob(s)))
                vecs.append((wdigits(E1), wdigits(O1)))
            if nB[c]:
                r=[0]*N; r[c]=1
                E1=add(ymul(mul(ab,r)), ymul(mul(a,frob(r))))
                O1=add(add(mul(E2,r), ymul(mul(b,frob(r)))), ymul(inv3(r)))
                vecs.append((wdigits(E1), wdigits(O1)))
        # span over F2 of 6-bit vectors
        span={0}
        for (dE,dO) in vecs:
            v=sum(bit<<i for i,bit in enumerate(dE))|sum(bit<<(3+i) for i,bit in enumerate(dO))
            span |= {x^v for x in span}
        rk=len(span).bit_length()-1; rank_hist[rk]+=1; rank_ok += (rk<=2)
        ok=True
        for x in span:
            if x==0: continue
            dE=[(x>>i)&1 for i in range(3)]; dO=[(x>>(3+i))&1 for i in range(3)]
            vE=next((i for i in range(3) if dE[i]),3); vO=next((i for i in range(3) if dO[i]),3)
            vEO=next((i for i in range(3) if dE[i]^dO[i]),3)
            d=min(2*vEO, 2*vO+1); depth_hist[d]+=1
            if d not in (2,4) and d<6: ok=False
        gap_ok+=ok
        if not ok and len(bad)<5: bad.append((nA,nB,sorted(span)))
print("phase-consistent conductor-4 patterns:",tot)
print("rank <= 2:",rank_ok,"/",tot," rank histogram:",dict(rank_hist))
print("image depths in {2,4} (never 0,1,3,5):",gap_ok,"/",tot," depth histogram:",dict(sorted(depth_hist.items())))
for b in bad: print("  violation:",b)
