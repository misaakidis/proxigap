"""Coarse instance at excess 2: n'=16, d=6, window rows m=1,2, syndrome length 8. Adversarial forced lines."""
import itertools, random
p=998244353; n=16; d=6; L=d+2
g=pow(3,(p-1)//n,p); mu=[pow(g,i,p) for i in range(n)]
def poly(roots):
    f=[1]
    for r in roots:
        f=[0]+f
        for i in range(len(f)-1): f[i]=(f[i]-r*f[i+1])%p
    return f
pats=[(E,poly([mu[i] for i in E])) for E in itertools.combinations(range(n),d)]
anti=[(E,f) for E,f in pats if all(((i+n//2)%n) in E for i in E)]   # unions of antipodal pairs (d even)
print("patterns",len(pats),"antipodal",len(anti))
def row(f,s,m): return sum(f[i]*s[m+i] for i in range(d+1))%p   # s index 0..L-1 ~ j=1..L, rows m=0,1
def nullspace(rows,nc):
    m=[r[:] for r in rows]; rk=0; piv=[]
    for c in range(nc):
        q=next((i for i in range(rk,len(m)) if m[i][c]),None)
        if q is None: continue
        m[rk],m[q]=m[q],m[rk]; inv=pow(m[rk][c],-1,p); m[rk]=[v*inv%p for v in m[rk]]
        for i in range(len(m)):
            if i!=rk and m[i][c]:
                fct=m[i][c]; m[i]=[(m[i][j]-fct*m[rk][j])%p for j in range(nc)]
        piv.append(c); rk+=1
    free=[c for c in range(nc) if c not in piv]; out=[]
    for fc in free:
        v=[0]*nc; v[fc]=1
        for r,pc in zip(m[:rk],piv): v[pc]=(-r[fc])%p
        out.append(v)
    return out
def forced_line(chosen,rng):
    rows=[]
    for E,f in chosen:
        gm=rng.randrange(p)
        for m in (0,1):
            r=[0]*(2*L)
            for i in range(d+1): r[m+i]=(r[m+i]+f[i])%p; r[L+m+i]=(r[L+m+i]+gm*f[i])%p
            rows.append(r)
    ns=nullspace(rows,2*L)
    c=[rng.randrange(p) for _ in ns]
    v=[sum(ci*x[k] for ci,x in zip(c,ns))%p for k in range(2*L)]
    return v[:L],v[L:],len(ns)
def census(s0,s1):
    bad=0; ca=0; badanti=0
    aset={E for E,_ in anti}
    for E,f in pats:
        a0,a1=row(f,s0,0),row(f,s0,1); b0,b1=row(f,s1,0),row(f,s1,1)
        if b0==0 and b1==0:
            if a0==0 and a1==0: ca+=1
            continue
        if (a0*b1-a1*b0)%p==0:
            bad+=1; badanti+= E in aset
    return bad,badanti,ca
rng=random.Random(2)
for label,pool in (("random patterns",pats),("antipodal patterns",anti)):
    for m in (3,5,7):
        res=[]
        for _ in range(4):
            ch=rng.sample(pool,m); s0,s1,dim=forced_line(ch,rng); res.append(census(s0,s1)+(dim,))
        print(f"{label:20s} forced {m}: (bad, of which antipodal, CA, soln dim)",res)
