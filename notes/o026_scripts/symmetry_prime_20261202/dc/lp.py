"""Delsarte LP bound for constant-weight codes in J(v,k) with Johnson distance >= d (intersection <= k-d)."""
import sys, math
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
v, k, d = map(int, sys.argv[1:4])
C = math.comb
def E(j, t):   # Eberlein polynomial: eigenvalue P_j(t) of the distance-j relation
    return sum((-1) ** s * C(t, s) * C(k - t, j - s) * C(v - k - t, j - s) for s in range(0, j + 1))
val = [C(k, j) * C(v - k, j) for j in range(k + 1)]
K = np.array([[float(Fraction(E(j, t), val[j])) for j in range(k + 1)] for t in range(k + 1)])
js = list(range(d, k + 1))
c = -np.ones(len(js))
A_ub = -K[1:, js]; b_ub = np.ones(k)            # sum_j a_j K_j(t) >= -1
res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=[(0, None)] * len(js), method="highs")
lp = 1 + (-res.fun)
pack = C(v, k - d + 1) / C(k, k - d + 1)       # each (k-d+1)-subset in at most one codeword
print(f"J({v},{k}), distance>={d}: LP bound {lp:.6g}  packing {pack:.6g}  ratio packing/LP {pack/lp:.4f}  status {res.status}")
print(f"   LP/C(v,k-2) = 1/{C(v,k-2)/lp:.1f}   (chord threshold needs <= 1/3268 at the prize)")
