"""273-A' done correctly: the LIST is the number of DISTINCT CODEWORDS, not of agreement sets.
(The first run's maxima 21/7/1 were C(7,5)/C(7,6)/C(7,7): one codeword at distance 1, counted many
times -- exactly R133's 'the maximum is the trivial ceiling attained on the code'.)"""
import numpy as np
from itertools import combinations
from math import comb

def mu(p,n):
    for a in range(2,p):
        if pow(a,n,p)==1 and all(pow(a,d,p)!=1 for d in range(1,n)): return [pow(a,i,p) for i in range(n)]

def polycoef(T,p):
    c=np.zeros(len(T)+1,dtype=np.int64); c[0]=1; deg=0
    for t in T:
        new=np.zeros(deg+2,dtype=np.int64); new[1:deg+2]=c[:deg+1]
        new[:deg+1]=(new[:deg+1]-t*c[:deg+1])%p; c=new; deg+=1
    return c%p

def proj(p,d):
    out=[]
    for lead in range(d):
        f=d-lead-1
        if f==0:
            v=np.zeros(d,dtype=np.int64); v[lead]=1; out.append(v[None,:]); continue
        tail=np.indices((p,)*f).reshape(f,-1).T
        b=np.zeros((tail.shape[0],d),dtype=np.int64); b[:,lead]=1; b[:,lead+1:]=tail; out.append(b)
    return np.vstack(out)

def interp(S, wvals, k, p):
    """unique poly of deg<k through (x, w(x)) for the first k points of S; None if S inconsistent"""
    A=np.array([[pow(x,j,p) for j in range(k)]+[wvals[x]] for x in S],dtype=np.int64)%p
    r=0; piv=[]
    for c in range(k):
        pr=next((i for i in range(r,A.shape[0]) if A[i,c]%p),None)
        if pr is None: continue
        A[[r,pr]]=A[[pr,r]]; A[r]=A[r]*pow(int(A[r,c]),p-2,p)%p
        for i in range(A.shape[0]):
            if i!=r and A[i,c]%p: A[i]=(A[i]-A[i,c]*A[r])%p
        piv.append(c); r+=1
    for i in range(r,A.shape[0]):
        if A[i,k]%p: return None
    co=[0]*k
    for i,c in enumerate(piv): co[c]=int(A[i,k])
    return tuple(co)

def word_from_W(Wv,L,p,n,nk):
    """any w with syndromes W_r = sum_x w(x) x^r for r=1..nk (rest set to 0); lists are translates"""
    Wfull=np.zeros(n,dtype=np.int64); Wfull[1:nk+1]=Wv                       # W_0=0, W_{nk+1..}=0
    ninv=pow(n,p-2,p)
    w={}
    for i,x in enumerate(L):
        xi=pow(x,p-2,p); s=0
        for r in range(n): s=(s+Wfull[r]*pow(xi,r,p))%p
        w[x]=s*ninv%p
    return w

def run(p,n,k,a):
    L=mu(p,n); m=n-k-a; nk=n-k
    Ts=list(combinations(L,m)); C=np.array([polycoef(T,p) for T in Ts],dtype=np.int64)
    W=proj(p,nk); best=0; arg=None; nfilt=0
    CH=max(1,4_000_000//len(Ts))
    for s in range(0,len(W),CH):
        Wc=W[s:s+CH]; ok=np.ones((Wc.shape[0],len(Ts)),bool)
        for l in range(a): ok &= ((Wc[:,l:l+m+1]@C.T)%p==0)
        cnt=ok.sum(1); cand=np.nonzero(cnt>=max(2,best))[0]; nfilt+=len(cand)
        for j in cand:
            Wv=Wc[j]; w=word_from_W(Wv,L,p,n,nk); cw=set()
            for i in np.nonzero(ok[j])[0]:
                S=[x for x in L if x not in Ts[i]]
                q=interp(S,w,k,p)
                if q is not None: cw.add(q)
            if len(cw)>best: best=len(cw); arg=(Wv.copy(),[Ts[i] for i in np.nonzero(ok[j])[0]],cw)
    if arg is None:
        print(f"  p={p:4d} rung a={a}: |cloud|={len(Ts):5d} |P(W)|={len(W):8d}  ->  LIST MAX <= 1 (no W with 2+ agreement sets)"); return 1,None
    Wv,fam,cw=arg
    prods={int(np.prod(np.array(T,dtype=object))%p) for T in fam}
    antip=all(sorted((p-t)%p for t in T)==sorted(T) for T in fam)
    print(f"  p={p:4d} rung a={a}: |cloud|={len(Ts):5d} |P(W)|={len(W):8d} filtered={nfilt:7d}"
          f"  ->  LIST MAX = {best:3d}   [C(n,m)/n = {comb(n,m)/n:5.2f}]"
          f"   #distinct prod(T) = {len(prods)}   antipodal = {antip}   |family|={len(fam)}")
    return best,arg

print("=== 273-A' EXHAUSTIVE over ALL words, n=8 k=4 (rho=1/2), distinct-codeword counts ===")
for p in (41,73,89,97,113):
    for a in (1,2,3): run(p,8,4,a)
    print()

print("=== same test at other rates, exhaustive (n-k = 4 so P(W) stays small) ===")
for (n,k,ps,rungs) in [(16,12,(17,97),(1,2,3)), (32,28,(97,),(1,2))]:
    for p in ps:
        for a in rungs: run(p,n,k,a)
        print()
