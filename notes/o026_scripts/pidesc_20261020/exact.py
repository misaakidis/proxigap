"""Exact D(T) = s_lambda(zeta^T) for R = [0,t+2) minus {alpha, alpha+delta} (lambda = (2^p, 1^q), p = t+1-beta, q = delta-1;
s_lambda = e_{p+q} e_p - e_{p+q+1} e_{p-1}) in Z[zeta_N] (power basis, zeta^{N/2} = -1), vectorised; exact pi-adic valuation by
repeated division by pi = 1 - zeta; nu(T); runs pidesc on the same T and checks v_pi(D) = v_cert - nu(T) wherever certified."""
import numpy as np, itertools, subprocess, sys, math, random
def esyms(N, P):                      # P: (nT, t) exponents; returns E (t+1, nT, h)
    h=N//2; nT,t=P.shape; E=np.zeros((t+1,nT,h),dtype=np.int64); E[0,:,0]=1; ar=np.arange(nT)
    for i in range(t):
        x=P[:,i]
        for k in range(i+1,0,-1):
            src=E[k-1]; add=np.zeros((nT,h),dtype=np.int64)
            for j in range(h):
                e=(j+x)%N; sg=np.where(e>=h,-1,1); add[ar,e%h]+=sg*src[:,j]
            E[k]+=add
    return E
def zmul(a,b,h):
    r=np.zeros_like(a)
    for i in range(h):
        for j in range(h):
            k=i+j
            if k>=h: r[:,k-h]-=a[:,i]*b[:,j]
            else: r[:,k]+=a[:,i]*b[:,j]
    return r
def vpi(A, cap=10**6):
    A=A.copy(); n,h=A.shape; v=np.zeros(n,dtype=np.int64); alive=np.any(A!=0,axis=1); v[~alive]=-1
    while alive.any():
        s=A[alive].sum(axis=1); div=(s%2==0)
        idx=np.nonzero(alive)[0]; nd=idx[~div]; alive[nd]=False
        idx=idx[div]
        if len(idx)==0: break
        a=A[idx]; b0=(a[:,0]-a[:,1:].sum(axis=1))//2
        b=np.cumsum(np.concatenate([b0[:,None],a[:,1:]],axis=1),axis=1)
        A[idx]=b; v[idx]+=1
    return v
def minor(E,t,alpha,delta,h):
    beta=alpha+delta; p=t+1-beta; q=delta-1
    g=lambda k: E[k] if 0<=k<=t else np.zeros_like(E[0])
    return zmul(g(p+q),g(p),h)-zmul(g(p+q+1),g(p-1),h)
def nuT(P):
    nT,t=P.shape; s=np.zeros(nT,dtype=np.int64)
    for a in range(t):
        for b in range(a+1,t):
            d=P[:,b]-P[:,a]; s+=d&-d
    return s
def certify(m,R,masks):
    out=subprocess.run(['./pidesc',str(m),str(R)],input='\n'.join(map(str,masks))+'\n',capture_output=True,text=True).stdout.split('\n')
    rows=[list(map(int,l.split())) for l in out if l.strip()]
    return np.array(rows,dtype=np.int64)   # cols: mask, (lb,ex) for d=0..m
