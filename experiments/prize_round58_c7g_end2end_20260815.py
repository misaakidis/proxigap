"""End-to-end check of Lemma C.5 with the C_g family: build the RS code, the word f, and count
the actual list.  Cell: p=193, L = mu_64 (smooth), s = 64 (so M = n/s = 1), rho = 1/4, k = 16."""
from itertools import combinations

def prim(p):
    m,d,f=p-1,2,[]
    while d*d<=m:
        if m%d==0:
            f.append(d)
            while m%d==0: m//=d
        d+=1
    if m>1: f.append(m)
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in f): return g

def polymul(a,b,p):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r

def run(p,n,s,g,rho_den,verbose=True):
    M=n//s; k=n//rho_den//1; k=int(n/rho_den)          # k = rho*n
    z=pow(prim(p),(p-1)//n,p); L=[pow(z,i,p) for i in range(n)]
    zs=pow(z,M,p); G=[pow(zs,i,p) for i in range(s)]   # image of psi: x -> x^M
    zg=pow(zs,s//g,p)
    cosets=[];seen=set()
    for x in G:
        if x in seen: continue
        o=tuple(sorted(x*pow(zg,t,p)%p for t in range(g)))
        seen|=set(o); cosets.append(o)
    rs=rho_den and int(k/M)                            # r must satisfy (r-g)M < k <= rM
    a=g-1; j=(rs)//g; r=a+j*g
    assert (r-g)*M < k <= r*M, ((r-g)*M,k,r*M)
    A=list(cosets[-1][:a]); avail=cosets[:-1]
    # lambda_i = e_i(A) for i = 1..g-1  ->  Vhat_S top g coefficients = those of Vhat_A
    VA=[1]
    for al in A: VA=polymul(VA,[(-al)%p,1],p)          # coeffs low->high
    # f(x) = sum_{i=0}^{g-1} (-1)^i lambda_i x^{(r-i)M}; equivalently x^{jgM} * Vhat_A(x^M)
    fcoef={}
    for i,c in enumerate(VA):                          # VA[i] is coeff of Y^i, Y = x^M
        if c: fcoef[(j*g+i)*M]=c
    def ev(coef,x):
        return sum(c*pow(x,d,p) for d,c in coef.items())%p
    fvals=[ev(fcoef,x) for x in L]
    fam=[]
    for pick in combinations(range(len(avail)),j):
        S=list(A)
        for idx in pick: S.extend(avail[idx])
        fam.append(S)
    # u_S = Vhat_S(x^M) - f ; check deg <= (r-g)M < k  and  agreement = r*M points
    dists=set(); degs=set(); words=set()
    for S in fam:
        V=[1]
        for al in S: V=polymul(V,[(-al)%p,1],p)
        # u_S := f - Vhat_S(x^M), so that f - u_S = Vhat_S(x^M) vanishes exactly on S's fibre
        uc=dict(fcoef)
        for i,c in enumerate(V):
            if c: uc[i*M]=(uc.get(i*M,0)-c)%p
        uc={d:c for d,c in uc.items() if c}
        degs.add(max(uc) if uc else -1)
        uv=[ev(uc,x) for x in L]
        words.add(tuple(uv))
        dists.add(sum(1 for i in range(n) if uv[i]!=fvals[i]))
    ok_deg=max(degs)<k
    print(f"  p={p} n={n} s={s} M={M} g={g} k={k} rho=1/{rho_den} | r={r} a={a} j={j}")
    print(f"    |F| = C({len(avail)},{j}) = {len(fam)}   distinct codewords: {len(words)}")
    print(f"    max deg(u_S) = {max(degs)}  (< k = {k}: {ok_deg})   window ({r-g}M,{r}M] ni k: True")
    print(f"    Hamming distances Delta(f,u_S): {sorted(dists)}  ->  relative {sorted(d/n for d in dists)}")
    print(f"    predicted 1 - r/s = {1-r/s}   [= delta_min - (rM-k+1)/n = {(1-k/n+1/n)-(r*M-k+1)/n}]")
    print(f"    ==> |Lambda(C, {1-r/s}, f)| >= {len(words)}   MATCHES Lemma C.5: "
          f"{len(words)==len(fam) and set(dists)=={n-r*M} and ok_deg}")
    print()

run(193,64,64,4,4)
run(193,64,64,8,4)
run(769,128,128,8,4)
run(257,64,64,4,2)
