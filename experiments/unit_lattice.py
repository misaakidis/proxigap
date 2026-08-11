import numpy as np, math, random
random.seed(7); np.random.seed(7)
u=256
odds=[b for b in range(1,128,2)]            # 64 places (conjugate pairs +-b)
# cyclotomic units eta_a = (1-zeta^a)/(1-zeta), a odd 3..127: log-vectors
def logsin(k): return math.log(abs(math.sin(math.pi*k/u)))
B=[]
for a in range(3,128,2):
    row=[logsin(a*b % u if (a*b)%u!=0 else 1)-logsin(b) for b in odds]
    B.append(row)
B=np.array(B)                                # 63 x 64
print(f"cyclotomic-unit log-lattice of Q(zeta_256): {B.shape[0]} generators, {B.shape[1]} places")
print(f"row-sum check (must be ~0): max |sum| = {np.abs(B.sum(axis=1)).max():.2e}")
# LLL (float, on the 63x64 basis)
def lll(basis,delta=0.99):
    b=basis.copy(); n=len(b)
    def gso(b):
        bs=np.zeros_like(b); mu=np.zeros((n,n))
        for i in range(n):
            bs[i]=b[i]
            for j in range(i):
                mu[i,j]=b[i]@bs[j]/(bs[j]@bs[j])
                bs[i]-=mu[i,j]*bs[j]
        return bs,mu
    bs,mu=gso(b); k=1
    while k<n:
        for j in range(k-1,-1,-1):
            q=round(mu[k,j])
            if q: b[k]-=q*b[j]; bs,mu=gso(b)
        if bs[k]@bs[k] >= (delta-mu[k,k-1]**2)*(bs[k-1]@bs[k-1]): k+=1
        else:
            b[[k,k-1]]=b[[k-1,k]]; bs,mu=gso(b); k=max(k-1,1)
    return b
R=lll(B)
l2=np.linalg.norm(R,axis=1); sup=np.abs(R).max(axis=1)
o=np.argsort(sup)
print(f"\nafter LLL: shortest basis vectors")
print(f"  min sup-norm = {sup.min():.3f}   min l2 = {l2.min():.3f}")
print(f"  five smallest sup-norms: {[round(sup[i],3) for i in o[:5]]}")
# covolume (log2) of the 63-dim lattice
G=R@R.T
sign,logdet=np.linalg.slogdet(G)
print(f"  covolume = 2^{0.5*logdet/math.log(2):.1f}")
print(f"  sup-ball window (t=1 annulus): radius 1.8, i.e. unit sup-log <= 3.6; t=3: <= 2.7")
# search for short nontorsion units: random small combos + greedy descent
best=sup.min(); bv=None
for trial in range(40000):
    k=random.randint(1,4)
    v=np.zeros(64)
    for _ in range(k):
        v+=random.choice((-1,1))*R[random.randrange(63)]
    s=np.abs(v).max()
    improved=True
    while improved:
        improved=False
        for i in range(63):
            for c in (1,-1):
                w=v+c*R[i]; sw=np.abs(w).max()
                if sw<s-1e-12 and sw>1e-9: v=w; s=sw; improved=True
    if s<best and s>1e-9: best=s; bv=v.copy()
print(f"\nrandomized search + descent over 40000 seeds:")
print(f"  SHORTEST nontorsion unit found: sup-log = {best:.3f}")
print(f"  verdict vs the t=1 window 3.6: {'BELOW -- route damaged' if best<=3.6 else 'ABOVE -- <=1 orbit per t-class, N_16 <= 768 (conditional)'}")
print(f"  verdict vs the t=3 window 2.7: {'BELOW' if best<=2.7 else 'ABOVE'}")
# how many independent short ones under 3.6? greedy count among reduced basis + combos found
cnt=sum(1 for s_ in sup if s_<=3.6)
print(f"  LLL basis vectors with sup <= 3.6: {cnt}/63")
