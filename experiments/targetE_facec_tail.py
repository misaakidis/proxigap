import itertools, sympy
from collections import Counter, defaultdict
import numpy as np

def analyze(p,s):
    g=sympy.primitive_root(p); zeta=pow(g,(p-1)//s,p)
    mu=[pow(zeta,k,p) for k in range(s)]
    rep={}
    for a in mu:
        c=(a*a)%p
        if c not in rep: rep[c]=a
    muh=list(rep.keys())                      # h = s/2 elements
    signs=list(itertools.product([1,-1],repeat=3))
    triples=[]                                # (sumc, hist(Counter of 8 signed sums), msort)
    for (c1,c2,c3) in itertools.product(muh,repeat=3):
        r1,r2,r3=rep[c1],rep[c2],rep[c3]
        hist=Counter(((e[0]*r1+e[1]*r2+e[2]*r3)%p) for e in signs)
        triples.append(((c1+c2+c3)%p, hist, tuple(sorted((c1,c2,c3)))))
    groups=defaultdict(list)
    for i,(sc,_,_) in enumerate(triples): groups[sc].append(i)
    R_diag=0; R_off=0; Soff=[]
    for sc,idxs in groups.items():
        for i in idxs:
            hi=triples[i][1]; mi=triples[i][2]
            for j in idxs:
                hj=triples[j][1]; mj=triples[j][2]
                S=sum(hi[v]*hj.get(v,0) for v in hi)
                if mi==mj: R_diag+=S
                else:
                    R_off+=S
                    if S>0: Soff.append(S)
    R3=R_diag+R_off
    Soff=np.array(sorted(Soff,reverse=True))
    # tail concentration of the off-diagonal (excess-carrying) part
    tot=Soff.sum()
    def topfrac(k):
        return Soff[:k].sum()/tot if tot>0 else 0
    n=len(Soff)
    return dict(p=p,s=s,R3=R3,R3s3=R3/s**3,R_diag=R_diag,R_off=R_off,
                Roff_s3=R_off/s**3, n_offpairs=n, maxS=int(Soff[0]) if n else 0,
                top0=topfrac(max(1,n//1000)), top1=topfrac(max(1,n//100)),
                top10=topfrac(max(1,n//10)), meanS=tot/n if n else 0)

print("ℓ² tail check: is the bad-prime excess a few heavy off-diagonal pairs (condensate) or spread?")
print(f"{'p':>6} {'R3/s3':>7} {'Rdiag/s3':>9} {'Roff/s3':>8} {'#offpairs':>10} {'maxS':>6} {'meanSoff':>9} {'top0.1%':>8} {'top1%':>7} {'top10%':>7}")
for p in [4289, 4801, 4673, 2113, 7937]:   # s=64; 7937 is the BAD prime, rest good
    d=analyze(p,64)
    print(f"{d['p']:>6} {d['R3s3']:>7.3f} {d['R_diag']/64**3:>9.3f} {d['Roff_s3']:>8.3f} {d['n_offpairs']:>10} {d['maxS']:>6} {d['meanS']:>9.2f} {d['top0']*100:>7.1f}% {d['top1']*100:>6.1f}% {d['top10']*100:>6.1f}%")
