# Newton polygon (root valuations, nu(2)=1) of G''(1+pi) and of its cofactor after removing the cyclotomic roots below the horizon.
import sys
from math import comb
from fractions import Fraction
from shadow import build
from newton import lp_to_poly, poly_div_exact
def taylor_vals(P):            # P: list of (re,im) low->high in t; return list of nu_2 (with nu(1+i)=1/2) of Taylor coeffs at t=1
    out = []
    for j in range(len(P)):
        ca = sum(a * comb(k, j) for k, (a, b) in enumerate(P) if k >= j); cb = sum(b * comb(k, j) for k, (a, b) in enumerate(P) if k >= j)
        if not (ca or cb): out.append(None); continue
        z = (ca, cb); cnt = 0
        while (z[0] + z[1]) % 2 == 0:
            z = ((z[0] + z[1]) // 2, (z[1] - z[0]) // 2); cnt += 1
        out.append(Fraction(cnt, 2))
    return out
def newton_slopes(vals):      # lower convex hull of (j, val); returns list of (root valuation, multiplicity)
    pts = [(j, v) for j, v in enumerate(vals) if v is not None]
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (y2 - y1) * (p[0] - x1) >= (p[1] - y1) * (x2 - x1): hull.pop()
            else: break
        hull.append(p)
    out = []
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        out.append((-(y2 - y1) / (x2 - x1), x2 - x1))      # root valuation = -slope, multiplicity = length
    return out
ks = eval(sys.argv[1]); n0 = int(sys.argv[2])
Q1, Q2, G = build(ks); G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
P, lo = lp_to_poly(G2)
print("G'' root valuations (nu, count), positive ones:", [(str(v), c) for v, c in newton_slopes(taylor_vals(P)) if v > 0])
m = n0
while m >= 1:
    D = [(1, 0)] + [(0, 0)] * (m - 1) + [(1, 0)]
    while True:
        q = poly_div_exact(P, D)
        if q is None: break
        P = q
    m //= 2
while True:
    q = poly_div_exact(P, [(-1, 0), (1, 0)])
    if q is None: break
    P = q
print("cofactor root valuations, positive ones:", [(str(v), c) for v, c in newton_slopes(taylor_vals(P)) if v > 0])
