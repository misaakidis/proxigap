# Coincident configuration: all n1 unpaired points at one sigma (free variable).  Work in Z[zeta_8][sigma^{+-1}].
# Gamma_{n1}(sigma) := G_{n1}(sigma,...,sigma).  Pell vector by the a-ladder with equal eta -> Lucas sequence in the multiplicity.
import sys
from math import comb
from fractions import Fraction
# ---- Z[zeta_8]: tuples (c0,c1,c2,c3), zeta^4 = -1
def zmul(x, y):
    r = [0]*4
    for i in range(4):
        if x[i] == 0: continue
        for j in range(4):
            if y[j] == 0: continue
            k = i + j
            if k >= 4: r[k-4] -= x[i]*y[j]
            else: r[k] += x[i]*y[j]
    return tuple(r)
def zadd(x, y): return tuple(a+b for a, b in zip(x, y))
def zneg(x): return tuple(-a for a in x)
def zscal(c, x): return tuple(c*a for a in x)
Z0 = (0,0,0,0); Z1 = (1,0,0,0); ZETA = (0,1,0,0); I_ = (0,0,1,0); SQ2 = (0,1,0,-1)   # sqrt2 = zeta + zeta^7 = zeta - zeta^3
assert zmul(SQ2, SQ2) == (2,0,0,0) and zmul(I_, I_) == (-1,0,0,0)
def zval(x):   # valuation at (1 - zeta), v(2) = 4; exact (no ties, see note)
    d = [sum(comb(k, j)*x[k] for k in range(4)) for j in range(4)]  # pi-expansion, zeta = 1 + pi
    best = None
    for j in range(4):
        if d[j]:
            w = j + 4*((d[j] & -d[j]).bit_length()-1)
            if best is None or w < best: best = w
    return best
# ---- Laurent polynomials: dict exp -> Z[zeta_8]
def padd(p, q):
    r = dict(p)
    for e, c in q.items():
        r[e] = zadd(r.get(e, Z0), c)
        if r[e] == Z0: del r[e]
    return r
def pneg(p): return {e: zneg(c) for e, c in p.items()}
def psub(p, q): return padd(p, pneg(q))
def pmul(p, q):
    r = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = e1 + e2; r[e] = zadd(r.get(e, Z0), zmul(c1, c2))
    return {e: c for e, c in r.items() if c != Z0}
def pscal(z, p): return {e: zmul(z, c) for e, c in p.items() if zmul(z, c) != Z0}
def pint(n): return {0: (n,0,0,0)} if n else {}
def ppow(p, k):
    r = pint(1)
    for _ in range(k): r = pmul(r, p)
    return r
SIG = {1: Z1}; SIGI = {-1: Z1}
Y = padd(SIG, SIGI)                       # y = sigma + 1/sigma
W = pscal(I_, psub(SIG, SIGI))            # w = i (sigma - 1/sigma) = tau(y)
P_SQ2 = {0: SQ2}
def pell(eta, n1):                        # a-ladder with equal eta, from (0,1)
    a, b = {}, pint(1)
    seq = [(a, b)]
    for _ in range(n1):
        a, b = psub(b, pmul(eta, a)), psub(pscal((2,0,0,0), a), pmul(eta, b))
        seq.append((a, b))
    return seq
def Qs(eta, n1):
    a, b = pell(eta, n1)[n1]
    e1 = pscal((n1,0,0,0), eta); e2 = pscal((comb(n1,2),0,0,0), ppow(eta, 2)); e3 = pscal((comb(n1,3),0,0,0), ppow(eta, 3))
    return padd(pmul(e1, a), b), padd(pmul(e3, a), pmul(e2, b))
def Gamma(n1):
    Q1, Q2 = Qs(Y, n1); Q1w, Q2w = Qs(W, n1)
    return padd(padd(pmul(Q2, Q1w), pmul(Q2w, Q1)), pscal((2*(n1-1),0,0,0), pmul(Q1, Q1w)))
def pdivexact(p, q):   # exact division of Laurent polys over Z[zeta_8]; q with leading coefficient +-1; None if not exact
    if not p: return {}
    qmax, qmin = max(q), min(q); qlead = q[qmax]
    if qlead not in ((1,0,0,0), (-1,0,0,0)): return None
    s = 1 if qlead == (1,0,0,0) else -1
    p = dict(p); r = {}
    while p and max(p) - min(p) >= qmax - qmin:
        pmax = max(p); c = p[pmax]
        term = {pmax - qmax: zscal(s, c)}
        r = padd(r, term); p = psub(p, pmul(term, q))
    return r if not p else None
def pstr(p, lim=12):
    items = sorted(p.items())
    def zs(c):
        names = ["", "z", "i", "z^3"]
        return "(" + "+".join(f"{v}{names[k]}" for k, v in enumerate(c) if v) + ")"
    s = " + ".join(f"{zs(c)}s^{e}" for e, c in items[:lim])
    return s + (" ..." if len(items) > lim else "")
def newton(p):   # Newton polygon of p(1+rho) (after multiplying by sigma^{-min}), slopes -> nu(rho) of roots (v(2) = 1)
    m = min(p); q = {e - m: c for e, c in p.items()}
    deg = max(q)
    g = [Z0]*(deg+1)
    for e, c in q.items():
        for j in range(e+1): g[j] = zadd(g[j], zscal(comb(e, j), c))
    pts = [(j, Fraction(zval(g[j]), 4)) for j in range(deg+1) if g[j] != Z0]
    # lower convex hull
    hull = []
    for pt in pts:
        while len(hull) >= 2:
            (x1,y1),(x2,y2) = hull[-2], hull[-1]
            if (y2-y1)*(pt[0]-x1) >= (pt[1]-y1)*(x2-x1): hull.pop()
            else: break
        hull.append(pt)
    segs = []
    for (x1,y1),(x2,y2) in zip(hull, hull[1:]):
        segs.append((x2-x1, -(y2-y1)/(x2-x1)))   # (number of roots, nu(rho))
    return pts[0][1], segs
if __name__ == "__main__":
    S4 = psub(ppow(SIG, 4), pint(1))
    for n1 in [3, 5, 7, 9, 11]:
        g = Gamma(n1)
        if not g: print(f"n1={n1}: Gamma = 0"); continue
        lo, hi = min(g), max(g)
        # strip (sigma^4 - 1)^k
        k = 0; h = g
        while True:
            h2 = pdivexact(h, S4)
            if h2 is None: break
            h, k = h2, k+1
        # content (gcd of coefficients as Z[zeta_8]: report min valuation and rational content)
        cont = 0
        from math import gcd
        for c in h.values():
            for v in c: cont = gcd(cont, abs(v))
        v0, segs = newton(g)
        print(f"n1={n1}: Gamma has exps [{lo},{hi}], {len(g)} terms; (s^4-1)^{k} divides; cofactor exps [{min(h)},{max(h)}], {len(h)} terms, rational content {cont}")
        print(f"      cofactor/content: {pstr({e: tuple(v//cont for v in c) for e, c in h.items()}, 14)}")
        print(f"      Newton polygon of Gamma(1+rho): v(coeff rho^0)={v0}; segments (count, nu(rho)): {[(c, str(s)) for c, s in segs]}")
