import itertools, random
from math import comb, gcd
from collections import Counter
exec(open('r576_potential.py').read().split('def subsets')[0])   # reuse hnf_cols, weight_group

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

print("=== DECISIVE TEST:  odd-cut exists  <=>  g even (survives K1) ? ===")
rng=random.Random(5)
for (m,j,T) in [(5,2,6),(6,3,1500),(8,2,400),(9,4,150),(10,4,120)]:
    S=subsets(m,j); mism=0; n=0; both=Counter()
    if (m,j)==(5,2):
        def rec(rem,acc):
            if not rem: yield list(acc); return
            a=rem[0]
            for b in rem[1:]:
                if len(a&b)<=j-2: yield from rec([x for x in rem[1:] if x!=b],acc+[(a,b)])
        Ms=list(rec(S,[]))
    else:
        Ms=[]
        while len(Ms)<T:
            M=rand_matching(S,j,rng)
            if M: Ms.append(M)
    for M in Ms:
        g=weight_group(vecs(M,m)); oc=has_oddcut(M,m); n+=1
        both[(oc, g%2==0)]+=1
        if oc != (g%2==0): mism+=1
    print("  (m,j)=(%2d,%d) n=%4d : mismatches %d   [(oddcut,g-even) counts: %s]"%(m,j,n,mism,dict(both)))
