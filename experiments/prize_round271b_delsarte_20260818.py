#!/usr/bin/env python3
"""R271b: the FULL Delsarte LP on the signed-Johnson scheme (N=8, w=5, shared elements <= 2).
Builds the scheme's P-matrix numerically (exact orbits, simultaneous diagonalization),
then solves the Delsarte LP for the certified design upper bound."""
import itertools, numpy as np

N, w, share_max = 8, 5, 2
subs=[]
for cls in itertools.combinations(range(N), w):
    for sgn in itertools.product((0,1), repeat=w):
        subs.append((sum(1<<c for c in cls), sum(1<<(2*c+s) for c,s in zip(cls,sgn))))
n=len(subs)
cm = np.array([a for a,b in subs], dtype=np.int64)   # class masks
em = np.array([b for a,b in subs], dtype=np.int64)   # element masks
def popcount(x):
    c=np.zeros(x.shape, dtype=np.int8); y=x.copy()
    while y.any(): c += (y&1).astype(np.int8); y >>= 1
    return c
# distance class matrix D[i,j] = index of (c, e)
D = np.zeros((n,n), dtype=np.int8)
classes = {}
for i in range(n):
    c = popcount(cm & cm[i]); e = popcount(em & em[i])
    for (cc,ee) in set(zip(c.tolist(), e.tolist())):
        classes.setdefault((cc,ee), len(classes))
    D[i] = [classes[(cc,ee)] for cc,ee in zip(c.tolist(), e.tolist())]
K = len(classes)
inv = {v:k for k,v in classes.items()}
print(f"universe {n}; distance classes {K}: {sorted(classes.keys())}")
# valencies
n_d = np.array([(D[0]==d).sum() for d in range(K)])
# random symmetric combination, eigendecompose
rng = np.random.default_rng(5)
coef = rng.standard_normal(K)
R = coef[D].astype(np.float64)
evals, evecs = np.linalg.eigh(R)
# cluster eigenvalues
order = np.argsort(evals); evals=evals[order]; evecs=evecs[:,order]
groups=[]; start=0
for i in range(1,n+1):
    if i==n or abs(evals[i]-evals[i-1])>1e-6:
        groups.append((start,i)); start=i
m_k=[b-a for a,b in groups]
print(f"eigenspaces: {len(groups)} with multiplicities {m_k}")
# P-matrix: P[k][d] = eigenvalue of A_d on eigenspace k = trace(Pi_k A_d)/m_k
P = np.zeros((len(groups), K))
for k,(a,b) in enumerate(groups):
    V = evecs[:,a:b]
    Pi = V @ V.T
    for d in range(K):
        P[k,d] = (Pi * (D==d)).sum() / (b-a)
# identify trivial eigenspace (P[k,d] = n_d)
k0 = int(np.argmin([abs(P[k,0]-1)+abs((P[k]-n_d)**2).sum() for k in range(len(groups))]))
# Delsarte LP: variables a_d (d allowed: e <= share_max), a_{identity}=1
# maximize sum a_d  s.t.  sum_d a_d * P[k,d]/n_d * m_k >= 0  (Q-transform >= 0), a >= 0
ident = classes[(w, w)]
allowed = [d for d in range(K) if inv[d][1] <= share_max and d != ident]
try:
    from scipy.optimize import linprog
    # vars: a_d for d in allowed. Objective: max sum -> min -sum
    A_ub=[]; b_ub=[]
    for k in range(len(groups)):
        row = [-(m_k[k]*P[k,d]/n_d[d]) for d in allowed]
        rhs = m_k[k]*P[k,ident]/n_d[ident]      # a_ident = 1 contributes
        A_ub.append(row); b_ub.append(rhs)
    res = linprog(c=[-1.0]*len(allowed), A_ub=A_ub, b_ub=b_ub, bounds=[(0,None)]*len(allowed), method='highs')
    lp_val = 1 + (-res.fun)
    print(f"DELSARTE LP bound: {lp_val:.3f}   (packing 44; search >= 26; Hoffman 112)")
except ImportError:
    print("scipy unavailable -- report P-matrix built; solve LP externally")
