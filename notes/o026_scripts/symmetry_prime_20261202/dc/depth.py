import json, random, itertools
from collections import Counter
n=16
def dep(a):
    a%=n
    if a==0: return "inf"
    v=0
    while a%2==0: a//=2; v+=1
    return 2**v
def prof(U): return tuple(sorted(Counter(dep(a) for a in U).items(), key=str))
def vsum(U):
    ds=[dep(a) for a in U]; return "inf" if "inf" in ds else sum(ds)
fams=json.load(open("fam_m3.json"))
exec(open("classify.py").read().split("stats={")[0])   # relation helpers
same=0; same_v=0; rows=[]
for fam,s in fams:
    rels=[relation(fam,u) for u in odd]
    if any(r is None for r in rels): continue
    coeffs=[[ratrec(x,p) for x in solve(V,[rels[j][i] for j in range(8)])] for i in range(4)]
    support=[i for i in range(4) if any(c for c in coeffs[i])]
    sets=[fam[i] for i in support]
    ps=[prof(U) for U in sets]; vs=[vsum(U) for U in sets]
    same += len(set(ps))==1; same_v += len(set(vs))==1
    rows.append((len(sets), ps, vs, "sym" if s else ""))
print(f"families analysed {len(rows)}: identical depth profile {same}; identical depth sum (Newton endpoint) {same_v}")
# baseline: random disjoint-ish tuples of 4-sets of same sizes
rng=random.Random(1); base_p=base_v=0; T=20000
for _ in range(T):
    sets=[rng.sample(range(n),4) for _ in range(4)]
    base_p += len({prof(U) for U in sets})==1; base_v += len({vsum(U) for U in sets})==1
print(f"random 4-tuples: identical profile {base_p/T:.4f}, identical depth sum {base_v/T:.4f}")
print("examples:")
for r in rows[:10]: print("  ",r)

def prof_c(U,c): return tuple(sorted(Counter(dep(a-c) for a in U).items(), key=str))
def vsum_c(U,c):
    ds=[dep(a-c) for a in U]; return "inf" if "inf" in ds else sum(ds)
hit_p=hit_v=0; hit_pairs=0
for fam,s in fams:
    rels=[relation(fam,u) for u in odd]
    if any(r is None for r in rels): continue
    coeffs=[[ratrec(x,p) for x in solve(V,[rels[j][i] for j in range(8)])] for i in range(4)]
    sets=[fam[i] for i in range(4) if any(c for c in coeffs[i])]
    hit_p += any(len({prof_c(U,c) for U in sets})==1 for c in range(n))
    hit_v += any(len({vsum_c(U,c) for U in sets})==1 for c in range(n))
print(f"some centre gives identical profiles: {hit_p}/78; identical depth sums: {hit_v}/78")
rng=random.Random(2); bp=bv=0
for _ in range(5000):
    sets=[rng.sample(range(n),4) for _ in range(4)]
    bp += any(len({prof_c(U,c) for U in sets})==1 for c in range(n)); bv += any(len({vsum_c(U,c) for U in sets})==1 for c in range(n))
print(f"random baseline: identical profiles at some centre {bp/5000:.4f}, identical sums {bv/5000:.4f}")
