# kernel analysis of the hit sets whose reduced system has a kernel of dimension >= 2 (no vector emitted by refl.c)
import sys, glob
out=sys.argv[1]; hd=open(out).read().split(); n,M,q,g,k0,dfix,mid=map(int,hd[:7]); rep=list(map(int,hd[7:]))
N=n//2; D=N-M; mp=n//M//2-1; z=[pow(g,a,q) for a in range(n)]; x=z[M//2]; zj=pow(x,mp,q); kap=z[k0%n]
lam=pow(pow(kap,N,q)*pow(x,mp,q)%q,q-2,q); nc=dfix+2
def row(a):
    w=pow(z[a],M,q); chi=pow(z[a],N,q)
    r0=chi*sum(pow(x,i,q)*pow(w,mp-i,q) for i in range(mp+1))%q; r1=chi*(pow(w,mp,q)+zj)%q
    r=[(pow(z[a],k,q)+lam*pow(kap,k,q)*pow(z[a],D-k,q))%q for k in range(D//2)]
    if mid: r.append(pow(z[a],D//2,q))
    return r+[(-r1)%q,(-r0)%q]
def kernel(rows):
    B=[]; piv=[]
    for r in rows:
        r=r[:]
        for b,p in zip(B,piv):
            f=r[p]
            if f: r=[(u-f*v)%q for u,v in zip(r,b)]
        p=next((c for c in range(nc) if r[c]),None)
        if p is None: continue
        iv=pow(r[p],q-2,q); r=[u*iv%q for u in r]
        for t in range(len(B)):
            f=B[t][p]
            if f: B[t]=[(u-f*v)%q for u,v in zip(B[t],r)]
        B.append(r); piv.append(p)
    K=[]
    for f in range(nc):
        if f in piv: continue
        u=[0]*nc; u[f]=1
        for b,p in zip(B,piv): u[p]=(-b[f])%q
        K.append(u)
    return K
tot=0; bad=0
for fn in glob.glob(out+".*"):
    for ln in open(fn):
        t=ln.split()
        if t[1]!='1': continue
        mask=int(t[0],16); tot+=1; K=kernel([row(rep[i]) for i in range(len(rep)) if mask>>i&1])
        odd=False
        for u in K:
            c=[0]*(D+1)
            for k in range(D//2): c[k]=u[k]; c[D-k]=u[k]*lam%q*pow(kap,k,q)%q
            if mid: c[D//2]=u[D//2]
            if any(c[i] for i in range(1,D+1,2)): odd=True
        bad+=odd
        if odd or tot<=3: print("  multi set",hex(mask),"kernel dim",len(K),"gamma-direction",[u[dfix] for u in K],"last",[u[dfix+1] for u in K],"odd coefficients present:",odd)
print("multi sets",tot,"with a non-even kernel vector",bad)
