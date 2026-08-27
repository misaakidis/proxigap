import itertools, random
from math import comb, gcd
from collections import Counter

def hnf_cols(cols, dim):
    """integer column HNF; returns list of basis columns of the lattice"""
    M=[list(c) for c in cols]; basis=[]; row=0
    piv=[]
    cols_=M[:]
    for r in range(dim):
        # find columns with nonzero entry in row r among remaining
        while True:
            nz=[c for c in cols_ if c[r]!=0]
            if len(nz)<=1: break
            nz.sort(key=lambda c: abs(c[r]))
            p=nz[0]
            for c in nz[1:]:
                q=c[r]//p[r]
                for k in range(dim): c[k]-=q*p[k]
        nz=[c for c in cols_ if c[r]!=0]
        if nz:
            p=nz[0]; piv.append(p)
            cols_=[c for c in cols_ if c is not p]
    return piv+[c for c in cols_ if any(c)]

def weight_group(vs):
    """g = gcd{ sum c_i : sum c_i v_i = 0 }, via lattice L={(dc, sum c)} cap (0,t)"""
    m=len(vs[0]); P=len(vs)
    cols=[list(v)+[1] for v in vs]
    B=hnf_cols(cols, m+1)
    # after HNF, columns with first m coords zero generate the intersection
    g=0
    for c in B:
        if all(c[k]==0 for k in range(m)): g=gcd(g, abs(c[m]))
    return g

def subsets(m,j): return [frozenset(c) for c in itertools.combinations(range(m),j)]
def rand_matching(items, j, rng):
    rem=list(items); rng.shuffle(rem); M=[]
    while rem:
        a=rem.pop(0)
        cand=[b for b in rem if len(a&b)<=j-2]
        if not cand: return None
        b=rng.choice(cand); rem.remove(b); M.append((a,b))
    return M
def vecs(M,m):
    out=[]
    for a,b in M:
        v=[0]*m
        for l in a: v[l]+=1
        for l in b: v[l]-=1
        out.append(v)
    return out

rng=random.Random(11)
for (m,j,trials) in [(5,2,None),(6,3,3000),(8,2,3000),(9,4,600),(10,4,400)]:
    N=comb(m,j)
    if N%2: print("(m,j)=(%d,%d) Lucas-dead"%(m,j)); continue
    S=subsets(m,j); gs=Counter(); n=0
    if trials is None:
        # exhaustive for (5,2)
        def rec(rem, acc):
            if not rem: yield list(acc); return
            a=rem[0]
            for b in rem[1:]:
                if len(a&b)<=j-2:
                    yield from rec([x for x in rem[1:] if x!=b], acc+[(a,b)])
        Ms=list(rec(S,[]))
    else:
        Ms=[]
        while len(Ms)<trials:
            M=rand_matching(S,j,rng)
            if M: Ms.append(M)
    for M in Ms:
        gs[weight_group(vecs(M,m))]+=1; n+=1
    odd=sum(v for k,v in gs.items() if k%2==1)
    print("(m,j)=(%2d,%d) P=C(m,j)/2=%3d (odd:%s) | %d matchings | g-dist %s | K1 kills (g odd): %d/%d = %.1f%%"
          %(m,j,N//2,(N//2)%2==1,n,dict(sorted(gs.items())),odd,n,100*odd/n))
