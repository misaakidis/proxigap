import itertools, random, sys
import numpy as np
sys.path.insert(0, "experiments")
from collections import defaultdict

def rot(v,a,n):
    a%=n
    return v if a==0 else ((v<<a)|(v>>(n-a)))&((1<<n)-1)
def slot_system(pos,h):
    N=len(pos); cols=[0]*N; Q=0; c=[0]*h
    for i,j,k in itertools.combinations(range(N),3):
        sig=pos[i]+pos[j]+pos[k]; s=sig%h; c[s]+=1
        if sig//h==1: Q^=1<<s
        b=1<<s; cols[i]^=b; cols[j]^=b; cols[k]^=b
    g=sum(1<<s for s in range(h) if (c[s]//2)&1)
    return cols,Q,g,c
def span_has(cols,t):
    basis=[]
    for v in cols:
        for bv in basis: v=min(v,v^bv)
        if v: basis.append(v); basis.sort(reverse=True)
    for bv in basis: t=min(t,t^bv)
    return t==0

H=16
# rebuild collision list
E1=np.zeros(1,np.uint32);E2=np.zeros(1,np.uint32);E3=np.zeros(1,np.uint32);ns=np.zeros(1,np.uint8)
M=np.uint32((1<<H)-1)
def vr(A,a):
    return A.copy() if a%H==0 else ((A<<np.uint32(a))|(A>>np.uint32(H-a)))&M
for u in range(H):
    outs=[]; e1,e2,e3,k=E1,E2,E3,ns
    for m in range(3):
        outs.append((e1,e2,e3,k))
        if m<2:
            e3=e3^vr(e2,u); e2=e2^vr(e1,u); e1=e1^np.uint32(1<<u); k=k+np.uint8(1)
    E1=np.concatenate([o[0] for o in outs]);E2=np.concatenate([o[1] for o in outs])
    E3=np.concatenate([o[2] for o in outs]);ns=np.concatenate([o[3] for o in outs])
coll=np.flatnonzero((E3==0)&(ns>=3)); del E1,E2,E3,ns

def set_solvable(mvec,h):
    """S002-style: doubled cells forced to both lifts; free cells get bits — is the SET system solvable?"""
    n2=2*h
    cells1=[u for u in range(h) if mvec[u]==1]
    cells2=[u for u in range(h) if mvec[u]==2]
    E1s=E2s=E3s=0
    pts=cells1+[u for u in cells2]+[u+h for u in cells2]
    for a in pts:
        E3s^=rot(E2s,a,n2); E2s^=rot(E1s,a,n2); E1s^=1<<a
    colsL=[]
    for u in cells1:
        e1b,e2b,e3b=E1s,E2s,E3s
        e1b^=1<<u; e2b^=rot(e1b,u,n2); e3b^=rot(e2b,u,n2)
        t2=rot(e2b,u,n2)
        colsL.append(t2^rot(t2,h,n2))
    return span_has(colsL,E3s)

rng=random.Random(9)
sample=set(rng.sample(range(len(coll)),9000))
viol_setsolv=0; viol=0; setsolv_notflat=0; setsolv_tot=0
for ci,idx in enumerate(coll):
    mvec=[(int(idx)//3**u)%3 for u in range(H)]
    inj=all(v<=1 for v in mvec)
    if ci not in sample and not inj: continue
    pos=[u for u in range(H) for _ in range(mvec[u])]
    if len(pos)<3: continue
    cols,Q,g,c=slot_system(pos,H)
    if any(v%2 for v in c): continue
    solv=span_has(cols,Q); fIm=span_has(cols,g^Q)
    ss=set_solvable(mvec,H)
    if ss:
        setsolv_tot+=1
        if not fIm: setsolv_notflat+=1
    if solv and not fIm:
        viol+=1
        if ss: viol_setsolv+=1
print(f"sampled set-solvable states: {setsolv_tot}; set-solvable but NOT flattenable: {setsolv_notflat}")
print(f"dichotomy violators: {viol}; among them set-solvable: {viol_setsolv}  (refined law predicts 0)")
