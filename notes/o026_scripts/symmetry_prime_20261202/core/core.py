"""Test filter-fold-listen at n=128, M=8, a=M+1=9 over F_65537 (syndrome-space model)."""
import numpy as np, itertools, random, sys
p=65537; n=128; k=64; W=n-k; M=8; a=M+1; t=W-a; d=(t-(M-1))//M   # t=55, d=6
assert t==55 and d==6
g=pow(3,(p-1)//n,p); mu=[pow(g,i,p) for i in range(n)]
NC=n//M; coarse=[pow(g,M*i,p) for i in range(NC)]
rng=random.Random(1)
def syn(word):  # s_j = sum_x w(x) x^j, j=1..W
    s=np.zeros(W+M*d+M+2,dtype=np.int64)  # only first W meaningful
    return np.array([sum(word[i]*pow(mu[i],j,p) for i in range(n))%p for j in range(1,W+1)],dtype=np.int64)
X=np.array([[pow(mu[i],j,p) for i in range(n)] for j in range(1,W+1)],dtype=np.int64)  # W x n
def S(word): return (X@np.array(word,dtype=np.int64)%p)%p
def polymul(A,B):
    out=[0]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        for j,y in enumerate(B): out[i+j]=(out[i+j]+x*y)%p
    return out
def Q_of(x0):  # (x^M - x0^M)/(x - x0) = sum_l x0^{M-1-l} x^l
    return [pow(x0,M-1-l,p) for l in range(M)]
def family_matrix(s,x0):
    Q=Q_of(x0)
    # h_m = sum_l Q_l s_{m+l}, s index j=1..W stored at j-1
    def h(m): return sum(Q[l]*int(s[m+l-1]) for l in range(M))%p
    return np.array([[h(m+M*i) for i in range(d+1)] for m in range(1,a+1)],dtype=np.int64)  # a x (d+1)
def pattern_matrix(y0):
    labs=[y for y in coarse if y!=y0]; cols=[]
    for roots in itertools.combinations(labs,d):
        f=[1]
        for r in roots: f=polymul(f,[(-r)%p,1])
        cols.append(f)
    return np.array(cols,dtype=np.int64).T   # (d+1) x 5005
def rank(Mx):
    m=[list(map(int,r)) for r in Mx]; rk=0; nc=len(m[0])
    for c in range(nc):
        piv=next((i for i in range(rk,len(m)) if m[i][c]%p),None)
        if piv is None: continue
        m[rk],m[piv]=m[piv],m[rk]; inv=pow(m[rk][c],-1,p); m[rk]=[v*inv%p for v in m[rk]]
        for i in range(len(m)):
            if i!=rk and m[i][c]%p:
                f=m[i][c]; m[i]=[(m[i][j]-f*m[rk][j])%p for j in range(nc)]
        rk+=1
    return rk
PAT={}
def count(s0,s1,x0):
    y0=pow(x0,M,p)
    if y0 not in PAT: PAT[y0]=pattern_matrix(y0)
    F=PAT[y0]; H0=family_matrix(s0,x0); H1=family_matrix(s1,x0)
    A=(H0@F)%p; B=(H1@F)%p
    nr=max(rank((H0+gm*H1)%p) for gm in (rng.randrange(p) for _ in range(3)))
    # parallel test: all 2x2 minors A_i B_j - A_j B_i = 0, B != 0
    ok=np.ones(F.shape[1],dtype=bool)
    for i in range(a):
        ok&=((A[0]*B[i]-A[i]*B[0])%p==0)
        ok&=((A[i]*B[(i+1)%a]-A[(i+1)%a]*B[i])%p==0)
    # robust: verify candidates fully
    gammas=set(); ca=0
    for c in np.nonzero(ok)[0]:
        av=A[:,c]; bv=B[:,c]
        if not bv.any():
            if not av.any(): ca+=1
            continue
        i=int(np.nonzero(bv)[0][0]); gm=(-int(av[i])*pow(int(bv[i]),-1,p))%p
        if np.all((av+gm*bv)%p==0): gammas.add(gm)
    return nr,len(gammas),ca
def matched(x0,c):  # word (x-x0) A(x^M) x^c with random envelope A on coarse circle
    env={y:rng.randrange(p) for y in coarse}
    return [((x-x0)%p)*env[pow(x,M,p)]%p*pow(x,c,p)%p for x in mu]
