import numpy as np, sys
sys.path.insert(0,'experiments')
from uline_energy import subgroup
def R3_set(A,p):
    A=np.array(sorted(set(int(a)%p for a in A)),dtype=np.int64); s=len(A); sq=(A*A)%p
    ps=((A[:,None]+A[None,:])%p).ravel(); pq=((sq[:,None]+sq[None,:])%p).ravel()
    keys=np.empty(s*s*s,dtype=np.int64)
    for k in range(s): keys[k*s*s:(k+1)*s*s]=((ps+A[k])%p)*p+((pq+sq[k])%p)
    _,c=np.unique(keys,return_counts=True); return int(np.sum(c.astype(np.int64)**2))
def D3(s): return 6*s**3-9*s**2+4*s
def E(p,s): return R3_set(subgroup(p,s)[0],p)-D3(s)

# fixed p, tower of s; measure consecutive ratio E(s)/E(2s) (target 1/8) where both nonzero
print("At fixed p: E(mu_s) across the 2-tower, consecutive ratio E(s)/E(2s) [target 1/8=0.125]:")
for p in [12289, 40961, 65537, 61441, 59393]:
    twopart=1; pp=p-1
    while pp%2==0: pp//=2; twopart*=2
    smax=min(256, twopart)
    ss=[16,32,64,128,256]; ss=[s for s in ss if s<=smax]
    Es={s:E(p,s) for s in ss}
    line=f"p={p:>6} (2-part {twopart}): " + "  ".join(f"E({s})={Es[s]}" for s in ss)
    print(line)
    ratios=[]
    for i in range(len(ss)-1):
        s,s2=ss[i],ss[i+1]
        if Es[s2]: ratios.append(f"E({s})/E({s2})={Es[s]/Es[s2]:.4f}")
    if ratios: print("       ratios: " + "  ".join(ratios))
