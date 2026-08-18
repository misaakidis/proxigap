#!/usr/bin/env python3
"""R272: exact design maximum via set-packing MILP (HiGHS).
Model: +-free 5-subsets of 8 classes, pairwise sharing <= 2 elements.
Sharing >= 3  <=>  containing a common +-free 3-core: 448 core constraints imply all conflicts.
(Level-1 SDP note: theta' of a scheme-class graph = the Delsarte LP (Schrijver) = 40.95, done.)"""
import itertools, numpy as np, time
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

subs=[]
for cls in itertools.combinations(range(8),5):
    for sgn in itertools.product((0,1),repeat=5):
        subs.append(frozenset((c,s) for c,s in zip(cls,sgn)))
n=len(subs)
cores=[]
core_idx={}
for cls in itertools.combinations(range(8),3):
    for sgn in itertools.product((0,1),repeat=3):
        T=frozenset((c,s) for c,s in zip(cls,sgn))
        core_idx[T]=len(cores); cores.append(T)
m=len(cores)
A=lil_matrix((m,n))
for j,K in enumerate(subs):
    for T3 in itertools.combinations(sorted(K),3):
        A[core_idx[frozenset(T3)],j]=1
A=A.tocsr()
print(f"set-packing MILP: {n} binaries, {m} core constraints, {A.nnz} nonzeros")
t0=time.time()
con=LinearConstraint(A, -np.inf, 1)
res=milp(c=-np.ones(n), constraints=con, bounds=Bounds(0,1), integrality=np.ones(n),
         options={"time_limit": 420, "disp": False})
val = -res.fun if res.fun is not None else None
print(f"status: {res.status} ({res.message.strip() if res.message else ''})")
print(f"best integer solution: {val}")
try:
    print(f"MIP gap info: {res.mip_gap if hasattr(res,'mip_gap') else 'n/a'}, "
          f"dual bound: {res.mip_dual_bound if hasattr(res,'mip_dual_bound') else 'n/a'}")
except Exception: pass
print(f"[{time.time()-t0:.0f}s]")
