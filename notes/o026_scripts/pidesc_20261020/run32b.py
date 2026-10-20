import numpy as np, random, math, time, sys
from exact import *
N=32; m=5; h=16; t=14; random.seed(11)
S=[tuple(sorted(random.sample(range(N),t))) for _ in range(4000)]
anti=[]
for _ in range(300):
    A=random.sample(range(16),7); anti.append(tuple(sorted(A+[a+16 for a in A])))
allS=S+anti; P=np.array(allS); masks=[sum(1<<x for x in T) for T in allS]
t0=time.time(); E=esyms(N,P); nT=nuT(P); print("esyms %.0fs"%(time.time()-t0),flush=True)
W=[('true n2',4,10),('true n3',4,8),('true n6',4,2),('model',2,11)]
for name,delta,alpha in [W[int(sys.argv[1])]]:
    t1=time.time(); R=sum(1<<r for r in range(t+2) if r not in (alpha,alpha+delta))
    v=vpi(minor(E,t,alpha,delta,h)); zero=v<0
    C=certify(m,R,masks)
    out=[]
    for d in range(m+1):
        lb=C[:,1+2*d]; ex=C[:,2+2*d]==1; c=ex&(lb>=0)
        assert not (c&zero).any(); assert (v[c&~zero]==lb[c&~zero]-nT[c&~zero]).all(); assert (v[~ex&~zero]>=lb[~ex&~zero]-nT[~ex&~zero]).all()
        out.append(int(c[:4000].sum()))
    zid=(C[:,-1]==1)&(C[:,-2]<0); assert (zero[zid]).all()
    nz=int((~zero[:4000]).sum())
    print(f"{name}: uniform sample 4000: zeros {4000-nz}; certified by depth 0..5 {out}; antipodal unions: zero {int(zero[4000:].sum())}/300, structurally detected {int(zid[4000:].sum())}; {time.time()-t1:.0f}s",flush=True)
