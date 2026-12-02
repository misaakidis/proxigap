import json
fams=json.load(open("fam_m3.json")); n=16
def setup(p):
    g=next(pow(a,(p-1)//n,p) for a in range(2,p) if pow(pow(a,(p-1)//n,p),n//2,p)==p-1)
    return [pow(g,i,p) for i in range(n)]
def poly(rs,p):
    f=[1]
    for r in rs:
        f=[0]+f
        for i in range(len(f)-1): f[i]=(f[i]-r*f[i+1])%p
    return f
def left_null(rows,p):   # c with sum c_i rows_i = 0 : solve transpose
    k=len(rows); m=len(rows[0])
    M=[[rows[i][j] for i in range(k)] for j in range(m)]   # m x k
    rk=0; piv=[]
    for c in range(k):
        q=next((i for i in range(rk,m) if M[i][c]%p),None)
        if q is None: continue
        M[rk],M[q]=M[q],M[rk]; inv=pow(M[rk][c],-1,p); M[rk]=[v*inv%p for v in M[rk]]
        for i in range(m):
            if i!=rk and M[i][c]%p:
                f=M[i][c]; M[i]=[(M[i][j]-f*M[rk][j])%p for j in range(k)]
        piv.append(c); rk+=1
    free=[c for c in range(k) if c not in piv]
    out=[]
    for fc in free:
        v=[0]*k; v[fc]=1
        for r,pc in zip(M[:rk],piv): v[pc]=(-r[fc])%p
        out.append(v)
    return out
def analyse(p):
    mu=setup(p); log={x:i for i,x in enumerate(mu)}
    res=[]
    for fam,s in fams:
        rows=[poly([mu[i] for i in U],p) for U in fam]
        ns=left_null(rows,p)
        if len(ns)!=1: res.append(("nullity",len(ns))); continue
        c=ns[0]; c0=next(x for x in c if x)
        ratios=[x*pow(c0,-1,p)%p for x in c]
        expo=[log.get(r) for r in ratios]
        res.append(tuple(expo))
    return res
r1=analyse(33554273); r2=analyse(998244353)
roots=sum(1 for e in r1 if isinstance(e,tuple) and all(x is not None for x in e))
print("families:",len(fams)," relation coefficients all in mu_16 (p1):",roots, " same exponents at p2:", sum(1 for a,b in zip(r1,r2) if a==b))
for (fam,s),e in list(zip(fams,r1))[:8]: print(fam, "sym" if s else "   ", "c_i/c_1 = zeta^", e)
