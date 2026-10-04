# Newton polygon of G''(1+x) with the residue polynomial of every segment (over F_2), and the folded configuration per rung.
# Claim tested: on a segment of slope 1/m the residue polynomial p(Z) in F_2[Z] (Z = U^m, U = residue of x/pi_m) factors as
# (Z+1)^{e_m} * q(Z); every irreducible factor of q of degree f gives a near block of f*m roots with residue field F_{2^f}.
import sys, os
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shadow import build
from math import comb, gcd
from fractions import Fraction

def integer_G(ks):
    Q1, Q2, G = build(ks)
    G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    assert all(a == 0 for a, b in G2.values())
    return {e: b for e, (a, b) in G2.items() if b}

def x_coeffs(f):
    D = -min(f); deg = max(f) + D
    c = [0] * (deg + 1)
    for e, g in f.items():
        E = e + D
        for j in range(E + 1):
            c[j] += g * comb(E, j)
    return c

def v2(n):
    if n == 0: return None
    v = 0
    while n % 2 == 0: n //= 2; v += 1
    return v

def lower_hull(pts):
    # pts sorted by j; returns vertices of the lower convex hull
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            # cross product to check convexity (lower hull: keep right turns)
            if (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1) <= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    return hull

# F_2[Z] utilities with ints as bitmasks
def f2_degree(a): return a.bit_length() - 1
def f2_mod(a, b):
    db = f2_degree(b)
    while a and f2_degree(a) >= db:
        a ^= b << (f2_degree(a) - db)
    return a
def f2_mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    return r
def f2_divexact(a, b):
    q = 0; db = f2_degree(b)
    while a and f2_degree(a) >= db:
        s = f2_degree(a) - db; q |= 1 << s; a ^= b << s
    assert a == 0
    return q
def f2_irreducibles(maxdeg):
    irr = []
    for d in range(1, maxdeg + 1):
        for p in range(1 << d, 1 << (d + 1)):
            if all(f2_mod(p, q) for q in irr if f2_degree(q) <= d // 2):
                irr.append(p)
    return irr
IRR = f2_irreducibles(12)
def f2_factor(a):
    fac = []
    for q in IRR:
        while f2_degree(a) >= f2_degree(q) and f2_mod(a, q) == 0:
            a = f2_divexact(a, q); fac.append(q)
        if a == 1: break
    assert a == 1, a
    return fac
def f2_str(p):
    terms = [("Z^%d" % i if i > 1 else ("Z" if i == 1 else "1")) for i in range(f2_degree(p), -1, -1) if (p >> i) & 1]
    return "+".join(terms)

def analyse(ks, n0, upto=None):
    f = integer_G(ks)
    c = x_coeffs(f)
    w0 = next(j for j in range(len(c)) if c[j] % 2)
    # points up to w0 (segments of positive slope)
    pts = [(j, v2(c[j])) for j in range(w0 + 1) if c[j] != 0]
    hull = lower_hull(pts)
    out = []
    for (j1, v1), (j2, v2_) in zip(hull, hull[1:]):
        if v1 <= v2_: continue
        s = Fraction(v1 - v2_, j2 - j1)
        L = s.denominator            # points on the line are spaced by L
        # residue polynomial: which lattice points on the line carry a coefficient of exactly that valuation
        p = 0
        for i in range(0, (j2 - j1) // L + 1):
            j = j1 + i * L; v = v1 - i * s.numerator
            if c[j] != 0 and v2(c[j]) == v: p |= 1 << i
        fac = f2_factor(p)
        out.append((s, j2 - j1, v1 - v2_, p, fac))
    return w0, out

def folded(ks, m):
    # multiplicities of the reflection classes {r, -r} mod 2m
    from collections import Counter
    cl = Counter(min(k % (2 * m), (-k) % (2 * m)) for k in ks)
    return sorted(cl.values(), reverse=True)

if __name__ == "__main__":
    n0 = 64
    configs = [[61, 53, 13, -39, -31, 5, -27], [33, -19, 21, 49, 57, 41, -3], [-43, 49, 57, 5, 9, 37, 41],
               [21, 53, 9, -47, -3, 13, -31], [17, -31, 57, -23, -55, -39, 5], [29, -55, -3, 41, 13, -59, 45],
               [-15, -43, 13, 9, 25, -27, 17], [17, 45, 21, -55, -3, 41, 37], [45, 61, 29, 9, 33, -23, -63],
               [29, -27, -63, 57, 49, 9, -39], [1, 41, 57, -35, -39, -51, -3], [-11, -27, -3, -59, 13, -19, 25],
               [57, -51, -35, -55, 53, 17, 5], [-11, 49, 29, 21, -7, 37, 9]]
    for ks in configs:
        w0, segs = analyse(ks, n0)
        print(f"ks={ks} w0={w0}")
        for s, L, H, p, fac in segs:
            kind = "rung 1/%d" % s.denominator if s.numerator == 1 else "slope %s" % s
            print(f"   nu={str(s):>5} length={L:>3} height={H}  residue poly {f2_str(p):<30} = " + " * ".join("(%s)" % f2_str(q) for q in fac))
        print("   folded multiplicities per rung m (classes mod 2m):", {m: folded(ks, m) for m in (2, 4, 8, 16, 32, 64)})
