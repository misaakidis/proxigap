# Check: the x = t-1 expansion of G'' agrees mod 4 below degree n0 with that of G'' reduced mod t^{2n0}-1
# (the polygon group ring over Z/4), and (Steep) <=> c_j = 0 mod 4 for j <= w0 - n0 when w0 < 2 n0.
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shadow import build, horizon
from math import comb

def integer_G(ks):
    Q1, Q2, G = build(ks)
    G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    assert all(a == 0 for a, b in G2.values()), "G/2 should be purely imaginary"
    return {e: b for e, (a, b) in G2.items() if b}, G2

def x_coeffs(f, J, D=None):
    # f: {exp: int} Laurent; return c_j for j < J of (1+x)^D f(1+x), D = -min exp by default (same D for a fold!)
    if D is None: D = -min(f)
    c = [0] * J
    for e, g in f.items():
        E = e + D
        for j in range(min(J, E + 1)):
            c[j] += g * comb(E, j)
    return c

def v2(n):
    if n == 0: return 10**9
    v = 0
    while n % 2 == 0: n //= 2; v += 1
    return v

def fold(f, N):
    h = {}
    for e, g in f.items():
        h[e % N] = h.get(e % N, 0) + g
    return {e: g for e, g in h.items() if g}

for ks in [[61, 53, 13, -39, -31, 5, -27], [33, -19, 21, 49, 57, 41, -3], [-43, 49, 57, 5, 9, 37, 41],
           [21, 53, 9, -47, -3, 13, -31], [17, -31, 57, -23, -55, -39, 5], [29, -55, -3, 41, 13, -59, 45]]:
    n0 = 64
    f, G2 = integer_G(ks)
    w0, ms = horizon(G2)
    J = 3 * n0
    D = -min(f); c = x_coeffs(f, J, D)
    assert min(j for j in range(J) if c[j] % 2) == w0, (w0,)
    fN = fold(f, 2 * n0)
    cN = x_coeffs(fN, J, D)
    agree4 = all((c[j] - cN[j]) % 4 == 0 for j in range(n0))
    agree8 = all((c[j] - cN[j]) % 8 == 0 for j in range(n0 // 2))
    agree16 = all((c[j] - cN[j]) % 16 == 0 for j in range(n0 // 4))
    first_bad4 = next((j for j in range(n0, J) if (c[j] - cN[j]) % 4), None)
    # Newton polygon last slope of c (integer vertices): min over j<w0 of v2(c_j)/(w0-j)
    slopes = [(v2(c[j]) / (w0 - j), j) for j in range(w0) if c[j]]
    smin, jmin = min(slopes)
    h = min(j for j in range(w0) if c[j] % 4)          # order of the second digit
    zero4 = all(c[j] % 4 == 0 for j in range(w0 - n0 + 1)); zero8 = all(c[j] % 8 == 0 for j in range(max(0, w0 - 2*n0 + 1)))
    fN2 = fold(f, 4 * n0); cN2 = x_coeffs(fN2, J, D); agree4_up = all((c[j] - cN2[j]) % 4 == 0 for j in range(2*n0))
    print(f"ks={ks} w0={w0} (<2n0: {w0 < 2*n0})  mod4 agree j<n0: {agree4}  mod8 j<n0/2: {agree8}  mod16 j<n0/4: {agree16}"
          f"  first mod-4 disagreement at j={first_bad4}")
    print(f"   h={h} b=w0-h={w0-h}  min slope 1/{1/smin:.4g} at j={jmin}  (Steep)={smin > 1/n0}  c_j=0 mod 4 for j<=w0-n0: {zero4}  c_j=0 mod 8 for j<=w0-2n0: {zero8}  mod-4 agreement with the 4n0-fold for j<2n0: {agree4_up}")
