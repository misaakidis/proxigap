exec(open("relexact.py").read().split("for fam,s in fams[:8]:")[0])
def stab(fam_sets):
    for u in range(1,n,2):
        for c0 in range(n):
            if u==1 and c0==0: continue
            if {frozenset((u*x+c0)%n for x in A) for A in fam_sets}==set(fam_sets): return (u,c0)
    return None
stats={"sym":0,"cone_over_sym":0,"cone_other":0,"full4_2integral":0,"full4_other":0,"skip":0}
denoms=set(); examples=[]
for fam,s in fams:
    if s: stats["sym"]+=1; continue
    rels=[relation(fam,u) for u in odd]
    if any(r is None for r in rels): stats["skip"]+=1; continue
    coeffs=[[ratrec(x,p) for x in solve(V,[rels[j][i] for j in range(8)])] for i in range(4)]
    for cs in coeffs:
        for c in cs:
            if c is not None: denoms.add(c.denominator)
    support=[i for i in range(4) if any(c for c in coeffs[i])]
    sets=[frozenset(fam[i]) for i in support]
    if len(support)==3:
        core=frozenset.intersection(*sets)
        red=[A-core for A in sets]
        if core and stab(red): stats["cone_over_sym"]+=1
        else:
            stats["cone_other"]+=1
            if len(examples)<4: examples.append(("3-term",[sorted(A) for A in sets],sorted(core)))
    else:
        if all(c is not None and (c.denominator & (c.denominator-1))==0 for cs in coeffs for c in cs): stats["full4_2integral"]+=1
        else: stats["full4_other"]+=1
        if len(examples)<8: examples.append(("4-term",fam, sorted(frozenset.intersection(*[frozenset(A) for A in fam]))))
print(stats); print("denominators seen:", sorted(denoms))
for e in examples: print("  ",e)
