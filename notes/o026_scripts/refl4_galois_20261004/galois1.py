# Galois split of the certificate polynomial G'' = -N(Q1) * Psi:  small 2-adic roots of G'', of Q1, of tau Q1 (= Q1(it)).
# Newton polygon of f(1+x) (nu(2)=1), exact cyclotomic content at the rungs, near count; and Galois-orbit invariance under <5>.
import sys, itertools
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from shadow import build, lp_sub_it, mod_1pi, ord_at_1
from fractions import Fraction
from math import comb

def gi_val(z):                      # (1+i)-adic count of a Gaussian integer; nu(2)=1 means count/2
    a, b = z
    if a == 0 and b == 0: return None
    cnt = 0
    while (a + b) % 2 == 0:
        a, b = (a + b) // 2, (b - a) // 2; cnt += 1
    return cnt

def taylor_vals(f):                 # f: {exp: (re,im)} Laurent; returns list of nu-values (Fraction) of Taylor coeffs at t=1 of t^N f
    lo = min(f); g = {e - lo: c for e, c in f.items()}; deg = max(g)
    out = []
    for j in range(deg + 1):
        ca = sum(a * comb(k, j) for k, (a, b) in g.items() if k >= j)
        cb = sum(b * comb(k, j) for k, (a, b) in g.items() if k >= j)
        c = gi_val((ca, cb))
        out.append(None if c is None else Fraction(c, 2))
    return out

def newton(vals):                   # lower convex hull of (j, v_j); returns segments (slope as Fraction = root valuation, length, height) for slope>0 part
    pts = [(j, v) for j, v in enumerate(vals) if v is not None]
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (y2 - y1) * (p[0] - x1) >= (p[1] - y1) * (x2 - x1): hull.pop()
            else: break
        hull.append(p)
    segs = []
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        if y2 < y1: segs.append((Fraction(y1 - y2, x2 - x1), x2 - x1, y1 - y2))   # root valuation = -slope
    return segs

def gdiv(a, b):
    (x, y), (u, v) = a, b
    nb = u * u + v * v; re = x * u + y * v; im = y * u - x * v
    if re % nb or im % nb: return None
    return (re // nb, im // nb)
def poly_div_exact(P, D):
    P = list(P); dD = len(D) - 1; q = [(0, 0)] * (len(P) - dD); lead = D[-1]
    for e in range(len(P) - dD - 1, -1, -1):
        c = gdiv(P[e + dD], lead)
        if c is None: return None
        q[e] = c
        for j, d in enumerate(D):
            P[e + j] = (P[e + j][0] - c[0] * d[0] + c[1] * d[1], P[e + j][1] - c[0] * d[1] - c[1] * d[0])
    if any(c != (0, 0) for c in P): return None
    return q
def exact_content(f, n0):           # orders e_m at zeta_{2m}, m = n0, n0/2, ..., 1, and at t=1; returns dict m->e (m=0 for t=1), M
    lo = min(f); P = [(0, 0)] * (max(f) - lo + 1)
    for e, c in f.items(): P[e - lo] = c
    es = {}; M = 0; m = n0
    while m >= 1:
        D = [(1, 0)] + [(0, 0)] * (m - 1) + [(1, 0)]; e = 0
        while True:
            q = poly_div_exact(P, D)
            if q is None: break
            P = q; e += 1
        es[m] = e; M += m * e; m //= 2
    D = [(-1, 0), (1, 0)]; e = 0
    while True:
        q = poly_div_exact(P, D)
        if q is None: break
        P = q; e += 1
    es[0] = e; M += e
    return es, M

def analyse(f, n0, label):
    w0 = ord_at_1(mod_1pi(f))
    segs = newton(taylor_vals(f))
    es, M = exact_content(f, n0)
    print(f"  {label:6s} w0={w0:4d} M={M:4d} near={w0-M:3d}  e_m={ {m:e for m,e in es.items() if e} }  polygon={[(str(s),L,h) for s,L,h in segs if s <= 1]}")
    return w0, M, segs, es

def run(ks, n0):
    Q1, Q2, G = build(ks)
    G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    tQ1 = lp_sub_it(Q1)
    print(f"ks={ks} n0={n0}")
    r = {}
    r['G'] = analyse(G2, n0, "G''")
    r['Q1'] = analyse(Q1, n0, "Q1")
    r['tQ1'] = analyse(tQ1, n0, "tauQ1")
    wG, wQ, wt = r['G'][0], r['Q1'][0], r['tQ1'][0]
    print(f"  w_Psi := w0(G'') - w0(Q1) - w0(tauQ1) = {wG - wQ - wt};   near(G'') - near(Q1) - near(tauQ1) = {(wG-r['G'][1]) - (wQ-r['Q1'][1]) - (wt-r['tQ1'][1])}")
    return r

if __name__ == "__main__":
    n0 = int(sys.argv[1]); 
    for s in sys.argv[2:]:
        run(eval(s), n0)
