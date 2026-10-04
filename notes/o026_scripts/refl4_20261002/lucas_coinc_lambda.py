# Coincident certificate polynomial in Lambda = sigma^4 + sigma^-4: integer coefficients, leading constant,
# irreducibility (sympy), 2-adic Newton polygons of Gamma(1+rho) and of P(mu-2), real roots.  Runs in seconds.
# P_{n1}(Lambda), Lambda = sigma^4 + sigma^-4 = V_4(y): integer coefficients, leading constant, 2-adic Newton polygon of P(mu - 2), real roots.
import sys, time
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lucas_coinc import *
from fractions import Fraction
import numpy as np
def to_lambda(h):          # h palindromic Laurent poly in X = sigma^4 (exps multiples of 4), pure-imaginary coefficients -> integer poly in Lambda
    exps = sorted(h); assert all(e % 4 == 0 for e in exps)
    lo, hi = exps[0]//4, exps[-1]//4; mid = Fraction(lo + hi, 2); assert mid.denominator == 1; mid = int(mid)
    coef = {}
    for e, c in h.items():
        assert c[0] == 0 and c[1] == 0 and c[3] == 0, c      # pure imaginary
        coef[e//4 - mid] = c[2]
    d = hi - mid
    # X^j + X^-j = T_j(Lambda) (Chebyshev-like: C_j(L) with C_0 = 2, C_1 = L, C_{j+1} = L C_j - C_{j-1})
    C = [[2], [0, 1]]
    for j in range(2, d+1):
        LC = [0] + C[-1]; prev = C[-2] + [0]*(len(LC) - len(C[-2]))
        C.append([a - b for a, b in zip(LC, prev)])
    P = [0]*(d+1)
    for j in range(0, d+1):
        cj = coef.get(j, 0); assert coef.get(-j, 0) == cj
        if j == 0: P[0] += cj
        else:
            for k, v in enumerate(C[j]): P[k] += cj*v
    return P    # P[k] = coefficient of Lambda^k
def v2(x): return (x & -x).bit_length() - 1 if x else None
def newton_int(P):   # Newton polygon at 2 of integer poly P[k] Lambda^k
    pts = [(k, v2(c)) for k, c in enumerate(P) if c]
    hull = []
    for pt in pts:
        while len(hull) >= 2:
            (x1,y1),(x2,y2) = hull[-2], hull[-1]
            if (y2-y1)*(pt[0]-x1) >= (pt[1]-y1)*(x2-x1): hull.pop()
            else: break
        hull.append(pt)
    return [(x2-x1, Fraction(-(y2-y1), x2-x1)) for (x1,y1),(x2,y2) in zip(hull, hull[1:])]
def shift(P, s):     # P(mu + s)
    from math import comb
    Q = [0]*len(P)
    for k, c in enumerate(P):
        for j in range(k+1): Q[j] += c*comb(k, j)*s**(k-j)
    return Q
import sympy as sp
from math import comb, gcd
S4 = psub(ppow(SIG, 4), pint(1)); L = sp.symbols('L')
for n1 in ([int(x) for x in sys.argv[1:]] or [5,7,9,11,13,15,17,19]):
    g = Gamma(n1); h = g; k = 0
    while True:
        h2 = pdivexact(h, S4)
        if h2 is None: break
        h, k = h2, k+1
    s0 = (-min(h)) % 4; h = {e + s0: c for e, c in h.items()}
    P = to_lambda(h); cont = 0
    for c in P: cont = gcd(cont, abs(c))
    Pn = [c//cont for c in P]
    if Pn[-1] < 0: Pn = [-c for c in Pn]; cont = -cont
    m = (n1-1)//2
    top = cont*Pn[-1]; pred = (-1)**m * 2**9 * comb(m+1,3)*comb(m+2,3)
    poly = sp.Poly(sum(c*L**i for i, c in enumerate(Pn)), L)
    fac = sp.factor_list(poly.as_expr())
    nfac = len(fac[1])
    # Newton polygon of Gamma(1+rho) directly (roots' nu(sigma-1))
    v0, segs = newton(g)
    print(f"n1={n1}: k={k}, top coeff of Gamma = {top} vs (-1)^m 2^9 C(m+1,3)C(m+2,3) = {pred} {'OK' if top==pred else 'MISMATCH'}; "
          f"P irreducible: {nfac==1 and fac[1][0][1]==1}; Gamma(1+rho) polygon: {[(c, str(s)) for c, s in segs]}; "
          f"mu-polygon: {[(c, str(s)) for c, s in newton_int(shift(Pn, -2))]}; disc v2 = {v2(abs(int(sp.discriminant(poly))))}")
    sys.stdout.flush()
