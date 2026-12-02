"""Exact Delsarte LP for J(v,k), Johnson distance >= d. Primal: max sum_j a_j s.t. -sum_j a_j K_j(t) <= 1 (t=1..k), a>=0.
Dense rational simplex, Bland's rule. Returns the exact optimum (= LP bound - 1)."""
import sys, math
from fractions import Fraction
v, k, d = map(int, sys.argv[1:4])
C = math.comb
def E(j, t): return sum((-1) ** s * C(t, s) * C(k - t, j - s) * C(v - k - t, j - s) for s in range(0, j + 1))
val = [C(k, j) * C(v - k, j) for j in range(k + 1)]
js = list(range(d, k + 1)); ts = list(range(1, k + 1))
nv, nc = len(js), len(ts)
# tableau rows: constraints; columns: vars then slacks then rhs
T = []
for b, t in enumerate(ts):
    row = [-Fraction(E(j, t), val[j]) for j in js] + [Fraction(int(i == b)) for i in range(nc)] + [Fraction(1)]
    T.append(row)
obj = [Fraction(-1)] * nv + [Fraction(0)] * nc + [Fraction(0)]   # minimize -sum
basis = [nv + i for i in range(nc)]
it = 0
while True:
    it += 1
    enter = next((c for c in range(nv + nc) if obj[c] < 0), None)   # Bland
    if enter is None: break
    ratios = [(T[r][-1] / T[r][enter], basis[r], r) for r in range(nc) if T[r][enter] > 0]
    if not ratios: print("unbounded"); sys.exit()
    _, _, lr = min(ratios)
    pv = T[lr][enter]; T[lr] = [x / pv for x in T[lr]]
    for r in range(nc):
        if r != lr and T[r][enter] != 0:
            f = T[r][enter]; T[r] = [a - f * b for a, b in zip(T[r], T[lr])]
    if obj[enter] != 0:
        f = obj[enter]; obj = [a - f * b for a, b in zip(obj, T[lr])]
    basis[lr] = enter
opt = obj[-1]  # value of -(-sum) ... objective row rhs holds +sum at optimum
bound = 1 + (opt if opt > 0 else -opt)
pack = Fraction(C(v, k - d + 1), C(k, k - d + 1))
print(f"J({v},{k}) d>={d}: EXACT LP bound {float(bound):.8g} after {it} pivots; packing/LP {float(pack/bound):.4f}; LP = C(v,k-2)/{float(Fraction(C(v,k-2))/bound):.1f}")
