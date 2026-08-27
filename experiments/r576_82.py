import itertools, random, sympy as sp
from math import comb, gcd
from collections import Counter
exec(open('r576_potential.py').read().split('def subsets')[0])
def subsets(m,j): return [frozenset(c) for c in itertools.combinations(range(m),j)]
def rand_matching(items,j,rng):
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

def K23_kills(vs, m):
    """B148 K3'/K2': is some e_b-e_c in the rational rowspan with a killing denominator?"""
    V=sp.Matrix(vs)                      # P x m ; rows are v_i
    A=V.T                                # m x P ;  A*c = target
    for b in range(m):
        for c in range(b+1,m):
            t=sp.zeros(m,1); t[b]=1; t[c]=-1
            sol=sp.linsolve((A, t))
            if not sol: continue
            cc=list(list(sol)[0])
            free=sorted(set().union(*[s.free_symbols for s in cc]) if any(s.free_symbols for s in cc) else set(), key=str)
            cc=[s.subs({f:0 for f in free}) for s in cc]
            dens=[sp.denom(sp.Rational(s)) for s in cc]
            d=sp.ilcm(*dens) if dens else 1
            wt=sum(sp.Rational(s)*d for s in cc)
            d=int(d); wt=int(wt)
            if d%2==1: return ("K3'", b,c,d,wt)
            if d%2==0 and (d//2)%2==1 and wt%2==0: return ("K2'", b,c,d,wt)
    return None

print("=== hunting (8,2) K1-survivors, then testing K2'/K3' on them ===")
rng=random.Random(9); S=subsets(8,2); surv=[]; n=0
while n<20000 and len(surv)<4:
    M=rand_matching(S,2,rng)
    if not M: continue
    n+=1
    if weight_group(vecs(M,8))%2==0: surv.append(M)
print("  scanned %d matchings, found %d K1-survivors"%(n,len(surv)))
for M in surv:
    vs=vecs(M,8)
    r=K23_kills(vs,8)
    print("   survivor:", [(sorted(a),sorted(b)) for a,b in M][:4],"...")
    print("     -> K2'/K3' verdict:", r if r else "SURVIVES the whole B148 catalog")
