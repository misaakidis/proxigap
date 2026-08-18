#!/usr/bin/env python3
"""R272b: strengthened MILP: cores + element-cuts (<=14) + pair-cuts (<=2) + global Delsarte cut (<=40)."""
import itertools, numpy as np, time
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, vstack

subs=[]
for cls in itertools.combinations(range(8),5):
    for sgn in itertools.product((0,1),repeat=5):
        subs.append(frozenset((c,s) for c,s in zip(cls,sgn)))
n=len(subs)
rows=[]; rhs=[]
# 3-core constraints (<=1)
core_idx={}; cores=[]
for cls in itertools.combinations(range(8),3):
    for sgn in itertools.product((0,1),repeat=3):
        T=frozenset((c,s) for c,s in zip(cls,sgn)); core_idx[T]=len(cores); cores.append(T)
A1=lil_matrix((len(cores),n))
for j,K in enumerate(subs):
    for T3 in itertools.combinations(sorted(K),3):
        A1[core_idx[frozenset(T3)],j]=1
rows.append(A1.tocsr()); rhs.append(np.ones(len(cores)))
# element cuts: sum over K containing a fixed element <= 14
elems=[(c,s) for c in range(8) for s in (0,1)]
A2=lil_matrix((len(elems),n))
for j,K in enumerate(subs):
    for e in K: A2[elems.index(e),j]=1
rows.append(A2.tocsr()); rhs.append(np.full(len(elems),14.0))
# pair cuts: sum over K containing a fixed 2-subset <= 2
pairs=[]; pidx={}
for cls in itertools.combinations(range(8),2):
    for sgn in itertools.product((0,1),repeat=2):
        T=frozenset((c,s) for c,s in zip(cls,sgn)); pidx[T]=len(pairs); pairs.append(T)
A3=lil_matrix((len(pairs),n))
for j,K in enumerate(subs):
    for T2 in itertools.combinations(sorted(K),2):
        A3[pidx[frozenset(T2)],j]=1
rows.append(A3.tocsr()); rhs.append(np.full(len(pairs),4.0))
# global Delsarte cut
A4=lil_matrix((1,n)); A4[0,:]=1
rows.append(A4.tocsr()); rhs.append(np.array([40.0]))
A=vstack(rows).tocsr(); b=np.concatenate(rhs)
print(f"strengthened MILP: {n} binaries, {A.shape[0]} constraints, {A.nnz} nnz")
t0=time.time()
res=milp(c=-np.ones(n), constraints=LinearConstraint(A,-np.inf,b), bounds=Bounds(0,1),
         integrality=np.ones(n), options={"time_limit":460,"disp":False})
val=-res.fun if res.fun is not None else None
db = getattr(res,'mip_dual_bound',None)
print(f"status {res.status} | incumbent {val} | dual bound {db} | gap {getattr(res,'mip_gap',None)}")
print(f"[{time.time()-t0:.0f}s]")

# --- symmetry-broken re-run: fix K0 in the family (valid by vertex-transitivity) ---
print("\n--- symmetry-broken: x[K0] = 1 ---")
K0 = subs[0]
keep=[j for j,K in enumerate(subs) if len(K & K0) <= 2 or j == 0]
sub2=[subs[j] for j in keep]; n2=len(sub2)
rowsB=[]; rhsB=[]
A1b=lil_matrix((len(cores),n2))
for j,K in enumerate(sub2):
    for T3 in itertools.combinations(sorted(K),3): A1b[core_idx[frozenset(T3)],j]=1
rowsB.append(A1b.tocsr()); rhsB.append(np.ones(len(cores)))
A2b=lil_matrix((len(elems),n2))
for j,K in enumerate(sub2):
    for e in K: A2b[elems.index(e),j]=1
rowsB.append(A2b.tocsr()); rhsB.append(np.full(len(elems),14.0))
A3b=lil_matrix((len(pairs),n2))
for j,K in enumerate(sub2):
    for T2 in itertools.combinations(sorted(K),2): A3b[pidx[frozenset(T2)],j]=1
rowsB.append(A3b.tocsr()); rhsB.append(np.full(len(pairs),4.0))
A4b=lil_matrix((1,n2)); A4b[0,:]=1
rowsB.append(A4b.tocsr()); rhsB.append(np.array([40.0]))
Ab=vstack(rowsB).tocsr(); bb=np.concatenate(rhsB)
lb=np.zeros(n2); lb[0]=1.0
t0=time.time()
res2=milp(c=-np.ones(n2), constraints=LinearConstraint(Ab,-np.inf,bb), bounds=Bounds(lb,1),
          integrality=np.ones(n2), options={"time_limit":430,"disp":False})
print(f"status {res2.status} | incumbent {-res2.fun if res2.fun is not None else None} | "
      f"dual bound {getattr(res2,'mip_dual_bound',None)} | gap {getattr(res2,'mip_gap',None)} [{time.time()-t0:.0f}s]")
