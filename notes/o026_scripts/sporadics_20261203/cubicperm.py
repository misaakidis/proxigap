import itertools, math
from collections import Counter
src=open('cubicPR.py').read(); exec(src.split("seen=set()")[0])
POS=['s13','s24','t14','t23']; RPOS=['t13','t24','s14','s23']
def match_types(lhs,rhs,n):
    # all bijections lhs[i] -> rhs[sigma(i)] with kcls equal; record (sigma, relation flags) where flag says how
    # rhs = +lhs, -lhs, n-lhs or lhs-n (mod 2n)
    out=set()
    for sg in itertools.permutations(range(4)):
        if all(kcls(lhs[i],n)==kcls(rhs[sg[i]],n) for i in range(4)):
            fl=[]
            for i in range(4):
                a,b=lhs[i]%(2*n),rhs[sg[i]]%(2*n)
                fl.append('=' if a==b else ('-' if (a+b)%(2*n)==0 else ('c' if (a+b)%(2*n)==n else 'a')))
            out.add(tuple(f"{POS[i]}->{RPOS[sg[i]]}{fl[i]}" for i in range(4)))
    return frozenset(out)
seen=set()
for n in (16,32,64):
    L=cache(n); C=Counter()
    for cfg in L:
        key=tuple(sorted(match_types(*identity_args(cfg,n,i),n) for i in (1,2)) )
        # orientation-free: also consider the two identities unordered
        C[key]+=1
    types=set(C); new=types-seen; seen|=types
    print(f"n={n}: configurations {len(L)}, matching-pattern types (pair of identities) {len(types)}, new {len(new)}")
    if n==64:
        for k,v in C.most_common(6): print("   ",v,[sorted(s)[:1] for s in k])
