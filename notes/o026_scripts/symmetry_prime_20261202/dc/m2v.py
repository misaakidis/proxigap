import itertools, numpy as np, sys
p=33554273; n=int(sys.argv[1]); k=3
g=next(pow(a,(p-1)//n,p) for a in range(2,p) if pow(pow(a,(p-1)//n,p),n//2,p)==p-1)
mu=[pow(g,i,p) for i in range(n)]
def poly(rs):
    f=[1]
    for r in rs:
        f=[0]+f
        for i in range(len(f)-1): f[i]=(f[i]-r*f[i+1])%p
    return f
Us=list(itertools.combinations(range(n),k)); L=np.array([poly([mu[i] for i in U]) for U in Us],dtype=np.int64)  # monic, deg 3: coeffs c0..c3
def mm(A,v):
    lo=v&0x1FFF; hi=v>>13
    return ((A@lo)%p+((A@hi)%p)*8192)%p
S=[set(U) for U in Us]; hits=[]; pairs=0
for i in range(len(Us)):
    a=[int(x) for x in L[i]]
    for j in range(i+1,len(Us)):
        if S[i]&S[j]: continue
        pairs+=1; b=[int(x) for x in L[j]]
        # annihilator of span(a,b) in F^4: functionals f with f.a=f.b=0: basis via 2x2 minors (Plucker)
        # f1 = (minor pattern) use: f = e_r x e_s style: for cols (q,r,s): f_q = a_r b_s - a_s b_r etc.
        def ann(q,r,s):
            f=[0,0,0,0]
            f[q]=(a[r]*b[s]-a[s]*b[r])%p; f[r]=(a[s]*b[q]-a[q]*b[s])%p; f[s]=(a[q]*b[r]-a[r]*b[q])%p
            return np.array(f,dtype=np.int64)
        f1=ann(0,1,2); f2=ann(1,2,3); f3=ann(0,1,3)
        z=(mm(L,f1)==0)&(mm(L,f2)==0)&(mm(L,f3)==0)
        cnt=int(z.sum())-2
        if cnt>0: hits.append((Us[i],Us[j],[Us[t] for t in np.nonzero(z)[0] if t not in (i,j)]))
print(f"n={n}: disjoint pairs {pairs}, pencils with extra split members {len(hits)}")
for h in hits[:6]: print("  ",h)
