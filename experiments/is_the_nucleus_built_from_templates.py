#!/usr/bin/env python3
"""Where do the conflicts end up in the tree -- and is the nucleus an AGGREGATE of the template?

THE TREE IS THE SUBGROUP CHAIN.  On Z/32 the 2-adic ultrametric makes the index set the
boundary of a depth-5 binary tree whose level-k cells are the residues mod 2^k.  So
    level 3 = residues mod 8  = the mu_4-cosets = THE BLOCKS
    level 4 = residues mod 16 = THE ANTIPODAL PAIRS
and c_r = [r in S] - [r+16 in S] is exactly the LEVEL-4 IMBALANCE, one coordinate per level-4
node, so Q_2 = n * sum c_r^2 COUNTS THE UNBALANCED LEVEL-4 NODES.  Likewise Q_4 is the
level-3 imbalance.  The tension tower IS the tree-level imbalance profile.

THE SHARP QUESTION.  At the hot primes the minimal vector of Lambda_1 has support 4
(Q_2 = 128, the cheap template) while the sporadic configuration's own c-vector has a larger
support.  If templates SEED nuclei, the nucleus should be BUILT FROM the template -- and since
Lambda_1 is a lattice closed under addition and under multiplication by zeta (the negacyclic
shift), the natural form is

        c_sporadic  =  +- zeta^a * lambda_1  +-  zeta^b * lambda_1

i.e. two shifted copies of the same template.  The arithmetic already fits at p = 1153, where
the sporadic has sum c^2 = 8 = 4 + 4, exactly two disjoint-support copies.  THIS TESTS IT AT
ALL EIGHT HOT PRIMES, and also reports the tree profile of both objects.
"""
import itertools, sys
import numpy as np

HOT=[1153,1217,1249,1409,2113,2689,3457,4001]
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

H=np.array(list(itertools.product((-1,0,1),repeat=8)),dtype=np.int64); Q=(H*H).sum(axis=1)
def minimal_vectors(p,z):
    Z=np.array([pow(z,r,p) for r in range(16)],dtype=np.int64)
    lo=(H@Z[:8])%p; hi=(H@Z[8:])%p
    buck={}
    for i in range(len(H)): buck.setdefault(int(lo[i]),[]).append(i)
    best=None; out=[]
    for j in range(len(H)):
        for i in buck.get(int((-hi[j])%p),()):
            q=int(Q[i]+Q[j])
            if q==0: continue
            if best is None or q<best: best=q
    for j in range(len(H)):
        for i in buck.get(int((-hi[j])%p),()):
            if int(Q[i]+Q[j])==best:
                out.append(tuple(map(int,H[i]))+tuple(map(int,H[j])))
    return best,out

def sporadic_c(p,z):
    """One sporadic 8-subset's antipodal-difference vector."""
    xs=[pow(z,j,p) for j in range(32)]; x2=[(v*v)%p for v in xs]
    tab={}
    for k in range(9):
        for S in itertools.combinations(range(16),k):
            tab.setdefault((k,sum(xs[j] for j in S)%p,sum(x2[j] for j in S)%p),[]).append(S)
    cos=[frozenset((a+8*t)%32 for t in range(4)) for a in range(8)]
    for k in range(9):
        for S in itertools.combinations(range(16,32),k):
            s1=sum(xs[j] for j in S)%p; s2=sum(x2[j] for j in S)%p
            for T in tab.get((8-k,(-s1)%p,(-s2)%p),()):
                U=set(T)|set(S)
                if any(c<=U for c in cos): continue
                return tuple(sorted(U))
    return None

def shift(c,k):
    c=list(c)
    for _ in range(k%32):
        c=[-c[15]]+c[:15]
    return tuple(c)
def treeprof(sup,mod):
    """cells occupied at each level of the 2-adic tree on Z/mod."""
    out=[]; k=1
    while k<=mod:
        out.append(len({x%k for x in sup})); k*=2
    return out

print("levels of the tree on Z/32: k = 1,2,4,8,16,32 cells;  level 8-cells = BLOCKS, 16 = PAIRS")
print(f"{'p':>6} {'lam1 sup':>22} {'tree(Z/16)':>16} | {'sporadic c support':>26} {'sum c^2':>8}"
      f" {'= 2 shifted templates?':>23}")
for p in HOT:
    z=zeta_of(32,p)
    L,mins=minimal_vectors(p,z)
    S=sporadic_c(p,z)
    c=tuple((1 if r in S else 0)-(1 if (r+16) in S else 0) for r in range(16))
    sc=sum(x*x for x in c)
    lam=mins[0]; sup=[r for r in range(16) if lam[r]!=0]
    # test c = e1*shift(lam,a) + e2*shift(lam,b)
    hit=None
    for a in range(32):
        A=shift(lam,a)
        for b in range(a,32):
            B=shift(lam,b)
            for e1 in (1,-1):
                for e2 in (1,-1):
                    if tuple(e1*A[i]+e2*B[i] for i in range(16))==c:
                        hit=(a,b,e1,e2); break
                if hit: break
            if hit: break
        if hit: break
    csup=[r for r in range(16) if c[r]!=0]
    print(f"{p:>6} {str(sup):>22} {str(treeprof(sup,16)):>16} | {str(csup):>26} {sc:>8}"
          f" {str(hit) if hit else 'NO':>23}")
    sys.stdout.flush()
