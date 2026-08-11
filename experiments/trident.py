import itertools

def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o

u=16; m=8; m2=4
def polmul_neg(a,b,mm):  # multiply mod x^mm + 1
    r=[0]*mm
    for i,ai in enumerate(a):
        if ai==0: continue
        for j,bj in enumerate(b):
            if bj==0: continue
            k=i+j
            if k<mm: r[k]+=ai*bj
            else: r[k-mm]-=ai*bj
    return r

for p in [97,353]:
    om=next(c for c in range(2,p) if order(c,p)==u)
    omp=(om*om)%p; nom=(-om)%p; iom=pow(om,p-2,p); niom=(-iom)%p
    pw =[pow(om ,j,p) for j in range(m)]
    pwn=[pow(nom,j,p) for j in range(m)]
    T=[v for v in itertools.product((-1,0,1),repeat=m) if any(v)]
    K  ={v for v in T if sum(a*b for a,b in zip(v,pw ))%p==0}
    Kn ={v for v in T if sum(a*b for a,b in zip(v,pwn))%p==0}
    # (1) mirror bijection: v-check(x)=v(-x): negate odd-index coeffs
    def mirror(v): return tuple((-c if j%2 else c) for j,c in enumerate(v))
    mir_ok = all(mirror(v) in Kn for v in K) and all(mirror(v) in K for v in Kn)
    # (2) counts equal, no even accident (odd part zero)
    even_acc = [v for v in K if all(v[j]==0 for j in range(1,m,2))]
    # (3) quadric count: pairs (e,o) length-4 ternary with (e-eval)^2 = omp (o-eval)^2, not both evals 0
    pw2=[pow(omp,j,p) for j in range(m2)]
    quad=0
    for e in itertools.product((-1,0,1),repeat=m2):
        ee=sum(a*b for a,b in zip(e,pw2))%p
        for o in itertools.product((-1,0,1),repeat=m2):
            oo=sum(a*b for a,b in zip(o,pw2))%p
            if ee==0 and oo==0: continue
            if (ee*ee-omp*oo*oo)%p==0: quad+=1
    # (4) fold-norm identity: v(x)v(-x) mod x^8+1 == E(y)^2 - y O(y)^2 mod y^4+1 (even coeffs only)
    import random
    idok=True
    for v in random.sample(sorted(K),5):
        prod=polmul_neg(list(v),[(-c if j%2 else c) for j,c in enumerate(v)],m)
        if any(prod[j] for j in range(1,m,2)): idok=False   # must be even
        E=[v[0],v[2],v[4],v[6]]; O=[v[1],v[3],v[5],v[7]]
        E2=polmul_neg(E,E,m2); O2=polmul_neg(O,O,m2)
        yO2=[ -O2[3], O2[0], O2[1], O2[2] ]   # multiply by y mod y^4+1
        rhs=[E2[j]-yO2[j] for j in range(m2)]
        if [prod[2*j] for j in range(m2)]!=rhs: idok=False
    # (5) third leg: w = v(x)*v(-x^{-1}) mod x^8+1; check sigma3-invariance sigma3(w)=w
    def sub_neg_inv(v):  # v(-x^{-1}): x^{-1} = -x^{7} mod x^8+1 -> (-x^{-1}) = x^7... compute coeffs of v(-x^{-1})
        r=[0]*m
        for j,c in enumerate(v):
            if c==0: continue
            # (-x^{-1})^j = (-1)^j x^{-j}; x^{-j} = -x^{8-j} for j>0 (since x^8=-1), x^0=1
            if j==0: r[0]+=c
            else:
                s=(-1)**j * (-1)
                r[m-j]+=c*s
        return r
    leg_ok=True
    for v in random.sample(sorted(K),5):
        w=polmul_neg(list(v),sub_neg_inv(v),m)
        w2=sub_neg_inv(w)  # sigma3 applied to w... sigma3(w)(x)=w(-x^{-1})
        if w!=w2: leg_ok=False
        # divisibility: w(om) = v(om)*v(-iom) = 0 * something mod p
        if sum(a*pow(om,j,p) for j,a in enumerate(w))%p!=0: leg_ok=False
    print(f"p={p}: |K_w|={len(K)} |K_-w|={len(Kn)} equal={len(K)==len(Kn)}  mirror-bijection={mir_ok}  even-accidents={len(even_acc)}")
    print(f"        quadric ternary pair count={quad}  =2N? {quad==2*len(K)}   fold-norm identity={idok}   third-leg sigma3-invariance+divisibility={leg_ok}")
