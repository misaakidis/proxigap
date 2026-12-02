import sys, random, itertools
sys.path.insert(0, "/home/marios/source/proxigap/experiments")
import o026zzzzx_hole_minor as H
P,N,D,A=H.P,H.N,H.D,H.A_WIN
mu=H.mu_group(); x0=mu[0]; y0=pow(x0,H.M,P); basis=H.locator_basis(x0)
labels=[y for y in sorted({pow(x,H.M,P) for x in mu}) if y!=y0]
polys=[H.polynomial(r) for r in itertools.combinations(labels,D-1)]

def rank(rows,ncol):
    m=[r[:] for r in rows]; rk=0
    for c in range(ncol):
        piv=next((i for i in range(rk,len(m)) if m[i][c]),None)
        if piv is None: continue
        m[rk],m[piv]=m[piv],m[rk]; inv=pow(m[rk][c],-1,P); m[rk]=[v*inv%P for v in m[rk]]
        for i in range(len(m)):
            if i!=rk and m[i][c]:
                f=m[i][c]; m[i]=[(m[i][j]-f*m[rk][j])%P for j in range(ncol)]
        rk+=1
    return rk,m
def nullspace(rows,ncol):
    rk,m=rank(rows,ncol); pivs=[]
    for r in m[:rk]: pivs.append(next(j for j in range(ncol) if r[j]))
    free=[j for j in range(ncol) if j not in pivs]; out=[]
    for f in free:
        v=[0]*ncol; v[f]=1
        for r,pc in zip(m[:rk],pivs): v[pc]=(-r[f])%P
        out.append(v)
    return out
# linear map word -> 9x6 matrix (as list of columns), via unit vectors
unitcols=[]
for i,x in enumerate(mu):
    w={y:0 for y in mu}; w[x]=1; unitcols.append(H.columns(mu,w,basis))
def C(word):  # word: list over mu index
    out=[[0]*A for _ in range(D)]
    for i,v in enumerate(word):
        if v:
            for c in range(D):
                for r in range(A): out[c][r]=(out[c][r]+v*unitcols[i][c][r])%P
    return out
def profile(L,R):
    ranks=[rank([[ (L[c][r]+g*R[c][r])%P for c in range(D)] for r in range(A)],D)[0] for g in range(P)]
    nr=max(ranks); jumps=sum(1 for q in ranks if q<nr)
    hits=0; gs=set(); ca=0
    for v in polys:
        g=H.parameter_of(H.apply_columns(L,v),H.apply_columns(R,v))
        if g=="ALL": ca+=1
        elif isinstance(g,int): hits+=1; gs.add(g)
    # base locus dim
    base=len(nullspace([[L[c][r] for c in range(D)] for r in range(A)]+[[R[c][r] for c in range(D)] for r in range(A)],D))
    return dict(normal_rank=nr,kappa=D-nr,base=base,jumps=jumps,hits=hits,distinct=len(gs),ca=ca)

def singular_line(kvecs,rng):
    # kvecs: list of polynomial kernel vectors, each a list of coefficient vectors (degree eps) in F^6
    # unknowns: u (64), w (64). conditions: sum_j gamma^j (C(u) v_j + C(w) v_{j-1}) = 0
    rows=[]
    for vs in kvecs:
        e=len(vs)-1
        for j in range(e+2):
            for r in range(A):
                row=[0]*(2*N)
                for i in range(N):
                    if j<=e:
                        row[i]=sum(unitcols[i][c][r]*vs[j][c] for c in range(D))%P
                    if j>=1:
                        row[N+i]=sum(unitcols[i][c][r]*vs[j-1][c] for c in range(D))%P
                rows.append(row)
    ns=nullspace(rows,2*N)
    coeff=[rng.randrange(P) for _ in ns]
    sol=[sum(c*v[k] for c,v in zip(coeff,ns))%P for k in range(2*N)]
    return C(sol[:N]),C(sol[N:]),len(ns)

rng=random.Random(5)
print("random lines:", [profile(C([rng.randrange(P) for _ in range(N)]),C([rng.randrange(P) for _ in range(N)])) for _ in range(2)])
crng=random.Random(0)
coarse_labels=sorted({pow(x,2*H.M,P) for x in mu})
for s in range(3):
    eu={y:crng.randrange(P) for y in coarse_labels}; ew={y:crng.randrange(P) for y in coarse_labels}
    L=C([(x-x0)*eu[pow(x,2*H.M,P)]%P for x in mu]); R=C([(x-x0)*ew[pow(x,2*H.M,P)]%P for x in mu])
    print("carrier",s,profile(L,R))
for eps in ([1],[1,1],[1,1,1],[2],[2,2],[1,2],[0,1]):
    for trial in range(2):
        kv=[[[rng.randrange(P) for _ in range(D)] for _ in range(e+1)] for e in eps]
        L,R,dim=singular_line(kv,rng)
        print("eps",eps,"soln dim",dim,profile(L,R))
