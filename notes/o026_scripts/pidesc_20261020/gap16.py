# N=16, t=6, true window (delta=4, alpha=2) and model (delta=2, alpha=3): exact v_pi(D(T)) vs the descent's lower bound; the gap
# distribution measures how many pi-adic orders beyond the leading one decide non-vanishing.
import numpy as np, itertools
from collections import Counter
from exact import *
N=16;h=8;t=6
subs=list(itertools.combinations(range(N),t)); P=np.array(subs); masks=[sum(1<<x for x in S) for S in subs]; E=esyms(N,P); nT=nuT(P)
for name,delta,alpha in (('true D_2',4,2),('model',2,3)):
    R=sum(1<<r for r in range(t+2) if r not in (alpha,alpha+delta))
    v=vpi(minor(E,t,alpha,delta,h)); C=certify(4,R,masks); lb=C[:,-2]-nT; ex=C[:,-1]==1; nz=v>=0
    gap=Counter((v[nz&~ex]-lb[nz&~ex]).tolist()); vd=Counter(v[nz].tolist())
    print(f"{name}: nonzero {int(nz.sum())}; exact v_pi distribution {dict(sorted(vd.items()))}; uncertified gap (v - descent lower bound) {dict(sorted(gap.items()))}")
