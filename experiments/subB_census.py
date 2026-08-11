import numpy as np, math, random, sys, time
random.seed(11)
m=32; u=64; P3=3**m           # 2^50.72
def mr(n):
    if n<2: return False
    for sp in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%sp==0: return n==sp
    d=n-1;r=0
    while d%2==0: d//=2; r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        ok=False
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: ok=True; break
        if not ok: return False
    return True
def halfsums(pw,p):
    H=np.zeros(1,dtype=np.int64)
    for a in pw:
        H=np.concatenate(((H-a)%p,H%p,(H+a)%p))
    return H
def Ncount(p,om):
    pw=[pow(om,j,p) for j in range(m)]
    H1=halfsums(pw[:16],p); H2=np.sort(halfsums(pw[16:],p))
    q=(-H1)%p; del H1
    lo=np.searchsorted(H2,q,'left'); hi=np.searchsorted(H2,q,'right')
    del H2,q
    return int((hi-lo).sum())-1
# window: sub-phase B needs 3^m < p < N_typ.  N_typ=(w e^-g)^{m/2}, w=2m/3=21.3 -> (21.3*.5615)^16=2^62.6
# pick p in [3^32, 2^54]: E[N]=3^m/p in [1, 2^-3.3]; well inside supercooled sub-phase B
LO=int(math.exp(m*math.log(3))); HI=1<<54
print(f"# sub-phase-B census m=32 u=64: window [3^32=2^{math.log2(LO):.2f}, 2^54]; N_typ=2^62.6 (B); waterline 2^{m*math.log2(3):.2f}")
print(f"# {'p':>16} {'log2p':>7} {'E[N]':>8} {'N':>6} {'R=N*p/3^m':>10} {'orbits N/u':>10}")
sys.stdout.flush()
primes=[]
while len(primes)<40:
    p=random.randrange(LO//u, HI//u)*u+1
    if mr(p): primes.append(p)
primes=sorted(set(primes))
hits=0; exp=0.0; Rs=[]; t0=time.time()
for i,p in enumerate(primes):
    lam=P3/p
    exp+=1-math.exp(-lam*u/ (P3) * (P3/ (u)) /p) if False else (1-math.exp(-P3/p))  # P[N>0] ~ 1-e^{-E[N]}, E[N]=3^m/p
    # generator of order u
    om=None
    for _ in range(400):
        g=random.randrange(2,p)
        c=pow(g,(p-1)//u,p)
        if c!=1 and pow(c,u//2,p)!=1: om=c; break
    N=Ncount(p,om)
    R=N*p/P3
    if N>0: hits+=1; Rs.append(R)
    print(f"  {p:>16} {math.log2(p):7.3f} {P3/p:8.4f} {N:6d} {R:10.4f} {N//u if N>=0 else 0:10d}")
    sys.stdout.flush()
Rs_arr=Rs
print(f"# DONE {len(primes)} primes in {time.time()-t0:.0f}s")
print(f"# primes with N>0: {hits}   Poisson-predicted (sum 1-e^-E[N]): {exp:.2f}   ratio obs/pred = {hits/max(exp,1e-9):.3f}")
if Rs: print(f"# among hits: mean R={np.mean(Rs):.3f} max R={max(Rs):.3f} min={min(Rs):.3f}  (wall regime: is max R bounded?)")
print(f"# u | N for all: {'checking above'}")
