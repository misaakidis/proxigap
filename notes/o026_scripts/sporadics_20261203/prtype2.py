import numpy as np, itertools
from collections import Counter, defaultdict
src=open('mirror.py').read(); exec(src[src.index("def mirror"):src.index('print("--- mirror')])
for n in (16,32,64):
    P=np.exp(2j*np.pi*np.arange(n)/n); pts=defaultdict(set)
    for a,b,c,d in itertools.combinations(range(n),4):
        z1,z2,z3,z4=P[a],P[c],P[b],P[d]
        den=(z1-z2).conjugate()*(z3-z4)-(z1-z2)*(z3-z4).conjugate()
        num=(z1.conjugate()*z2-z1*z2.conjugate())*(z3-z4)-(z1-z2)*(z3.conjugate()*z4-z3*z4.conjugate())
        X=num/den
        if abs(X)<1e-9: continue
        k=(round(X.real,8),round(X.imag,8)); pts[k]|={(a,c),(b,d)}
    C=Counter()
    for k,chs in pts.items():
        if len(chs)!=3: continue
        ch=sorted(chs); q=sorted(x for p in ch for x in p)
        arcs=[(q[(i+1)%6]-q[i])%n for i in range(6)]; U,V,W,X_,Y,Z=arcs[0],arcs[2],arcs[4],arcs[1],arcs[3],arcs[5]
        perms=[s for s in itertools.permutations(range(3)) if [(U,V,W)[s[i]] for i in range(3)]==[X_,Y,Z]]
        assert U+V+W==n//2 and perms
        kind='id' if (0,1,2) in perms else ('3-cycle' if any(s in perms for s in ((1,2,0),(2,0,1))) else 'transposition')
        fs=[frozenset(p) for p in ch]
        C[(kind,'mirror' if mirror(fs,n) else '-','ortho' if ortho(fs,n) else '-')]+=1
    print(f"n={n}: interior triple points {sum(C.values())} = {dict(C)}")
