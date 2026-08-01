#!/usr/bin/env python3
"""Check the banked Platonic test, cross it against our window, and enumerate Lambda_1's minimal vectors.

(A) VERIFY THE BANKED ARITHMETIC (DEEP.md:8363, "THE PLATONIC TEST", NOT adjudicated).
    Claims: tetrahedron/cube/octahedron need only {0,+-1} so embed for every odd p;
    icosahedron/dodecahedron need phi = (1+sqrt5)/2, so embed iff 5 is a QR mod p, i.e.
    p = +-1 mod 5; admissibility (p = 1 mod 2^v, v >= 3) gives zeta_8 hence i and sqrt2 free;
    and p* = 3*2^408 + 1 is = -1 mod 5 and = 1 mod 8.

(B) CROSS IT AGAINST THE WINDOW.  Which of the 23 primes at n = 32 host the icosahedron, and
    does that correlate with lambda_1(Lambda_1)^2 = 4 or with N_sp > 0?  The earlier
    congruence battery tested p mod 5 as a five-way split and found nothing; the QR condition
    is the coarser two-way split p mod 5 in {1,4}, which was NOT tested separately.

(C) THE UNEXPLAINED TWO-VALUEDNESS.  lambda_1(Lambda_1)^2 was 4 at eleven primes and 5 at
    twelve, with no value 3 and none above 5.  The annealed prediction: minimal vectors come in
    orbits under multiplication by zeta, which on coefficients is the NEGACYCLIC shift
    c -> (-c_15, c_0, ..., c_14) of order 32.  The expected number of ORBITS at squared length
    L is #{c in {-1,0,1}^16 : sum c^2 = L} / (32 p) = C(16,L) 2^L / (32 p), giving
        L = 3 : 140/p        L = 4 : 910/p        L = 5 : 4368/p
    so L = 3 should essentially never occur, L = 4 should occur about half the time in this
    window, and L = 5 should almost always be available as the fallback.  IF THAT MATCHES, THE
    TWO-VALUEDNESS IS POISSON STATISTICS AND NOT STRUCTURE.
"""
import itertools, sys
import numpy as np
from math import comb, exp

NSP={1153:1,1217:1,1249:1,1409:1,2113:1,2689:1,3457:1,4001:1}
L1SQ={1153:4,1217:4,1249:4,1409:4,1601:5,1697:5,1889:5,2017:5,2081:5,2113:4,2273:4,2593:4,
      2657:5,2689:4,2753:5,3041:5,3137:4,3169:5,3329:5,3361:5,3457:4,3617:5,4001:4}

def pf(x):
    f,d=[],2
    while d*d<=x:
        while x%d==0: f.append(d); x//=d
        d+=1
    if x>1: f.append(x)
    return f
def isprime(p): return p>1 and all(p%d for d in range(2,int(p**0.5)+1))
def zeta_of(n,p):
    for c in range(2,p):
        if all(pow(c,(p-1)//q,p)!=1 for q in set(pf(p-1))):
            z=pow(c,(p-1)//n,p)
            if len({pow(z,j,p) for j in range(n)})==n: return z

print("(A) VERIFYING THE BANKED PLATONIC ARITHMETIC")
print("  quadratic reciprocity: 5 = 1 mod 4, so (5|p) = (p|5); QRs mod 5 are {1,4}")
ok=all(((pow(5,(p-1)//2,p)==1) == (p%5 in (1,4))) for p in range(7,4000) if isprime(p) and p!=5)
print(f"  '5 is a QR mod p  <=>  p = +-1 mod 5' verified for all primes 7..4000: {ok}")
V=408
print(f"  ord(2) mod 5 = {next(k for k in range(1,5) if pow(2,k,5)==1)}; 408 mod 4 = {408%4};"
      f"  so 2^408 = {pow(2,408,5)} mod 5")
print(f"  p* = 3*2^408+1 = {(3*pow(2,408,5)+1)%5} mod 5  -> = -1 mod 5, so 5 IS a QR mod p*  [claim holds]")
print(f"  p* mod 8 = {(3*pow(2,408,8)+1)%8}  -> = 1 mod 8, so sqrt2 and i exist  [claim holds]")
print(f"  admissibility: p = 1 mod 2^v with v>=3 gives zeta_8, hence i = zeta_8^2 and")
print(f"    sqrt2 = zeta_8 + zeta_8^-1.  Checked on the window below.")

n=32
W=[p for p in range(n*n,4*n*n+1) if p%n==1 and isprime(p)]
print("\n(B) THE WINDOW: who hosts the icosahedron, and does it correlate?")
print(f"  {'p':>6} {'p mod 5':>8} {'5 a QR':>7} {'sqrt2':>6} {'lam1^2':>7} {'N_sp':>5}")
rows=[]
for p in W:
    qr5 = pow(5,(p-1)//2,p)==1
    z8=zeta_of(8,p); s2=(z8+pow(z8,7,p))%p
    ok2 = (s2*s2-2)%p==0
    rows.append((p,qr5,L1SQ[p],NSP.get(p,0)))
    print(f"  {p:>6} {p%5:>8} {str(qr5):>7} {str(ok2):>6} {L1SQ[p]:>7} {NSP.get(p,0):>5}")
a=[r for r in rows if r[1]]; b=[r for r in rows if not r[1]]
print(f"  icosahedron hosts: {len(a)}/23.  lam1^2=4 among hosts {sum(1 for r in a if r[2]==4)}/{len(a)},"
      f" among non-hosts {sum(1 for r in b if r[2]==4)}/{len(b)}")
print(f"                      N_sp>0 among hosts {sum(r[3] for r in a)}/{len(a)},"
      f" among non-hosts {sum(r[3] for r in b)}/{len(b)}")

print("\n(C) MINIMAL VECTORS OF Lambda_1: kissing number, orbits, and the Poisson test")
H=np.array(list(itertools.product((-1,0,1),repeat=8)),dtype=np.int64); Q=(H*H).sum(axis=1)
def shift(c):   # multiplication by zeta: negacyclic
    return (-c[15],)+tuple(c[:15])
print(f"  {'p':>6} {'lam1^2':>7} {'kissing':>8} {'orbits':>7} {'orb size':>9} {'E[orbits] L=4':>14}"
      f" {'L=5':>7} {'N_sp':>5}")
tot4=0; pred4=0.0
for p in W:
    z=zeta_of(n,p); Z=np.array([pow(z,r,p) for r in range(16)],dtype=np.int64)
    lo=(H@Z[:8])%p; hi=(H@Z[8:])%p
    buck={}
    for i in range(len(H)): buck.setdefault(int(lo[i]),[]).append(i)
    L=L1SQ[p]; mins=[]
    for j in range(len(H)):
        for i in buck.get(int((-hi[j])%p),()):
            if int(Q[i]+Q[j])==L:
                mins.append(tuple(map(int,H[i]))+tuple(map(int,H[j])))
    rem=set(mins); orbs=[]
    while rem:
        c=next(iter(rem)); o=set(); d=c
        for _ in range(32):
            o.add(d); d=shift(d)
        orbs.append(len(o&set(mins))); rem-=o
    e4=910/p; e5=4368/p
    tot4 += (L==4); pred4 += 1-exp(-e4)
    print(f"  {p:>6} {L:>7} {len(mins):>8} {len(orbs):>7} {str(sorted(set(orbs))):>9} {e4:>14.3f}"
          f" {e5:>7.2f} {NSP.get(p,0):>5}")
    sys.stdout.flush()
print(f"\n  primes with lambda_1^2 = 4: OBSERVED {tot4}/23,  POISSON PREDICTION {pred4:.2f}/23")
print(f"  E[orbits at L=3] = 140/p in [{140/W[-1]:.3f}, {140/W[0]:.3f}] -- so L=3 should never appear, and does not.")
