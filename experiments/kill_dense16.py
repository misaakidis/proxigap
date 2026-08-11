import numpy as np, itertools, math

# ---------- exhaustive: dense +-1 negacyclic length 16 (= subgroup supports at m=128) ----------
n=16
bits=np.arange(1<<n,dtype=np.uint32)
E=np.zeros((1<<n,n),dtype=np.int8)
for h in range(n): E[:,h]=1-2*((bits>>h)&1).astype(np.int8)
# Atilde(d) = sum_h eps_h eps_{h+d} * (-1 if wrap)
D=np.zeros(1<<n,dtype=np.int64)
At=np.zeros((1<<n,n),dtype=np.int32)
for d in range(1,n):
    idx=(np.arange(n)+d)%n
    wrap=((np.arange(n)+d)>=n)
    s=np.where(wrap,-1,1).astype(np.int8)
    A=(E*E[:,idx]*s).sum(axis=1).astype(np.int32)
    At[:,d]=A
    D+=A.astype(np.int64)**2
# sanity: antisymmetry + Atilde(8)=0
assert np.all(At[:,8]==0)
assert np.all(At[:,3]==-At[:,13])
mn=D.min()
print(f"dense negacyclic +-1, length 16: EXHAUSTIVE over 65536 sign patterns")
print(f"  min Delta = {mn}    (kill-conjecture gate: 19; t=2 gate 71; t=1 gate 151)")
print(f"  count at min = {(D==mn).sum()}")
vals,cnts=np.unique(D,return_counts=True)
print(f"  low spectrum: "+", ".join(f"{v}:{c}" for v,c in zip(vals[:8],cnts[:8])))
win=int(np.argmin(D))
eps=[1-2*((win>>h)&1) for h in range(n)]
print(f"  a minimizer: {eps}")
print(f"  its Atilde(1..7): {[int(At[win,d]) for d in range(1,8)]}")

# ---------- verify the embedding at m=128 exactly ----------
m=128;u=256
def delta_big(v):
    acc=[0]*m
    idx=[j for j in range(m) if v[j]]
    for i in idx:
        for j in idx:
            if i==j: continue
            e=(i-j)%u
            acc[e%m]+=(1 if e<m else -1)*v[i]*v[j]
    return sum(a*a for a in acc[1:])
v=[0]*m
for h in range(n): v[8*h]=eps[h]
db=delta_big(v)
print(f"\nembedded V(x)=W(x^8) at m=128: Delta = {db}  (must equal small-ring min {mn}): {'MATCH' if db==mn else 'MISMATCH'}")

# exact tower norm and 2-adic depth of the embedded winner
def negmulmod(a,b,mm):
    r=[0]*(2*mm)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: r[i+j]+=ai*bj
    return [r[i]-r[i+mm] for i in range(mm)]
def tower_norm(vv):
    cur=vv[:]; mm=len(cur)
    while mm>1:
        neg=[(-1)**i*c for i,c in enumerate(cur)]
        prod=negmulmod(cur,neg,mm)
        cur=[prod[2*i] for i in range(mm//2)]; mm//=2
    return cur[0]
N=abs(tower_norm(v)); t=0
q=N
while q%2==0: q//=2; t+=1
print(f"  norm of winner: 2^{t} * odd ({q.bit_length()}-bit odd part), log2|N| = {math.log2(N):.2f}")
s1=sum(j*v[j] for j in range(m)); s2=sum(j*(j-1)//2*v[j] for j in range(m))
print(f"  Mahler parities: sum j*v_j = {s1} ({'even' if s1%2==0 else 'odd'}), sum C(j,2)v_j = {s2} ({'even' if s2%2==0 else 'odd'})   [t>=2 iff first even; t>=3 iff also second even]")

# how many of the minimizers, embedded, have t >= 3 (the sub-stratum the gate was guarding)?
wins=np.nonzero(D==mn)[0]
t3=0; t2=0
for wdx in wins:
    ee=[1-2-2*(-1)*0 for _ in range(0)]  # placeholder
for wdx in wins:
    ee=[1-2*((int(wdx)>>h)&1) for h in range(n)]
    vv=[0]*m
    for h in range(n): vv[8*h]=ee[h]
    a1=sum(j*vv[j] for j in range(m))%2
    a2=(sum(j*(j-1)//2*vv[j] for j in range(m)))%2
    if a1==0:
        t2+=1
        if a2==0: t3+=1
print(f"  minimizers with t>=2 parity: {t2}/{len(wins)};  with t>=3 parity: {t3}/{len(wins)}")
