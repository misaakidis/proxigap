# n1 = 5: the even part enters the certificate equation only through CC = sum of 2cos(2 theta) over the full orbits,
# and the equation is  CC = CC*(half) := -2 [C^2 u]/[C u]   (divided differences over the five unpaired nodes; C = cos 2theta, u = cos theta).
# (1) check CC* against the closed form of club.py;  (2) Galois descent: CC is negated by the octave automorphism tau
#     (z -> i^m z), so a certificate needs  CC*(half) + CC*(tau half) = 0, a condition on five points only.
import sys, math, itertools, random
from mpmath import mp, mpf, cos, sin, pi, sqrt
mp.dps = 50
n = int(sys.argv[1]); N = n//2; H = N//2
ms = list(range(1, n, 2))                      # theta = pi m / n in (0, pi), m odd: the N X-nodes
def dd(C, f):
    s = mpf(0)
    for i in range(len(C)):
        d = mpf(1)
        for l in range(len(C)):
            if l != i: d *= (C[i]-C[l])
        s += f[i]/d
    return s
def cstar_dd(mm, tau=False):
    th = [pi*m/n for m in mm]
    if tau: th = [t + pi*m/2 for t, m in zip(th, mm)]
    C = [cos(2*t) for t in th]; u = [cos(t) for t in th]
    return -2*dd(C, [c*c*x for c, x in zip(C, u)])/dd(C, [c*x for c, x in zip(C, u)])
def cstar_closed(mm):
    r2 = sqrt(2); ys = [2*cos(pi*m/n) for m in mm]; el = [mpf(1)]
    for y in ys: el = [el[0]] + [el[k]+el[k-1]*y for k in range(1, len(el))] + [el[-1]*y]
    el += [mpf(0)]*4; n1 = len(ys)
    Se = sum(el[k]*r2**(n1-1-k) for k in range(0, n1, 2)); So = sum(el[k]*r2**(n1-k) for k in range(1, n1+1, 2))
    return (n1-1) + (el[3]*Se - el[2]*So)/(el[1]*Se - So)
rng = random.Random(5)
def pairfree(mm):
    s = set(mm); return all((n-m) not in s for m in mm)
cands = [c for c in itertools.combinations(ms, 5) if pairfree(c)] if n == 32 else None
if cands is None:
    cands = []
    while len(cands) < int(sys.argv[2]):
        c = tuple(sorted(rng.sample(ms, 5)))
        if pairfree(c): cands.append(c)
mx = 0; mins = []; 
for c in cands:
    a = cstar_dd(c); b = cstar_closed(c); mx = max(mx, abs(a-b)/(1+abs(a)))
    t = cstar_dd(c, tau=True); mins.append((abs(a+t), c, a, t))
mins.sort(key=lambda r: r[0])
print(f"n = {n}: {len(cands)} five-point configurations; max relative mismatch between the two formulas for CC*: {float(mx):.2e}")
print("smallest |CC*(half) + CC*(tau half)|:")
for r in mins[:5]: print("   %.6e" % float(r[0]), r[1], "CC* = %.6f" % float(r[2]), " CC*(tau) = %.6f" % float(r[3]))
print("number with |sum| < 1e-20:", sum(1 for r in mins if r[0] < mpf(10)**-20))
