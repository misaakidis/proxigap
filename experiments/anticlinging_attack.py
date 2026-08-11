import itertools, math, cmath

def is_prime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True
def order(g,p):
    o=1;x=g%p
    while x!=1:
        x=(x*g)%p;o+=1
        if o>p:return -1
    return o

u=16; m=u//2
# primitive 2m-th roots of unity in C (roots of x^m+1)
roots=[cmath.exp(1j*math.pi*(2*k+1)/m) for k in range(m)]

T=[v for v in itertools.product((-1,0,1),repeat=m) if any(v)]
def normv(v):
    pr=1.0+0j
    for z in roots:
        pr*=sum(v[j]*z**j for j in range(m))
    return round(pr.real)   # <= m^{m/2} = 8^4 = 4096, exact after rounding

NORM={v:normv(v) for v in T}
maxN=max(abs(n) for n in NORM.values())
print(f"u={u}, m={m}, |T|={len(T)}, max|Norm| = {maxN}  (ceiling m^(m/2) = {m**(m//2)})")
print(f"T3 disjointness threshold: p > sqrt(maxNorm) = {maxN**0.5:.1f}")

def shift(v):  # multiply by x in Z[x]/(x^m+1): negacyclic shift
    return (-v[-1],)+v[:-1]

def orbit(v):
    O=set(); w=v
    for _ in range(2*m):
        O.add(w); O.add(tuple(-c for c in w)); w=shift(w)
    return O

print()
print(f"{'p':>5} {'v2(p-1)':>7} {'N/omega':>7} {'equal?':>6} {'orbclosed':>9} {'orbsizes':>12} {'disjoint':>8} {'m*N':>5} {'M(p)':>5} {'roughmin':>8}")
for p in [17,97,113,193,337,353,401,433,577,881]:
    if not is_prime(p) or (p-1)%u: continue
    oms=[c for c in range(2,p) if order(c,p)==u]
    Ks=[]
    for om in oms:
        pw=[pow(om,j,p) for j in range(m)]
        K=frozenset(v for v in T if sum(a*b for a,b in zip(v,pw))%p==0)
        Ks.append(K)
    Ns=[len(K) for K in Ks]
    equal = len(set(Ns))==1
    K0=Ks[0]
    # orbit closure: K0 closed under +-x^j
    closed = all(orbit(v)<=K0|{tuple(0 for _ in range(m))}-{tuple(0 for _ in range(m))} or orbit(v)<=K0 for v in K0)
    closed = all(orbit(v)<=K0 for v in K0)
    # orbit decomposition
    seen=set(); sizes=[]
    for v in K0:
        if v in seen: continue
        O=orbit(v)&K0
        seen|=O; sizes.append(len(O))
    # disjointness of conjugate kernels
    allv=[v for K in Ks for v in K]
    disjoint = len(allv)==len(set(allv))
    M=sum(1 for v in T if NORM[v]%p==0)
    # spectral roughness: min over accidents of Sum(s_i - w)^2 / m  (T5 predicts >= 1)
    rough=None
    for v in K0:
        w=sum(abs(c) for c in v)
        s=[abs(sum(v[j]*z**j for j in range(m)))**2 for z in roots]
        r=sum((si-w)**2 for si in s)/m
        rough=r if rough is None else min(rough,r)
    v2=(p-1)&-(p-1); v2=v2.bit_length()-1
    print(f"{p:>5} {v2:>7} {Ns[0]:>7} {str(equal):>6} {str(closed):>9} {str(sorted(sizes)):>12} {str(disjoint):>8} {m*Ns[0]:>5} {M:>5} {('%.2f'%rough) if rough is not None else '   -':>8}")

# Gaussian-envelope sanity: |(1+2cos(2 pi t))/3| <= exp(-3 t^2) on [0,1/2]
bad=[t/1000 for t in range(0,501) if abs(1+2*math.cos(2*math.pi*t/1000))/3 > math.exp(-3*(t/1000)**2)+1e-12]
print(f"\nGaussian envelope |phi| <= exp(-3 theta^2): violations on grid = {len(bad)}")
