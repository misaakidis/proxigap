import numpy as np, math, random, cmath
random.seed(7); np.random.seed(7)
u=256; m=128
odds=[b for b in range(1,u,2)][:64]          # 64 conjugate-pair reps
# log-vectors of eta_a with integer tracking
gens=list(range(3,u//2,2))                    # a = 3..127 odd: 63 generators
B=np.array([[math.log(abs(math.sin(math.pi*a*b/u)))-math.log(abs(math.sin(math.pi*b/u))) for b in odds] for a in gens])
T=np.eye(len(gens),dtype=np.int64)
def lll(b,t,delta=0.99):
    b=b.copy(); t=t.copy(); n=len(b)
    def gso(b):
        bs=np.zeros_like(b); mu=np.zeros((n,n))
        for i in range(n):
            bs[i]=b[i]
            for j in range(i):
                mu[i,j]=b[i]@bs[j]/(bs[j]@bs[j]); bs[i]-=mu[i,j]*bs[j]
        return bs,mu
    bs,mu=gso(b); k=1
    while k<n:
        for j in range(k-1,-1,-1):
            q=round(mu[k,j])
            if q: b[k]-=q*b[j]; t[k]-=q*t[j]; bs,mu=gso(b)
        if bs[k]@bs[k]>=(delta-mu[k,k-1]**2)*(bs[k-1]@bs[k-1]): k+=1
        else:
            b[[k,k-1]]=b[[k-1,k]]; t[[k,k-1]]=t[[k-1,k]]; bs,mu=gso(b); k=max(k-1,1)
    return b,t
R,TT=lll(B,T)
sup=np.abs(R).max(axis=1); o=np.argsort(sup)
# descent with tracking for the champion
best=(sup[o[0]],R[o[0]].copy(),TT[o[0]].copy())
for trial in range(20000):
    k=random.randint(1,3)
    v=np.zeros(64); c=np.zeros(63,dtype=np.int64)
    for _ in range(k):
        i=random.randrange(63); s=random.choice((-1,1))
        v+=s*R[i]; c+=s*TT[i]
    s0=np.abs(v).max()
    improved=True
    while improved:
        improved=False
        for i in range(63):
            for sg in (1,-1):
                w=v+sg*R[i]; sw=np.abs(w).max()
                if 1e-9<sw<s0-1e-12: v=w; c=c+sg*TT[i]; s0=sw; improved=True
    if 1e-9<s0<best[0]: best=(s0,v.copy(),c.copy())
cands=[(sup[o[i]],R[o[i]],TT[o[i]]) for i in range(3)]+[best]
print("reconstructing near-flat units as ring elements (coefficient vectors):")
def reconstruct(c):
    # value of eps at each zeta^b, b odd 1..255, via (logmag, phase) accumulation
    coef=np.zeros(m)
    vals={}
    for b in range(1,u,2):
        lm=0.0; ph=0.0
        for a,ca in zip(gens,c):
            if ca==0: continue
            num=1-cmath.exp(2j*math.pi*a*b/u); den=1-cmath.exp(2j*math.pi*b/u)
            z=num/den
            lm+=ca*math.log(abs(z)); ph+=ca*cmath.phase(z)
        vals[b]=cmath.exp(complex(lm,ph))
    for j in range(m):
        s=0j
        for b in range(1,u,2):
            s+=vals[b]*cmath.exp(-2j*math.pi*j*b/u)
        coef[j]=(s/128).real
    ic=np.rint(coef).astype(np.int64)
    err=np.abs(coef-ic).max()
    return ic,err
def negmul(a,b):
    r=[0]*(2*m)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: r[i+j]+=int(ai)*int(bj)
    return [r[i]-r[i+m] for i in range(m)]
def tnorm(v):
    cur=[int(x) for x in v]; mm=m
    while mm>1:
        neg=[(-1)**i*x for i,x in enumerate(cur)]
        rr=[0]*(2*mm)
        for i,ai in enumerate(cur):
            if ai:
                for j,bj in enumerate(neg):
                    if bj: rr[i+j]+=ai*bj
        pr=[rr[i]-rr[i+mm] for i in range(mm)]
        cur=[pr[2*i] for i in range(mm//2)]; mm//=2
    return cur[0]
units=[]
for s0,lv,c in cands:
    ic,err=reconstruct(c)
    Nn=tnorm(ic)
    ok=abs(Nn)==1 and err<1e-4
    print(f"  sup-log={s0:.3f}  combo l1={int(np.abs(c).sum())}  coeff max={int(np.abs(ic).max())}  coeff l2={math.sqrt(float((ic*ic).sum())):.1f}  round-err={err:.1e}  norm={'+-1 OK' if ok else Nn}")
    if ok: units.append((s0,ic))
# THE RIGIDITY MEASUREMENT: act on ternary vectors, count off-ternary coordinates
print(f"\nRIGIDITY: off-ternary coordinate count of eps*v (128 coords total):")
tests=[]
champ=[0]*m
st=[(0,1),(1,-1),(8,-1),(9,-1),(13,1),(14,-1),(15,1),(16,-1),(17,-1),(21,-1),(22,-1),(25,-1),(26,-1),(27,1),(29,1),(30,1)]
for p_,s_ in st: champ[4*p_]=s_
tests.append(("Delta=10 flat champion",champ))
for r in range(6):
    v=[0]*m
    for j in random.sample(range(m),16): v[j]=random.choice((1,-1))
    tests.append((f"random w=16 #{r}",v))
mn_overall=10**9
for s0,ic in units:
    mn=10**9
    for name,v in tests:
        w=negmul(list(ic),v)
        off=sum(1 for x in w if x not in (-1,0,1))
        if off<mn: mn=off
    print(f"  unit sup-log {s0:.3f}: min off-ternary over {len(tests)} test vectors = {mn}")
    mn_overall=min(mn_overall,mn)
print(f"\nMINIMUM off-ternary count over all units x vectors: {mn_overall}  (RIG needs: never 0)")
