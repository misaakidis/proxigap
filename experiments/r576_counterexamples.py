import itertools, random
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
def has_oddcut(M,m):
    Ds=[frozenset(a^b) for a,b in M]
    for bits in range(1<<m):
        S={l for l in range(m) if bits>>l&1}
        if all(len(d&S)%2 for d in Ds): return True
    return False

# --- (A) the (6,3) counterexamples: survive K1 with NO odd cut ---
rng=random.Random(5); S=subsets(6,3); found=[]
n=0
while n<4000 and len(found)<4:
    M=rand_matching(S,3,rng)
    if not M: continue
    n+=1
    g=weight_group(vecs(M,6))
    if g%2==0 and not has_oddcut(M,6): found.append((M,g))
print("=== (6,3): matchings that SURVIVE K1 with no odd cut (the 2-integrality gap) ===")
for M,g in found[:2]:
    print("  g =",g)
    for a,b in M: print("     ",sorted(a),"<->",sorted(b),"  |AxorB| =",len(a^b))
    Ds=[len(a^b) for a,b in M]; print("     symmetric-difference sizes:",Counter(Ds))

# --- (B) (8,2): B148's named first open cell. Heavier sampling. ---
print("\n=== (8,2): B148's first open cell — is K1 uniform? ===")
rng=random.Random(9); S=subsets(8,2); gs=Counter(); oc=0; n=0
while n<6000:
    M=rand_matching(S,2,rng)
    if not M: continue
    n+=1; g=weight_group(vecs(M,8)); gs[g]+=1
    if g%2==0: oc+=1
print("   %d random perfect matchings of G_{8,2}: g-distribution %s"%(n,dict(sorted(gs.items()))))
print("   survivors (g even): %d   ->  K1 kills %.2f%%"%(oc,100*(n-oc)/n))
print("   Krawtchouk K_2(s;8) integer roots:", [s for s in range(9) if sum((-1)**i*comb(s,i)*comb(8-s,2-i) for i in range(3))==0])
