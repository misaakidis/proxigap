import itertools, pickle
from collections import Counter
exec(open('cubicsym.py').read().split("for n in (16,32,64):")[0])
SIGNS=[(1,2,1),(2,0,1),(0,1,1),(2,1,-1),(0,2,-1),(1,0,-1)]
def monos(T,n):
    out=[]
    for i,j,s in SIGNS:
        b=sum(T[j])
        for e in range(3): out.append((('e1',i,e,j),s,(T[i][e]+b)%n))
        for pi,(u,v) in enumerate(((0,1),(0,2),(1,2))): out.append((('e2',i,pi,j),s,(T[i][u]+T[i][v]+b)%n))
    return out
def partition(T,n):
    g={}
    for lab,s,pos in monos(T,n):
        g.setdefault(pos%(n//2),[]).append((lab,s,pos>=n//2))
    for grp in g.values():   # check antipodal balance
        assert sum(s*(-1 if hi else 1) for _,s,hi in grp)==0
    return frozenset(frozenset(l for l,_,_ in grp) for grp in g.values())
def relabel(part,perm,inner):
    def f(l):
        kind,i,e,j=l
        if kind=='e1': e2=inner[i][e]
        else:
            pr=((0,1),(0,2),(1,2))[e]; q=tuple(sorted((inner[i][pr[0]],inner[i][pr[1]]))); e2=((0,1),(0,2),(1,2)).index(q)
        return (kind,perm[i],e2,perm[j])
    return tuple(sorted(tuple(sorted(f(l) for l in grp)) for grp in part))
P3=list(itertools.permutations(range(3)))
seen={}
for n in (16,32,64):
    types=set()
    for cfg in lines(n):
        T=[sorted(t) for t in cfg]
        part=partition(T,n)
        types.add(min(relabel(part,perm,inner) for perm in P3 for inner in itertools.product(P3,repeat=3)))
    new=len(types-set().union(*seen.values())) if seen else len(types)
    seen[n]=types
    print(f"n={n}: configurations {len(lines(n)) if n<64 else 'all'}, cancellation types {len(types)}, new at this level {new}")
