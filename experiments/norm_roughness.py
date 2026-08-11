import random, math
random.seed(9)
m=16
def negmulmod(a,b,mm):
    r=[0]*(2*mm)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b):
                if bj: r[i+j]+=ai*bj
    return [r[i]-r[i+mm] for i in range(mm)]
def tower_norm(v):
    cur=v[:]; mm=len(cur)
    while mm>1:
        neg=[(-1)**i*c for i,c in enumerate(cur)]
        pr=negmulmod(cur,neg,mm)
        cur=[pr[2*i] for i in range(mm//2)]; mm//=2
    return cur[0]
LO,HI=45_000_000,600_000_000
S=200_000
in_window=0; wrong_class=0; sizes=[]; lpf_ratio=[]
import sys
for s in range(S):
    v=[random.choice((-1,0,1)) for _ in range(m)]
    if not any(v): continue
    N=abs(tower_norm(v))
    if N==0: continue
    q=N
    while q%2==0: q//=2
    d=3
    while d*d<=q and d<70000:
        while q%d==0: q//=d
        d+=2
    # q is now 1 or a prime > 70000 (cofactor of a number <= 4.3e9 after removing factors < 7e4)
    if q>1: lpf_ratio.append(math.log(q)/math.log(max(N,2)))
    if LO<=q<=HI:
        in_window+=1
        if q%32!=1: wrong_class+=1
    sizes.append(N)
S_eff=len(sizes)
print(f"NORM-SMOOTHNESS CENSUS: {S_eff} random nonzero ternary v at m=16")
print(f"  vectors whose odd norm part has a prime factor in the supercooled window [4.5e7, 6e8]: {in_window}")
print(f"  of those, violating q = 1 mod 32 (must be 0 -- degree-one forced): {wrong_class}")
# random-integer (per-prime Poisson) model prediction:
# sum over window primes p=1(32) of 1/p ~ (1/16) ln(ln HI/ln LO)
pred_frac=(1.0/16)*math.log(math.log(HI)/math.log(LO))
print(f"  random-integer model predicts: {pred_frac*S_eff:.0f}  ({pred_frac*100:.3f}% of vectors)")
print(f"  observed fraction: {in_window/S_eff*100:.3f}%   DEFICIT FACTOR = {pred_frac*S_eff/max(in_window,1):.2f}")
import statistics
print(f"\n  norm sizes: median log2|N| = {statistics.median(math.log2(x) for x in sizes):.1f}, q90 = {sorted(math.log2(x) for x in sizes)[int(0.9*S_eff)]:.1f}")
print(f"  fraction with a prime factor > 7e4 at all: {len(lpf_ratio)/S_eff*100:.1f}%")
print(f"  (random integers of size ~2^28: fraction with largest prime factor > 7e4 is ~ln(2^28/7e4)/ln(2^28) ~ 42%)")
