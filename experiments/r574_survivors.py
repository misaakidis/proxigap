import itertools
from math import comb
from collections import Counter
def gvec(x,h):
    v=[(comb(x,d)%2 if d<=x else 0) for d in range(h)]; v[0]^=1; return v
def mul(a,b,h):
    r=[0]*h
    for i,ai in enumerate(a):
        if ai:
            for k in range(h-i): r[i+k]^=b[k]
    return r
def e3(gs,h):
    d1=[0]*h; d2=[0]*h; d3=[0]*h
    for g in gs:
        d3=[a^b for a,b in zip(d3,mul(d2,g,h))]
        d2=[a^b for a,b in zip(d2,mul(d1,g,h))]
        d1=[a^b for a,b in zip(d1,g)]
    return d3
n,m,h=16,6,8
surv=[]
for xs in itertools.combinations(range(n),m):
    S=set(xs)
    if any(((x+h)%n) in S for x in xs): continue
    if not any(e3([gvec(x,h) for x in xs],h)): surv.append(xs)
print("survivors of the mod-2 odd ladder at n=16, m=6:", len(surv))
print("  examples:", surv[:6])
# structure probes
prof=Counter(tuple(sorted(Counter(x%4 for x in xs).items())) for xs in surv)
print("\n  residue-mod-4 profiles:", dict(prof))
lowbit=Counter(tuple(sorted(Counter((x&-x) if x else 0 for x in xs).items())) for xs in surv)
print("\n  lowbit profiles:", dict(list(lowbit.items())[:6]))
q=sum(1 for xs in surv if set((x+4)%n for x in xs)==set(xs))
print("\n  invariant under x -> x+4 (quarter shift):", q, "of", len(surv))
d=sum(1 for xs in surv if len(set((2*x)%n for x in xs))<m)
print("  folding to fewer points (fold-degenerate):", d, "of", len(surv))
odd=Counter(sum(1 for x in xs if x%2) for xs in surv)
print("  # odd addresses e:", dict(sorted(odd.items())), " (C(e,3) must be even => e != 3 mod 4)")
