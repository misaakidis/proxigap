import numpy as np, itertools
m=128;u=256
def delta_exact(v):
    acc=[0]*m
    idx=[j for j in range(m) if v[j]]
    for i in idx:
        for j in idx:
            if i==j: continue
            e=(i-j)%u
            acc[e%m]+=(1 if e<m else -1)*v[i]*v[j]
    return sum(a*a for a in acc[1:])
# the 512 subgroup minimizers (Delta=32) from the dense enumeration
n=16
bits=np.arange(1<<n,dtype=np.uint32)
E=np.zeros((1<<n,n),dtype=np.int64)
for h in range(n): E[:,h]=1-2*((bits>>h)&1).astype(np.int64)
D=np.zeros(1<<n,dtype=np.int64)
for d in range(1,n):
    idx=(np.arange(n)+d)%n
    s=np.where((np.arange(n)+d)>=n,-1,1)
    D+=((E*E[:,idx]*s).sum(axis=1))**2
wins=np.nonzero(D==32)[0]
print(f"subgroup minimizers: {len(wins)} at Delta=32")
# perturb: move ONE support point of a minimizer off the subgroup; keep its sign; min over all moves
best_pert=10**9; costs=[]
for wdx in wins[:64]:
    eps=[1-2*((int(wdx)>>h)&1) for h in range(n)]
    base=[0]*m
    for h in range(n): base[8*h]=eps[h]
    loc=10**9
    for h in range(n):
        for dest in range(m):
            if base[dest]!=0 or dest%8==0: continue
            v=base[:]
            v[8*h]=0; v[dest]=eps[h]
            dd=delta_exact(v)
            if dd<loc: loc=dd
    costs.append(loc)
    if loc<best_pert: best_pert=loc
print(f"one-point perturbation of Delta=32 states (64 minimizers x 16 points x 112 destinations):")
print(f"  min Delta after perturbation = {best_pert}   (island depth: 32 -> {best_pert})")
print(f"  per-minimizer best-perturbation quartiles: {sorted(costs)[len(costs)//4]}, {sorted(costs)[len(costs)//2]}, {sorted(costs)[3*len(costs)//4]}")
