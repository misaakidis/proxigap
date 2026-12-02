import sys, math
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
v, k, d = map(int, sys.argv[1:4])
C = math.comb
def E(j, t): return sum((-1) ** s * C(t, s) * C(k - t, j - s) * C(v - k - t, j - s) for s in range(0, j + 1))
val = [C(k, j) * C(v - k, j) for j in range(k + 1)]
js = list(range(d, k + 1)); ts = list(range(1, k + 1))
Kx = [[Fraction(E(j, t), val[j]) for t in ts] for j in js]
s = [max(abs(float(Kx[a][b])) for a in range(len(js))) for b in range(len(ts))]
A = np.array([[float(Kx[a][b]) / s[b] for b in range(len(ts))] for a in range(len(js))])
cost = np.array([1.0 / sb for sb in s])
res = linprog(cost, A_ub=A, b_ub=-np.ones(len(js)), bounds=[(0, None)] * len(ts), method="highs", options={"presolve": True})
print("status", res.status, res.message[:60])
if res.status == 0:
    g = res.x
    for infl in (1.0, 1.000001, 1.0001, 1.01, 1.1):
        f = [Fraction(float(g[b] / s[b]) * infl) for b in range(len(ts))]
        worst = max(sum(f[b] * Kx[a][b] for b in range(len(ts))) for a in range(len(js)))
        if worst <= -1:
            bound = 1 + sum(f); pack = Fraction(C(v, k - d + 1), C(k, k - d + 1))
            print(f"J({v},{k}) d>={d}: RIGOROUS bound {float(bound):.6g} (inflation {infl}); packing/bound {float(pack/bound):.4f}; bound = C(v,k-2)/{float(Fraction(C(v,k-2))/bound):.1f}")
            break
    else:
        print("verification failed; float LP value", 1 + float(sum(g / np.array(s))))
