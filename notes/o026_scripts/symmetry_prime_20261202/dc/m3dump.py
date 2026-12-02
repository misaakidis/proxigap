import itertools, numpy as np, random, sys
p=33554273; n=16; m=int(sys.argv[1]); k=m+1; D=m+2; samples=int(sys.argv[2])
g=next(pow(a,(p-1)//n,p) for a in range(2,p) if pow(pow(a,(p-1)//n,p),n//2,p)==p-1)
mu=[pow(g,i,p) for i in range(n)]
def poly(rs):
    f=[1]
    for r in rs:
        f=[0]+f
        for i in range(len(f)-1): f[i]=(f[i]-r*f[i+1])%p
    return f
Us=list(itertools.combinations(range(n),k)); L=np.array([poly([mu[i] for i in U]) for U in Us],dtype=np.int64)
def mm(A,v):
    lo=v&0x1FFF; hi=v>>13
    return ((A@lo)%p+((A@hi)%p)*8192)%p
def null(rows):
    M=[list(map(int,r)) for r in rows]; nc=len(M[0]); rk=0; piv=[]
    for c in range(nc):
        q=next((i for i in range(rk,len(M)) if M[i][c]%p),None)
        if q is None: continue
        M[rk],M[q]=M[q],M[rk]; inv=pow(M[rk][c],-1,p); M[rk]=[v*inv%p for v in M[rk]]
        for i in range(len(M)):
            if i!=rk and M[i][c]%p:
                f=M[i][c]; M[i]=[(M[i][j]-f*M[rk][j])%p for j in range(nc)]
        piv.append(c); rk+=1
    out=[]
    for fc in [c for c in range(nc) if c not in piv]:
        v=[0]*nc; v[fc]=1
        for r,pc in zip(M[:rk],piv): v[pc]=(-r[fc])%p
        out.append(np.array(v,dtype=np.int64))
    return out
EV=np.array([[pow(x,j,p) for j in range(D)] for x in mu],dtype=np.int64)
def degenerate(F):   # some nonzero functional in span(F) supported on <= m-1 points
    for P in itertools.combinations(range(n),m-1):
        rows=[list(F[0]),list(F[1])]+[list(EV[i]) for i in P]
        # rank < m+1 ?
        Mx=[list(map(int,r)) for r in rows]; rk=0
        for c in range(D):
            q=next((i for i in range(rk,len(Mx)) if Mx[i][c]%p),None)
            if q is None: continue
            Mx[rk],Mx[q]=Mx[q],Mx[rk]; inv=pow(Mx[rk][c],-1,p); Mx[rk]=[v*inv%p for v in Mx[rk]]
            for i in range(len(Mx)):
                if i!=rk and Mx[i][c]%p:
                    f=Mx[i][c]; Mx[i]=[(Mx[i][j]-f*Mx[rk][j])%p for j in range(D)]
            rk+=1
        if rk<m+1: return True
    return False
def stabilised(fam):
    for u in range(1,n,2):
        for c in range(n):
            if u==1 and c==0: continue
            img=[frozenset((u*x+c)%n for x in A) for A in fam]
            if set(img)==set(fam): return (u,c)
    return None
rng=random.Random(5); seen=set(); hits=0; sym=0; nondeg=0; unexpl=[]; allfam=[]
for _ in range(samples):
    idx=rng.sample(range(len(Us)),m)
    if any(len(set(Us[a])&set(Us[b]))>m-2 for a,b in itertools.combinations(idx,2)): continue
    F=null([L[i] for i in idx])
    if len(F)!=2: continue
    z=(mm(L,F[0])==0)&(mm(L,F[1])==0); mem=list(np.nonzero(z)[0])
    if len(mem)<=m: continue
    key=frozenset(mem)
    if key in seen: continue
    seen.add(key)
    if degenerate(F): continue
    nondeg+=1
    fam=[frozenset(Us[t]) for t in mem]
    s=stabilised(fam)
    allfam.append(([sorted(A) for A in fam], s))
    if s: sym+=1
    elif len(unexpl)<5: unexpl.append([sorted(A) for A in fam])
print(f"m={m}: non-degenerate pencils with > m near-CA sets: {nondeg} distinct; holomorph-stabilised: {sym}")
for u in unexpl: print("  unexplained:",u)

import json
json.dump(allfam, open(f"fam_m{m}.json","w"))
