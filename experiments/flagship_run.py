import numpy as np, random, time
from itertools import combinations

def vlam_np(S,u):
    K=u.bit_length()-1
    f=np.zeros(u,dtype=np.uint8); f[list(S)]^=1
    f=f.reshape([2]*K)
    for j in range(K): f[(slice(None),)*j+(0,)] ^= f[(slice(None),)*j+(1,)]
    f=f.reshape(u)
    nz=np.nonzero(f[:u//2])[0]
    return int(nz[0]) if len(nz) else None
def v2(x): return (x & -x).bit_length()-1

print("PREDICTION (analytic).  Defect 2: S = pairs + {q1,q2}, so sigma_1(S) = zeta^{q1}(1 + zeta^d),")
print("  d = q2-q1.  And 1 + zeta^d = 1 - zeta^{d+u/2}, so by Theorem 24 (v_lambda(zeta^m -1) = 2^{v_2(m)}):")
print("      v_lambda(sigma_1) = 2^{v_2(d + u/2 mod u)}   exactly.")
print("  d != 0 and d != u/2 forces e = d+u/2 not in {0, u/2}, so v_2(e) <= kappa-2:")
print("      MAX over defect-2 sets = 2^{kappa-2} = u/4.\n")

print("(1) verify the closed form, all d, several rungs")
for K in (4,5,6,10,16,20):
    u=1<<K; ok=True; seen=set()
    random.seed(K)
    ds = range(1,u) if u<=64 else random.sample(range(1,u),400)
    for d in ds:
        if d==u//2: continue
        q1=0; q2=d
        npair=random.randrange(0,3)
        pool=[x for x in range(u) if x not in (q1,q2,(q1+u//2)%u,(q2+u//2)%u)]
        pairs=[]
        for b in random.sample(pool,npair):
            if b not in pairs and (b+u//2)%u not in pairs: pairs += [b,(b+u//2)%u]
        S=sorted(set([q1,q2])|set(pairs))
        got=vlam_np(S,u); pred=1<<v2((d+u//2)%u)
        ok &= (got==pred); seen.add(got)
    print("   u=2^%2d : closed form holds: %-5s   max v_lambda seen = %7d   u/4 = %7d"%(
        K,ok,max(seen),u//4))

print("\n(2) IS THE ARCHIMEDEAN BOUND TIGHT?  v_lambda <= (u/4) log2(m), m = antipodal defect weight")
print("    m=2 gives bound u/4.  Attained by d with v_2(d+u/2) = kappa-2, i.e. d = u/4 or 3u/4.")
for K in (10,16,20):
    u=1<<K
    S=[0,u//4]
    v=vlam_np(S,u)
    print("   u=2^%2d : S={0, u/4}  ->  v_lambda = %7d   bound (u/4)*log2(2) = %7d   TIGHT: %s"%(
        K,v,u//4,v==u//4))

print("\n(3) FLAGSHIP RUNG u = 2^20: defect 4 and 6 maxima vs the bound (u/4) log2 m")
u=1<<20
for m,label in ((4,"defect 4"),(6,"defect 6")):
    best=0; arg=None
    random.seed(7)
    # structured probes: sets concentrated on deep dyadic offsets
    cands=[]
    for _ in range(3000):
        base=[0]
        while len(base)<m:
            x=random.choice([u//4,u//8,3*u//8,u//16,random.randrange(u)])
            y=(base[-1]+x)%u
            if y not in base and all((y-z)%u!=u//2 for z in base): base.append(y)
        cands.append(sorted(base))
    for S in cands:
        v=vlam_np(S,u)
        if v is not None and v>best: best=v; arg=S
    print("   %s : max v_lambda found = %8d   bound (u/4)log2(%d) = %9d   ratio %.3f"%(
        label,best,m,int(u//4*np.log2(m)),best/(u//4*np.log2(m))))

print("\n(4) FLAGSHIP PARAMETERS n = 2^20, error support size n - t = 520191 (delta* candidate)")
u=1<<20
random.seed(3)
t0=time.time()
vals=[]
for _ in range(5):
    S=random.sample(range(u),520191)
    vals.append(vlam_np(S,u))
print("   v_lambda(sigma_1) on 5 random 520191-subsets: %s   [%.1fs total]"%(vals,time.time()-t0))
B=random.sample(range(u//2),520191//2)
Sl=sorted(set(B)|set(x+u//2 for x in B))
print("   a genuine antipodal lift of the same order: v_lambda = %s  (None => sigma_1 = 0, as Lemma 7.1 requires)"%
      vlam_np(Sl,u))

print("\n(5) CONTRAST: sigma_1 depth is EXPONENTIAL in kappa, the minor depth D was QUADRATIC")
print("   max v_lambda(sigma_1) at defect 2 = u/4 = 2^(kappa-2)   [proved + verified above]")
print("   measured minor depths D = 2, 6, 12 at kappa = 3,4,5      [fit (kappa-1)(kappa-2)]")
print("   => the minor filtration is vastly shallower than the sum-pin filtration.")
print("      The D fit is NOT explained by sigma_1 depth; the minor's cancellations are doing the work.")
