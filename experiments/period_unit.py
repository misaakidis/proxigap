import itertools, math, cmath

def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o

u=16; m=8
for p in [97,353,881]:
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    N=sum(1 for v in itertools.product((-1,0,1),repeat=m)
          if any(v) and sum(a*b for a,b in zip(v,pw))%p==0)
    # (1) Fourier identity p(N+1) = sum_t prod_j (1+2cos(2 pi t om^j / p))
    S=0.0
    Ct={}
    for t in range(p):
        pr=1.0
        for j in range(m):
            pr*=1+2*math.cos(2*math.pi*((t*pw[j])%p)/p)
        S+=pr
        if t: Ct[t]=pr
    lhs=p*(N+1); rhs=round(S)
    # (2) orbit collapse: C_t constant on <omega>-orbits (size 2m); collect coset values
    seen=set(); cosets=[]
    for t in range(1,p):
        if t in seen: continue
        orb={(t*pow(om,k,p))%p for k in range(2*m)}
        seen|=orb
        vals=[Ct[x] for x in orb]
        cosets.append(sum(vals)/len(vals))
        collapse_ok=max(vals)-min(vals)<1e-6*max(1,abs(vals[0]))
    trace=sum(cosets)
    tr_pred=(p*(N+1)-3**m)/(2*m)
    # (3) Norm(eta) = product of coset values = +-1
    norm=1.0
    for c in cosets: norm*=c
    # (4) unit-factor identity spot check at t=1: prod f = phase * prod (1-z^{3a})/(1-z^a)
    z=cmath.exp(2j*math.pi/p)
    lhs2=1.0
    for j in range(m): lhs2*=1+2*math.cos(2*math.pi*pw[j]/p)
    rhs2=1.0+0j
    for j in range(m):
        a=pw[j]
        rhs2*= z**(-a)*(1-z**(3*a))/(1-z**a)
    print(f"p={p}: N={N}   p(N+1)={lhs} == round(Sum)={rhs}: {lhs==rhs}   collapse_ok={collapse_ok}")
    print(f"        #cosets={(p-1)//(2*m)}  Tr(eta)={trace:.4f} (pred {tr_pred})  integer={abs(trace-round(trace))<1e-4}")
    print(f"        Norm(eta)=prod cosets = {norm:.6f}  (+-1: {abs(abs(norm)-1)<1e-5})   unit-factor identity: {abs(lhs2-rhs2.real)<1e-9 and abs(rhs2.imag)<1e-9}")
