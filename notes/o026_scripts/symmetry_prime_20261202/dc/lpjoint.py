"""Exact Delsarte LP on J(v,k) (k = pair-part size) for the pierced family: a_1 <= A1MAX (each set has 0 or k neighbours at
Johnson distance 1, inside one near-CA (k+1)-set), a_j >= 0 for j >= 2.  Output: max |pierced| and c_bar = k*|pierced|/C(v,k-1)."""
import sys, math
from fractions import Fraction
v, k = map(int, sys.argv[1:3]); A1MAX = k
C = math.comb
def E(j, t): return sum((-1) ** s * C(t, s) * C(k - t, j - s) * C(v - k - t, j - s) for s in range(0, j + 1))
val = [C(k, j) * C(v - k, j) for j in range(k + 1)]
js = list(range(1, k + 1)); nv = len(js)
rows = []
for t in range(1, k + 1):
    rows.append(([-Fraction(E(j, t), val[j]) for j in js], Fraction(1)))
rows.append(([Fraction(int(j == 1)) for j in js], Fraction(A1MAX)))
nc = len(rows)
T = [r + [Fraction(int(i == b)) for i in range(nc)] + [rhs] for b, (r, rhs) in enumerate(rows)]
obj = [Fraction(-1)] * nv + [Fraction(0)] * nc + [Fraction(0)]
basis = [nv + i for i in range(nc)]
while True:
    enter = next((c for c in range(nv + nc) if obj[c] < 0), None)
    if enter is None: break
    cand = [(T[r][-1] / T[r][enter], basis[r], r) for r in range(nc) if T[r][enter] > 0]
    _, _, lr = min(cand); pv = T[lr][enter]; T[lr] = [x / pv for x in T[lr]]
    for r in range(nc):
        if r != lr and T[r][enter] != 0:
            f = T[r][enter]; T[r] = [a - f * b for a, b in zip(T[r], T[lr])]
    f = obj[enter]; obj = [a - f * b for a, b in zip(obj, T[lr])]; basis[lr] = enter
size = 1 + obj[-1]
cbar = k * size / C(v, k - 1)
a1 = next((T[r][-1] for r in range(nc) if basis[r] == 0), Fraction(0))
print(f"J({v},{k}): max |pierced| = {float(size):.6g}; c_bar <= {float(cbar):.5f}; optimal a_1 = {float(a1):.3f}")
