import itertools, math, cmath

def factorize(n):
    n=abs(n); f={}
    d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f

u=16; N=u//2
# primitive 16th roots: exp(2pi i k/16), k odd
roots=[cmath.exp(2j*math.pi*k/u) for k in range(1,u) if math.gcd(k,u)==1]  # 8 roots

def norm(v):
    prod=1.0+0j
    for z in roots:
        Vz=sum(v[j]*z**j for j in range(N))
        prod*=Vz
    return round(prod.real)

def energy(v):  # archimedean log-energy proxy = sum log|V(zeta)| over primitive roots = log|N|
    s=0.0
    for z in roots:
        Vz=abs(sum(v[j]*z**j for j in range(N)))
        s+=math.log(Vz) if Vz>1e-9 else -50
    return s

THRESH=97  # "large" prime, ==1 mod 16
acc_E=[]; free_E=[]; maxE=0; total_incidence=0
for v in itertools.product((-1,0,1),repeat=N):
    if not any(v): continue
    Nv=norm(v)
    if Nv==0:  # structural (antipodal) vanishing over C -> a "lift", skip
        continue
    E=math.log(abs(Nv)) if abs(Nv)>1 else 0.0
    maxE=max(maxE,E)
    f=factorize(Nv)
    big=[p for p in f if p%u==1 and p>=THRESH]
    if big:
        acc_E.append(E); total_incidence+=1
    else:
        free_E.append(E)

def summ(xs):
    if not xs: return (0,0.0,0.0,0.0)
    return (len(xs),sum(xs)/len(xs),min(xs),max(xs))

na,ma,mnA,mxA=summ(acc_E)
nf,mf,mnF,mxF=summ(free_E)
print(f"u={u}: accident = nonzero-norm ternary vector with a prime factor p==1 mod {u}, p>={THRESH}")
print(f"  ACCIDENT      : n={na:5d}  <log|N|>={ma:6.3f}  min={mnA:5.2f}  max={mxA:5.2f}")
print(f"  ACCIDENT-FREE : n={nf:5d}  <log|N|>={mf:6.3f}  min={mnF:5.2f}  max={mxF:5.2f}")
print(f"  global max log|N| (sparsity ceiling) = {maxE:.3f}")
# the energy-floor test: is there an energy threshold below which NO accidents live?
lo=[e for e in acc_E if e < mf]
print(f"  accidents below the accident-free MEAN energy: {len(lo)} / {na}")
# minimal accident energy vs the prime it must host
print(f"  min energy that still hosts a large prime: {mnA:.3f}  (log {THRESH} = {math.log(THRESH):.3f})")
