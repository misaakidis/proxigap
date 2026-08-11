import itertools, cmath, math

def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o

u=16; m=8
def polmul(a,b):
    r=[0]*m
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj:
                    k=i+j
                    if k<m: r[k]+=ai*bj
                    else: r[k-m]-=ai*bj
    return r
def sig1(v): return [(-c if j%2 else c) for j,c in enumerate(v)]        # x -> -x
def sig2(v):  # x -> x^{-1}: x^{-j} = -x^{m-j} (j>0)
    r=[0]*m; r[0]=v[0]
    for j in range(1,m): r[m-j]-=v[j]
    return r
def sig3(v): return sig1(sig2(v))                                       # x -> -x^{-1}

roots=[cmath.exp(1j*math.pi*(2*k+1)/m) for k in range(m)]
def spec(v): return [sum(v[j]*z**j for j in range(m)) for z in roots]
# mirror pairing on spectrum indices: psi_bar = -psi
def mirror_idx():
    idx={}
    for i,z in enumerate(roots):
        for i2,z2 in enumerate(roots):
            if abs(z2+z)<1e-9: idx[i]=i2
    return idx
MI=mirror_idx()

for p in [97,353]:
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    K=[v for v in itertools.product((-1,0,1),repeat=m) if any(v) and sum(a*b for a,b in zip(v,pw))%p==0]
    minEm=None; minAsym=None; parity_ok=True; ledger_ok=True; A0_ok=True
    for v in K:
        w  = sum(abs(c) for c in v)
        wp = sum(abs(v[j]) for j in range(0,m,2)); wm = w-wp
        sp = polmul(list(v), sig2(list(v)))   # s+ coefficients A_k
        sm = polmul(list(v), sig3(list(v)))   # s- coefficients Atilde_k
        if sp[0]!=w or sm[0]!=(wp-wm): A0_ok=False
        Ep = sum(a*a for a in sp[1:]); Em = sum(a*a for a in sm[1:])
        if (Ep-Em)%2: parity_ok=False
        minEm = Em if minEm is None else min(minEm,Em)
        S=[abs(z)**2 for z in spec(v)]
        asym = 0.5*sum((S[i]-S[MI[i]])**2 for i in range(m))
        rhs  = m*(4*wp*wm + Ep - Em)
        if abs(asym-rhs)>1e-6*max(1,abs(rhs)): ledger_ok=False
        minAsym = asym if minAsym is None else min(minAsym,asym)
    print(f"p={p}: |K|={len(K)}  A0/Ã0 identities={A0_ok}  min E-={minEm} (Thm66 predicts >=1)  parity E+=E- mod2={parity_ok}")
    print(f"        ledger identity (1/2)Sum(s_i-s_ibar)^2 = m(4 w+ w- + E+ - E-): {ledger_ok}   min asymmetry={minAsym:.3f}")

# 2-adic collapse: sigma2(x^j) - x^j  in (2,(x+1)^2) for all j  <=>  (x+1)^2 | x^j(x^{m-2j}+1) mod 2
def divisible_by_t2_mod2(coeffs):  # check (x+1)^2 | poly in F2[x] given integer coeffs (as list, low->high, may be negative)
    c=[abs(a)%2 for a in coeffs]
    # value at x=1 and derivative at x=1 mod 2
    v1=sum(c)%2
    d1=sum(j*c[j] for j in range(len(c)))%2
    return v1==0 and d1==0
col_ok=True
for j in range(m):
    e=[0]*m; e[j]=1
    d=[a-b for a,b in zip(sig2(e),e)]
    if not divisible_by_t2_mod2(d): col_ok=False
    d=[a-b for a,b in zip(sig1(e),e)]
    if any(a%2 for a in d): col_ok=False   # sigma1 = id mod 2 exactly
print(f"\n2-adic collapse: sigma1 = id mod 2, sigma2 = id mod (2,(x+1)^2): {col_ok}")
