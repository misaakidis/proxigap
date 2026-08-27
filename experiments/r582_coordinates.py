import itertools
from collections import Counter
# e_3(U) for a horizon word, as an integer coefficient vector over the power basis 1..zeta^{h-1}
def coeffs(eps,h):
    n=2*h; v=[0]*h
    for a,b,c in itertools.combinations(range(h),3):
        s=(a+b+c)%n; sg=eps[a]*eps[b]*eps[c]
        if s<h: v[s]+=sg
        else:   v[s-h]-=sg
    return v
for h in [4,8,16]:
    never0=[True]*h; alwayszero=[True]*h; tot=0
    for eps in itertools.product([1,-1],repeat=h):
        tot+=1; v=coeffs(eps,h)
        for i in range(h):
            if v[i]==0: never0[i]=False
            else: alwayszero[i]=False
    ok=[i for i in range(h) if never0[i]]
    print("h=%2d (%d words): coordinates NEVER zero: %s"%(h,tot,ok if ok else "none"))
    print("        constant coefficient never zero: %s"%never0[0])
