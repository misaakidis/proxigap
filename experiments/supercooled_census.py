import itertools, math, random
random.seed(2)
def mr(n):
    if n<2: return False
    for sp in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%sp==0: return n==sp
    d=n-1;r=0
    while d%2==0: d//=2; r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
u=32;m=16;P3=3**m
H=list(itertools.product((-1,0,1),repeat=8))
def N_of(p):
    for _ in range(200):
        g=random.randrange(2,p)
        c=pow(g,(p-1)//u,p)
        if c!=1 and pow(c,u//2,p)!=1: om=c; break
    pw=[pow(om,j,p) for j in range(m)]
    A={}
    for h in H:
        r=(h[0]*pw[0]+h[1]*pw[1]+h[2]*pw[2]+h[3]*pw[3]+h[4]*pw[4]+h[5]*pw[5]+h[6]*pw[6]+h[7]*pw[7])%p
        A[r]=A.get(r,0)+1
    N=-1
    for h in H:
        s=(h[0]*pw[8]+h[1]*pw[9]+h[2]*pw[10]+h[3]*pw[11]+h[4]*pw[12]+h[5]*pw[13]+h[6]*pw[14]+h[7]*pw[15])%p
        c=A.get((-s)%p)
        if c: N+=c
    return N
print(f"THE SUPERCOOLED CENSUS: m=16, u=32.  waterline 3^16 = {P3:.3g}, ceiling 16^8 = {16**8:.3g}")
print("primes p = 1 mod 32 INSIDE the supercooled window -- the prize's phase, never measured before\n")
lo,hi=45_000_000,600_000_000
primes=[]
while len(primes)<1200:
    p=random.randrange(lo//32,hi//32)*32+1
    if mr(p): primes.append(p)
primes=sorted(set(primes))
hits=[];exp_hits=0.0
for i,p in enumerate(primes):
    lam=P3/(u*p)
    exp_hits+=1-math.exp(-lam)
    N=N_of(p)
    if N>0: hits.append((p,N))
print(f"primes tested: {len(primes)}   window position: E[N] from {P3/primes[-1]:.4f} to {P3/primes[0]:.3f}")
print(f"OBSERVED primes with N>0: {len(hits)}")
print(f"POISSON-PREDICTED:        {exp_hits:.1f}")
for p,N in hits[:15]: print(f"   hit: p={p}  N={N}  N/u={N//u}  E[N]={P3/p:.3f}")
if hits:
    print(f"max N among hits: {max(N for _,N in hits)}  (orbit counts N/u: {sorted(set(N//u for _,N in hits))})")
