# soundness of the structural-zero output at N=16 (every T flagged exactly-zero must be an exact zero), t=6 and t=7 windows
import numpy as np, itertools
from exact import *
N=16;h=8
for t in (6,7,9):
    subs=list(itertools.combinations(range(N),t)); P=np.array(subs); masks=[sum(1<<x for x in S) for S in subs]; E=esyms(N,P)
    for delta in (2,4):
        for alpha in range(0,t+2-delta):
            R=sum(1<<r for r in range(t+2) if r not in (alpha,alpha+delta))
            v=vpi(minor(E,t,alpha,delta,h)); C=certify(4,R,masks)
            zid=(C[:,-1]==1)&(C[:,-2]<0); assert (v[zid]<0).all(), ("zid unsound",t,delta,alpha)
print("zid sound at t=6,7,9")
