import itertools

def is_prime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o

u=16; m=8; m2=4
print(f"FOLD RECURSION TEST  u={u}: N_k(p,w) =? (N'+1)^2-1 + rho(-w),  rho(l)=#{{(e,o): e(w')=l*o(w'), o(w')!=0}}")
print(f"{'p':>5} {'N_direct':>8} {'Npair':>6} {'rho':>6} {'match':>6} {'rmax':>4} {'|A|':>4} {'|A^lA|':>6} {'N=4|A^lA|ok':>11}")
for p in [17,97,113,193,337,353,401,433,577,881]:
    if not is_prime(p) or (p-1)%u: continue
    om=next(c for c in range(2,p) if order(c,p)==u)
    omp=(om*om)%p   # order 8 = half-rung root
    lam=(-om)%p
    # direct count at rung u=16
    N=0
    pw=[pow(om,j,p) for j in range(m)]
    for v in itertools.product((-1,0,1),repeat=m):
        if any(v) and sum(a*b for a,b in zip(v,pw))%p==0: N+=1
    # half rung
    pw2=[pow(omp,j,p) for j in range(m2)]
    from collections import Counter
    r=Counter()
    Nsub=0
    for w in itertools.product((-1,0,1),repeat=m2):
        c=sum(a*b for a,b in zip(w,pw2))%p
        r[c]+=1
        if any(w) and c==0: Nsub+=1
    pair=(Nsub+1)**2-1
    rho=sum(r[(lam*c)%p]*r[c] for c in r if c!=0)
    match = (N==pair+rho)
    rmax=max(r[c] for c in r if c!=0)
    A={c for c in r if c!=0 and r[c]>=1}
    inter=sum(1 for c in A if (lam*c)%p in A)
    ok = N<=4*inter and (rmax>1 or N==inter+pair)
    print(f"{p:>5} {N:>8} {pair:>6} {rho:>6} {str(match):>6} {rmax:>4} {len(A):>4} {inter:>6} {str(ok):>11}")

# amplification no-go ledger (per-coordinate bit rates at critical rung u=256, m=128)
import math
mC=128; log3=math.log2(3)
print()
print("BURGESS-DILATION NO-GO LEDGER (critical rung m=128): multiplier weight s -> gain vs box-growth cost")
for s in [1,2,4,8,16,32]:
    gain=math.log2(math.comb(mC,s))+s          # |G_s| = C(m,s)2^s
    cost=mC*(math.log2(2*s+1)-log3)            # box (2s+1)^m vs 3^m
    print(f"  s={s:>3}: gain {gain:7.1f} bits   box-growth cost {cost:7.1f} bits   net {gain-cost:8.1f}")
