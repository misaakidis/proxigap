# Classify the K=3 even cubic lines (three disjoint 3-subsets of mu_n with collinear cubic locators) by dihedral symmetry:
# the stabilizer of the set of three triples under rotations e -> e+b and reflections e -> c-e; record rotation orders
# (half-turn n/2, quarter-turn n/4, ...) and whether a reflection fixes one triple and swaps two ("mirror").
import numpy as np, itertools, sys
from collections import Counter
def prim(p,n):
    for g in range(2,p):
        z=pow(g,(p-1)//n,p)
        if pow(z,n//2,p)!=1: return z
def lines(n,p=2147483777):
    z=prim(p,n); Z=np.array([pow(z,i,p) for i in range(n)],dtype=np.int64)
    tr=np.array(list(itertools.combinations(range(n),3)),dtype=np.int64); x=Z[tr]
    P=np.stack([(x[:,0]+x[:,1]+x[:,2])%p,(x[:,0]*x[:,1]%p+x[:,0]*x[:,2]%p+x[:,1]*x[:,2]%p)%p,x[:,0]*x[:,1]%p*x[:,2]%p],1)
    reps=[i for i,t in enumerate(tr.tolist()) if t[0]==0]
    out=set()
    for r in reps:
        sel=np.nonzero(~np.isin(tr,tr[r]).any(1))[0]; d=(P[sel]-P[r])%p
        piv=np.where(d[:,0]!=0,0,np.where(d[:,1]!=0,1,2)); v=d[np.arange(len(d)),piv]
        inv=np.ones_like(v); b=v.copy(); e=p-2
        while e:
            if e&1: inv=inv*b%p
            b=b*b%p; e>>=1
        dn=d*inv[:,None]%p
        key=[tuple(k) for k in np.column_stack([piv,dn]).tolist()]
        g={}
        for j,k in zip(sel,key): g.setdefault(k,[]).append(int(j))
        for js in g.values():
            for a,b2 in itertools.combinations(js,2):
                A,B,C=set(tr[r].tolist()),set(tr[a].tolist()),set(tr[b2].tolist())
                if not (B&C): out.add(frozenset([frozenset(A),frozenset(B),frozenset(C)]))
    return out
def stab(cfg,n):
    rot=[b for b in range(1,n) if {frozenset((x+b)%n for x in T) for T in cfg}==set(cfg)]
    mir=[];refl=[]
    for c in range(n):
        img={T:frozenset((c-x)%n for x in T) for T in cfg}
        if set(img.values())==set(cfg):
            refl.append(c)
            if sum(img[T]==T for T in cfg)==1: mir.append(c)
    return rot,refl,mir
for n in (16,32,64):
    L=lines(n); C=Counter(); ex={}
    for cfg in L:
        rot,refl,mir=stab(cfg,n)
        k=(tuple(sorted({n//np.gcd(b,n) for b in rot})), 'mirror' if mir else ('refl' if refl else '-'))
        C[k]+=1; ex.setdefault(k,sorted(tuple(sorted(T)) for T in cfg))
    print(f"n={n}: {len(L)} configurations; (rotation orders, reflection type): count, example")
    for k,v in sorted(C.items(),key=lambda t:-t[1]): print("   ",v,k,ex[k])

print("--- antipodal pairs (fold-degenerate triples) per configuration, and what the third triple looks like")
for n in (16,32,64):
    L=lines(n); C=Counter(); ex={}
    for cfg in L:
        anti=[T for T in cfg if any(((x+n//2)%n) in T for x in T)]
        free=[T for T in cfg if T not in anti]
        k=len(anti)
        if k==2:
            T=sorted(free[0]); sq=sorted({(2*x)%n for x in T})
            (a,),(b,)=[[x for x in A if ((x+n//2)%n) in A][:1] for A in anti]
            cs=[[x for x in A if ((x+n//2)%n) not in A][0] for A in anti]
            # the free triple's squares z and the two folded points a^2, b^2 and the singles c, d
            k=(2, 'free triple squares distinct' if len(sq)==3 else 'free triple has a square collision')
        C[k]+=1; ex.setdefault(k,sorted(tuple(sorted(T)) for T in cfg))
    print(f"n={n}: {dict(C)}  examples {ex}")
