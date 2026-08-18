"""ALGORITHM F, step 2 -- the TRUE minimum autocorrelation energy of sparse ternary sequences.
E(eps) := sum_{t>=1} c_t^2,  c_t = sum_k eps_k eps_{k+t}.
Prize demand at (L,w) = (128,16):  E <= 5.55.
Here: exhaustive minimum over supports x signs at feasible (L,w), to read the scaling.
"""
import numpy as np
from itertools import combinations

def min_energy(L, w):
    best = 10**9; arg = None
    nsg = 1 << (w-1)
    idx = np.arange(nsg)
    SG = np.ones((nsg, w), dtype=np.int8)
    for b in range(w-1):
        SG[:, b+1] = 1 - 2*((idx >> b) & 1)
    pairs = [(i,j) for i in range(w) for j in range(i+1,w)]
    for rest in combinations(range(1, L), w-1):
        S = (0,) + rest
        lag = {}
        for pi,(i,j) in enumerate(pairs):
            lag.setdefault(S[j]-S[i], []).append(pi)
        P = SG[:, [i for i,_ in pairs]] * SG[:, [j for _,j in pairs]]
        E = np.zeros(nsg, dtype=np.int64)
        for t, cols in lag.items():
            c = P[:, cols].sum(1)
            E += c*c
        k = int(E.argmin())
        if E[k] < best:
            best = int(E[k]); arg = (S, tuple(int(x) for x in SG[k]))
    return best, arg

print(" min_{support,signs}  E = sum_{t>=1} c_t^2   for ternary weight-w in length L")
print(f"{'w':>3} " + "".join(f"{'L='+str(L):>7}" for L in (10,12,16,20)) + f"{'  C(w,2)':>9}")
res={}
for w in (4,6,8,10):
    row=f"{w:>3} "
    for L in (10,12,16,20):
        if w>L: row+=f"{'-':>7}"; continue
        b,a = min_energy(L,w); res[(w,L)]=(b,a)
        row+=f"{b:>7}"
    row += f"{w*(w-1)//2:>9}"
    print(row)
print()
for w in (4,6,8,10):
    if (w,20) in res:
        b,(S,sg)=res[(w,20)]
        print(f"  w={w:>2}, L=20: E={b:>3}   support={S}  signs={sg}")
