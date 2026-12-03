import numpy as np, itertools
from collections import Counter, defaultdict
src=open('mirror.py').read(); exec(src[src.index("def mirror"):src.index('print("--- mirror')])
for n in (8,16,32,64):
    P=np.exp(2j*np.pi*np.arange(n)/n); pts=defaultdict(set)
    for a,b,c,d in itertools.combinations(range(n),4):
        for (p,q),(r,s) in (((a,b),(c,d)),((a,d),(b,c))):     # non-crossing pairings: lines meet outside (or parallel)
            z1,z2,z3,z4=P[p],P[q],P[r],P[s]
            den=(z1-z2).conjugate()*(z3-z4)-(z1-z2)*(z3-z4).conjugate()
            if abs(den)<1e-12: continue
            num=(z1.conjugate()*z2-z1*z2.conjugate())*(z3-z4)-(z1-z2)*(z3.conjugate()*z4-z3*z4.conjugate())
            X=num/den; pts[(round(X.real,8),round(X.imag,8))]|={(p,q),(r,s)}
    C=Counter()
    for k,chs in pts.items():
        if len(chs)<3: continue
        fs=[frozenset(p) for p in chs]
        C[(len(chs),'mirror' if len(chs)==3 and mirror(fs,n) else '-','ortho' if len(chs)==3 and ortho(fs,n) else '-')]+=1
    tot=sum(C.values())
    print(f"n={n}: exterior points with >=3 lines {tot} (/n {tot/n:g}): {dict(C)};  obtuse-triangle count/n (n-2)(n-4)/8 = {(n-2)*(n-4)/8:g}")
