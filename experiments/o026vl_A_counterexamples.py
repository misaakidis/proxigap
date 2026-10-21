#!/usr/bin/env python3
"""o026vl_A_counterexamples.py -- refutation attempts on Conjecture A at rate 1/2, margin 2 (round note section 198; lane L draft
DRAFT_s_A_cex.md): the (M2) counterexample, the charge lemma, the parity theorem, and the sporadic counts at N = 16, 32.

OBJECT.  t = N/2 - 2; coordinate-line windows D_{j,j'} = e_j e_j' - e_{j-1} e_{j'+1}, (j, j') = (t + 1 - c2, t - c1), 0 <= c1 < c2 < t + 2
(including the degenerate windows j = 0: e_{j'} = 0).  Exact arithmetic in Z[zeta_N] = Z[x]/(x^{N/2} + 1); random-point tests modulo
P = 2^61 - 4351.  Cosets are taken modulo the scaling line.  Sporadic = no direction in the pool (singles, ties, inverse ties, rigid
mu_M-coset moves, all signed supports 3, all subset scalings of any support).

CLAIMS (each an assert):
 A1 [P, exact]  the (M2) counterexample: T = {0,1,2,6,8,9,10,11,14,16,17,18,20,26} in Z/32, Q = {6,9,10,11}, R = T minus Q:
     e_4(R) = e_5(R) = e_6(R) = 0, e_7(R) + e_4(Q) e_3(R) = 0, and e_7 vanishes identically on the 3-parameter torsion coset
     R u {q1 y1 y2 y3, q2/y1, q3/y2, q4/y3} (symbolic in Z[zeta_32][y1, y2, y3, inverses]; 15 coefficients, all zero).
 A2 [P, exact]  all 43 charge orbits of the window (0, 7) at N = 32 satisfy the charge-lemma conditions exactly (gap (4, 5, 6) in e(R),
     |Q| = 4), and each coset lies in the variety (random-point test at 3 points).
 A3 [P]  parity theorem: for t = 2^k - 2 (k = 4..8), K_{j,j'} = C(t,j)C(t,j') - C(t,j-1)C(t,j'+1) is odd iff j + j' is even; hence
     D_{j,j'}(T) is a (1 - zeta)-adic unit for every T when j + j' is even (checked: N(D) odd on 40 random sets x 4 even windows, N = 32).
 A4 [T, exact]  N = 16 census (all 8008 six-subsets, 28 windows): zeros exactly in the 12 windows with j + j' odd, 1824 zero incidences,
     72 Aff(Z/16)-orbits, every orbit with a pool direction: S(16) = 0.
 A5 [T]  N = 32 census, frozen from the scratch run lanes/L/sporadic (enum_zeros.c over the 206 253 075 sets containing 0, x 120
     windows; orbits.py; classify.py; subset_scan.py; verify_exact.py; 2026-10-21, about 1 h): 5 589 376 zero incidences in the 56 odd
     windows, 18 564 orbits, 18 490 on cosets, 74 sporadic, 86 with an inseparable non-mirror coset.  Re-verified here: the 74 sporadic
     representatives are exact zeros with no pool direction, and their orbit sizes recomputed from Aff(Z/32) give
     S(32) = 25 088 sporadic incidences.
 A6 [T]  N = 32 shape calibration (antipodal bulk of 5 pairs + 4 singles in e_7 = 0, all 4368 bulks): 48 degenerate bulks
     (e_2(U) = e_3(U) = 0), 46 208 zeros from non-degenerate bulks.
 (S(64) ~ 1.2e7 sporadic sets of this shape is a sampled estimate, lanes/L/sporadic/shape64.log, 8000 of 3.47e8 bulks; not asserted.)
Runtime: about 3 min on one core (191 s measured), about 55 MB.  The prize is not proved.
"""
import itertools, random, math, time
import numpy as np

P = 2305843009213689601
SPORADIC_32 = [(7, 14, (0, 1, 2, 3, 4, 5, 6, 7, 10, 17, 19, 21, 22, 23), 112), (7, 14, (0, 1, 2, 3, 4, 5, 6, 9, 12, 18, 20, 21, 22, 24), 224), (7, 14, (0, 1, 2, 8, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24), 224), (7, 14, (0, 1, 2, 4, 6, 7, 8, 10, 11, 12, 15, 22, 23, 24), 224), (7, 14, (0, 1, 2, 3, 5, 6, 7, 8, 9, 16, 18, 22, 23, 24), 112), (7, 14, (0, 1, 2, 3, 4, 6, 7, 11, 12, 18, 20, 22, 23, 24), 224), (7, 14, (0, 1, 3, 4, 6, 7, 8, 9, 11, 14, 15, 17, 19, 25), 224), (7, 14, (0, 1, 2, 3, 4, 7, 10, 11, 12, 13, 16, 17, 19, 25), 224), (7, 14, (0, 1, 2, 3, 4, 6, 8, 9, 12, 13, 14, 18, 20, 25), 224), (7, 14, (0, 2, 3, 4, 5, 6, 7, 8, 10, 11, 14, 20, 21, 25), 224), (7, 14, (0, 1, 3, 4, 5, 6, 7, 8, 9, 11, 16, 21, 23, 25), 224), (7, 14, (0, 1, 2, 3, 4, 6, 7, 9, 12, 17, 19, 22, 23, 25), 112), (7, 14, (0, 1, 2, 3, 5, 6, 7, 11, 14, 19, 21, 22, 23, 25), 224), (7, 14, (0, 1, 2, 3, 6, 11, 16, 17, 18, 19, 21, 22, 23, 25), 112), (7, 14, (0, 1, 2, 4, 5, 6, 8, 10, 11, 12, 17, 22, 24, 25), 224), (7, 14, (0, 1, 2, 3, 5, 6, 8, 9, 11, 16, 18, 22, 24, 25), 112), (7, 14, (0, 1, 2, 3, 7, 13, 14, 15, 17, 19, 21, 23, 24, 25), 224), (7, 14, (0, 1, 2, 3, 6, 8, 9, 15, 16, 18, 22, 23, 24, 25), 112), (7, 14, (0, 1, 2, 3, 6, 10, 11, 12, 13, 16, 18, 19, 20, 26), 224), (7, 14, (0, 1, 2, 3, 4, 5, 6, 8, 9, 12, 13, 18, 22, 26), 224), (7, 14, (0, 1, 2, 3, 6, 12, 14, 16, 17, 18, 19, 20, 22, 26), 112), (7, 14, (0, 1, 2, 3, 6, 11, 12, 16, 18, 19, 20, 22, 23, 26), 224), (7, 14, (0, 2, 3, 4, 5, 6, 7, 10, 14, 19, 21, 22, 23, 26), 112), (7, 14, (0, 1, 3, 5, 7, 12, 16, 17, 19, 20, 21, 22, 23, 26), 56), (7, 14, (0, 1, 2, 7, 8, 12, 14, 16, 17, 20, 22, 23, 24, 26), 56), (7, 14, (0, 1, 2, 3, 6, 9, 11, 12, 13, 18, 19, 23, 25, 26), 224), (10, 13, (0, 2, 4, 5, 6, 7, 8, 9, 10, 12, 14, 21, 23, 25), 56), (2, 13, (0, 1, 2, 3, 4, 5, 6, 7, 8, 17, 19, 20, 21, 23), 56), (2, 13, (0, 1, 3, 5, 6, 14, 16, 17, 18, 19, 20, 21, 22, 24), 56), (5, 12, (0, 1, 2, 3, 4, 12, 14, 16, 17, 18, 19, 20, 22, 24), 56), (5, 12, (0, 2, 3, 4, 5, 6, 7, 9, 14, 18, 19, 21, 23, 25), 56), (5, 12, (0, 1, 4, 5, 6, 7, 8, 9, 14, 17, 20, 21, 23, 25), 112), (5, 12, (0, 1, 2, 3, 6, 12, 14, 16, 17, 18, 19, 20, 22, 26), 112), (5, 12, (0, 1, 2, 4, 8, 11, 12, 14, 16, 17, 18, 20, 22, 27), 56), (1, 12, (0, 1, 2, 3, 4, 5, 6, 7, 8, 17, 19, 20, 21, 23), 56), (1, 12, (0, 1, 3, 5, 6, 14, 16, 17, 18, 19, 20, 21, 22, 24), 56), (4, 11, (0, 1, 2, 3, 5, 10, 16, 17, 18, 19, 20, 21, 22, 24), 112), (4, 11, (0, 1, 2, 4, 6, 7, 8, 9, 10, 16, 17, 18, 23, 25), 112), (3, 10, (0, 1, 2, 3, 5, 10, 16, 17, 18, 19, 20, 21, 22, 24), 112), (3, 10, (0, 1, 2, 4, 6, 7, 8, 9, 10, 16, 17, 18, 23, 25), 112), (6, 9, (0, 1, 2, 3, 8, 13, 15, 16, 17, 18, 19, 21, 23, 24), 112), (2, 9, (0, 1, 2, 3, 4, 12, 14, 16, 17, 18, 19, 20, 22, 24), 56), (2, 9, (0, 2, 3, 4, 5, 6, 7, 9, 14, 18, 19, 21, 23, 25), 56), (2, 9, (0, 1, 4, 5, 6, 7, 8, 9, 14, 17, 20, 21, 23, 25), 112), (2, 9, (0, 1, 2, 3, 6, 12, 14, 16, 17, 18, 19, 20, 22, 26), 112), (2, 9, (0, 1, 2, 4, 8, 11, 12, 14, 16, 17, 18, 20, 22, 27), 56), (5, 8, (0, 1, 2, 3, 8, 13, 15, 16, 17, 18, 19, 21, 23, 24), 112), (0, 7, (0, 1, 2, 3, 4, 5, 6, 7, 10, 17, 19, 21, 22, 23), 112), (0, 7, (0, 1, 2, 3, 4, 5, 6, 9, 12, 18, 20, 21, 22, 24), 224), (0, 7, (0, 1, 2, 8, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24), 224), (0, 7, (0, 1, 2, 4, 6, 7, 8, 10, 11, 12, 15, 22, 23, 24), 224), (0, 7, (0, 1, 2, 3, 5, 6, 7, 8, 9, 16, 18, 22, 23, 24), 112), (0, 7, (0, 1, 2, 3, 4, 6, 7, 11, 12, 18, 20, 22, 23, 24), 224), (0, 7, (0, 1, 3, 4, 6, 7, 8, 9, 11, 14, 15, 17, 19, 25), 224), (0, 7, (0, 1, 2, 3, 4, 7, 10, 11, 12, 13, 16, 17, 19, 25), 224), (0, 7, (0, 1, 2, 3, 4, 6, 8, 9, 12, 13, 14, 18, 20, 25), 224), (0, 7, (0, 2, 3, 4, 5, 6, 7, 8, 10, 11, 14, 20, 21, 25), 224), (0, 7, (0, 1, 3, 4, 5, 6, 7, 8, 9, 11, 16, 21, 23, 25), 224), (0, 7, (0, 1, 2, 3, 4, 6, 7, 9, 12, 17, 19, 22, 23, 25), 112), (0, 7, (0, 1, 2, 3, 5, 6, 7, 11, 14, 19, 21, 22, 23, 25), 224), (0, 7, (0, 1, 2, 3, 6, 11, 16, 17, 18, 19, 21, 22, 23, 25), 112), (0, 7, (0, 1, 2, 4, 5, 6, 8, 10, 11, 12, 17, 22, 24, 25), 224), (0, 7, (0, 1, 2, 3, 5, 6, 8, 9, 11, 16, 18, 22, 24, 25), 112), (0, 7, (0, 1, 2, 3, 7, 13, 14, 15, 17, 19, 21, 23, 24, 25), 224), (0, 7, (0, 1, 2, 3, 6, 8, 9, 15, 16, 18, 22, 23, 24, 25), 112), (0, 7, (0, 1, 2, 3, 6, 10, 11, 12, 13, 16, 18, 19, 20, 26), 224), (0, 7, (0, 1, 2, 3, 4, 5, 6, 8, 9, 12, 13, 18, 22, 26), 224), (0, 7, (0, 1, 2, 3, 6, 12, 14, 16, 17, 18, 19, 20, 22, 26), 112), (0, 7, (0, 1, 2, 3, 6, 11, 12, 16, 18, 19, 20, 22, 23, 26), 224), (0, 7, (0, 2, 3, 4, 5, 6, 7, 10, 14, 19, 21, 22, 23, 26), 112), (0, 7, (0, 1, 3, 5, 7, 12, 16, 17, 19, 20, 21, 22, 23, 26), 56), (0, 7, (0, 1, 2, 7, 8, 12, 14, 16, 17, 20, 22, 23, 24, 26), 56), (0, 7, (0, 1, 2, 3, 6, 9, 11, 12, 13, 18, 19, 23, 25, 26), 224), (1, 4, (0, 2, 4, 5, 6, 7, 8, 9, 10, 12, 14, 21, 23, 25), 56)]
CHARGE_32 = [((0, 1, 2, 6, 8, 9, 10, 11, 14, 16, 17, 18, 20, 26), (6, 9, 10, 11)), ((0, 1, 2, 5, 8, 9, 10, 12, 14, 16, 17, 18, 20, 26), (5, 9, 10, 12)), ((0, 1, 2, 6, 7, 8, 11, 12, 14, 16, 17, 18, 20, 26), (6, 7, 11, 12)), ((0, 1, 2, 4, 8, 9, 11, 12, 14, 16, 17, 18, 20, 26), (4, 9, 11, 12)), ((0, 1, 2, 3, 8, 10, 11, 12, 14, 16, 17, 18, 20, 26), (3, 10, 11, 12)), ((0, 1, 2, 6, 7, 8, 10, 13, 14, 16, 17, 18, 20, 26), (6, 7, 10, 13)), ((0, 1, 2, 4, 8, 9, 10, 13, 14, 16, 17, 18, 20, 26), (4, 9, 10, 13)), ((0, 1, 2, 5, 7, 8, 11, 13, 14, 16, 17, 18, 20, 26), (5, 7, 11, 13)), ((0, 1, 2, 3, 8, 9, 11, 13, 14, 16, 17, 18, 20, 26), (3, 9, 11, 13)), ((0, 1, 2, 5, 6, 8, 12, 13, 14, 16, 17, 18, 20, 26), (5, 6, 12, 13)), ((0, 1, 2, 4, 7, 8, 12, 13, 14, 16, 17, 18, 20, 26), (4, 7, 12, 13)), ((0, 1, 2, 5, 6, 8, 10, 14, 15, 16, 17, 18, 20, 26), (5, 6, 10, 15)), ((0, 1, 2, 4, 7, 8, 10, 14, 15, 16, 17, 18, 20, 26), (4, 7, 10, 15)), ((0, 1, 2, 4, 6, 8, 11, 14, 15, 16, 17, 18, 20, 26), (4, 6, 11, 15)), ((0, 1, 2, 3, 7, 8, 11, 14, 15, 16, 17, 18, 20, 26), (3, 7, 11, 15)), ((0, 1, 2, 4, 5, 8, 12, 14, 15, 16, 17, 18, 20, 26), (4, 5, 12, 15)), ((0, 1, 2, 3, 6, 8, 12, 14, 15, 16, 17, 18, 20, 26), (3, 6, 12, 15)), ((0, 1, 2, 3, 5, 8, 13, 14, 15, 16, 17, 18, 20, 26), (3, 5, 13, 15)), ((0, 1, 2, 3, 4, 6, 12, 13, 14, 16, 18, 19, 20, 26), (1, 13, 14, 16)), ((0, 1, 2, 3, 4, 6, 11, 12, 15, 17, 18, 19, 20, 26), (1, 11, 15, 17)), ((0, 2, 4, 5, 6, 8, 9, 10, 11, 15, 16, 17, 21, 26), (9, 11, 15, 17)), ((0, 2, 4, 5, 6, 7, 8, 10, 13, 15, 16, 17, 21, 26), (7, 13, 15, 17)), ((0, 2, 4, 5, 6, 8, 9, 10, 12, 13, 16, 18, 21, 26), (9, 12, 13, 18)), ((0, 2, 4, 5, 6, 7, 8, 10, 12, 15, 16, 18, 21, 26), (7, 12, 15, 18)), ((0, 2, 3, 4, 5, 6, 8, 10, 14, 16, 17, 18, 21, 26), (3, 14, 17, 18)), ((0, 2, 4, 5, 6, 7, 8, 10, 11, 15, 16, 19, 21, 26), (7, 11, 15, 19)), ((0, 2, 3, 4, 5, 6, 8, 10, 13, 16, 17, 19, 21, 26), (3, 13, 17, 19)), ((0, 1, 2, 4, 5, 6, 8, 10, 15, 16, 17, 19, 21, 26), (1, 15, 17, 19)), ((0, 2, 3, 4, 5, 6, 8, 10, 12, 16, 18, 19, 21, 26), (3, 12, 18, 19)), ((0, 2, 4, 5, 6, 8, 9, 10, 11, 12, 16, 20, 21, 26), (9, 11, 12, 20)), ((0, 2, 4, 5, 6, 7, 8, 10, 12, 13, 16, 20, 21, 26), (7, 12, 13, 20)), ((0, 2, 4, 5, 6, 7, 8, 10, 11, 14, 16, 20, 21, 26), (7, 11, 14, 20)), ((0, 2, 3, 4, 5, 6, 8, 10, 14, 15, 16, 20, 21, 26), (3, 14, 15, 20)), ((0, 2, 3, 4, 5, 6, 8, 10, 12, 16, 17, 20, 21, 26), (3, 12, 17, 20)), ((0, 1, 2, 4, 5, 6, 8, 10, 14, 16, 17, 20, 21, 26), (1, 14, 17, 20)), ((0, 1, 2, 4, 5, 6, 8, 14, 16, 17, 18, 20, 21, 26), (4, 5, 6, 21)), ((0, 1, 2, 3, 5, 7, 8, 14, 16, 17, 18, 20, 21, 26), (3, 5, 7, 21)), ((0, 2, 3, 4, 5, 6, 8, 10, 12, 18, 19, 20, 21, 26), (5, 8, 10, 21)), ((0, 1, 2, 3, 4, 6, 9, 11, 12, 18, 19, 20, 23, 26), (1, 9, 11, 23)), ((0, 2, 3, 4, 5, 6, 8, 9, 10, 16, 17, 21, 23, 26), (3, 9, 17, 23)), ((0, 1, 2, 3, 4, 6, 8, 11, 12, 18, 19, 20, 24, 26), (1, 8, 11, 24)), ((0, 1, 2, 3, 8, 9, 10, 11, 12, 13, 17, 22, 24, 26), (3, 9, 11, 13)), ((0, 1, 2, 4, 5, 7, 8, 10, 12, 17, 20, 22, 24, 26), (4, 5, 7, 20))]

# ----------------------------------------------------------------------------- exact Z[zeta_N]
def zrot(v, s, N):
    n = N // 2; s %= N; sign = 1
    if s >= n: s -= n; sign = -1
    r = [0] * n
    for i, c in enumerate(v):
        if c:
            k = i + s
            if k >= n: r[k - n] -= sign * c
            else: r[k] += sign * c
    return r
def nmul(a, b):
    n = len(a); r = [0] * (2 * n)
    for i, x in enumerate(a):
        if x:
            for k, y in enumerate(b):
                if y: r[i + k] += x * y
    return [r[i] - r[i + n] for i in range(n)]
def esyms_exact(N, T, mmax):
    n = N // 2; E = [[1] + [0] * (n - 1)] + [[0] * n for _ in range(mmax)]
    for cnt, x in enumerate(T):
        for m in range(min(cnt + 1, mmax), 0, -1):
            add = zrot(E[m - 1], x, N); E[m] = [a + b for a, b in zip(E[m], add)]
    return E
def minor_exact(N, T, j, jp):
    E = esyms_exact(N, T, jp + 1); z = [0] * (N // 2)
    g = lambda m: E[m] if 0 <= m < len(E) else z
    return [a - b for a, b in zip(nmul(g(j), g(jp)), nmul(g(j - 1), g(jp + 1)))]
def norm(c):
    a = list(c)
    while len(a) > 1:
        am = [(-x if i % 2 else x) for i, x in enumerate(a)]; p = nmul(a, am); a = p[0::2]
    return a[0]

# ----------------------------------------------------------------------------- mod P
def prim_root(N):
    g = 2
    while True:
        w = pow(g, (P - 1) // N, P)
        if pow(w, N // 2, P) == P - 1: return w
        g += 1
class Ctx:
    def __init__(self, N):
        self.N = N; self.om = prim_root(N); self.pts = [pow(self.om, s, P) for s in range(N)]; self.rng = random.Random(N)
    def esym(self, xs):
        e = [1]
        for x in xs:
            new = e + [0]
            for m in range(len(e), 0, -1): new[m] = (new[m] + x * e[m - 1]) % P
            e = new
        return e
    @staticmethod
    def Dval(e, j, jp):
        g = lambda m: e[m] if 0 <= m < len(e) else 0
        return (g(j) * g(jp) - g(j - 1) * g(jp + 1)) % P
    def on_coset(self, T, V, j, jp, k=None):
        supp = sorted({i for v in V for i in v}); rest = [self.pts[T[i]] for i in range(len(T)) if i not in supp]
        eR = self.esym(rest); k = k or (2 * len(supp) * len(V) + 3 if len(V) == 1 else 3)
        for _ in range(k):
            ys = [self.rng.randrange(2, P - 1) for _ in V]; e = list(eR)
            for i in supp:
                w = 1
                for y, v in zip(ys, V):
                    c = v.get(i, 0)
                    if c: w = w * pow(y, c % (P - 1), P) % P
                x = self.pts[T[i]] * w % P; new = e + [0]
                for m in range(len(e), 0, -1): new[m] = (new[m] + x * e[m - 1]) % P
                e = new
            if self.Dval(e, j, jp): return False
        return True
    def pool(self, T):
        n = len(T); dirs = [{i: 1} for i in range(n)]
        for i, k in itertools.combinations(range(n), 2): dirs += [{i: 1, k: 1}, {i: 1, k: -1}]
        S = set(T); idx = {x: i for i, x in enumerate(T)}
        for M in (4, 8, 16):
            if M > n: break
            seen = set()
            for x in T:
                C = frozenset((x + (self.N // M) * r) % self.N for r in range(M))
                if C <= S and C not in seen: seen.add(C); dirs.append({idx[y]: 1 for y in C})
        return dirs
    def support3(self, T):
        for supp in itertools.combinations(range(len(T)), 3):
            for sg in itertools.product((1, -1), repeat=2): yield dict(zip(supp, (1,) + sg))
    def subset_identity(self, T, G, j, jp):
        R = [self.pts[T[i]] for i in range(len(T)) if i not in G]; eR = self.esym(R)
        eG = self.esym([self.pts[T[i]] for i in G]); g = len(G); ev = lambda e, m: e[m] if 0 <= m < len(e) else 0
        for sg in range(0, 2 * g + 1):
            tot = 0
            for i in range(max(0, sg - g), min(g, sg) + 1):
                ip = sg - i
                Mii = (ev(eR, j - i) * ev(eR, jp - ip) - ev(eR, j - 1 - i) * ev(eR, jp + 1 - ip)) % P
                tot = (tot + eG[i] * eG[ip] % P * Mii) % P
            if tot: return False
        return True

def aff_orbit(T, N):
    return {tuple(sorted((s * x + k) % N for x in T)) for s in range(1, N, 2) for k in range(N)}

def main():
    t0 = time.time()
    # ---------------- A1
    N = 32; n = 16
    T = [0, 1, 2, 6, 8, 9, 10, 11, 14, 16, 17, 18, 20, 26]; Q = [6, 9, 10, 11]; R = [x for x in T if x not in Q]
    ER = esyms_exact(N, R, 10); EQ = esyms_exact(N, Q, 4)
    assert not any(ER[4]) and not any(ER[5]) and not any(ER[6]), "A1: gap"
    assert not any(a + b for a, b in zip(ER[7], nmul(EQ[4], ER[3]))), "A1: charge condition"
    mono = {6: (1, 1, 1), 9: (-1, 0, 0), 10: (0, -1, 0), 11: (0, 0, -1)}
    E = [{(0, 0, 0): [1] + [0] * (n - 1)}]
    for x in T:
        c = mono.get(x, (0, 0, 0)); new = [dict(d) for d in E] + [{}]
        for m in range(len(E), 0, -1):
            for ye, vec in E[m - 1].items():
                key = tuple(a + b for a, b in zip(ye, c)); add = zrot(vec, x, N)
                cur = new[m].get(key, [0] * n); new[m][key] = [p + q for p, q in zip(cur, add)]
        E = new
    assert len(E[7]) == 15 and all(not any(v) for v in E[7].values()), "A1: symbolic coset identity"
    print(f"A1 PASS  (M2) counterexample: 3-parameter barycentric-charge coset inside e_7 = 0 at N = 32 (15 coefficients zero)  [{time.time()-t0:.0f}s]", flush=True)
    # ---------------- A2
    C32 = Ctx(32)
    assert len(CHARGE_32) == 43
    for T, Q in CHARGE_32:
        T = list(T); Q = list(Q); R = [x for x in T if x not in Q]
        ER = esyms_exact(N, R, 10); EQ = esyms_exact(N, Q, 4)
        assert not any(minor_exact(N, T, 0, 7)), "A2: zero"
        assert [m for m in range(1, 11) if not any(ER[m])] == [4, 5, 6] and len(Q) == 4, "A2: gap pattern"
        assert not any(a + b for a, b in zip(ER[7], nmul(EQ[4], ER[3]))), "A2: charge condition"
        iq = [T.index(q) for q in Q]
        V = [{iq[0]: 1, iq[1]: -1}, {iq[0]: 1, iq[2]: -1}, {iq[0]: 1, iq[3]: -1}]
        assert C32.on_coset(T, V, 0, 7), "A2: coset in the variety"
    print(f"A2 PASS  43 charge orbits: gap (4,5,6) in e(R), charge condition exact, 3-dimensional coset in e_7 = 0  [{time.time()-t0:.0f}s]", flush=True)
    # ---------------- A3
    cb = lambda a, b: math.comb(a, b) if 0 <= b <= a else 0
    for k in range(4, 9):
        t = 2 ** k - 2
        for j in range(0, t + 1):
            for jp in range(j, t + 1):
                Kv = cb(t, j) * cb(t, jp) - cb(t, j - 1) * cb(t, jp + 1)
                assert (Kv % 2 == 1) == ((j + jp) % 2 == 0), ("A3", t, j, jp)
    rng = random.Random(3); t = 14
    for _ in range(40):
        T = sorted(rng.sample(range(32), t))
        for (j, jp) in ((1, 3), (2, 6), (5, 9), (6, 14)):
            assert norm(minor_exact(32, T, j, jp)) % 2 == 1, ("A3 unit", T, j, jp)
    print(f"A3 PASS  parity theorem: K odd iff j + j' even (t = 2^k - 2, k = 4..8); N(D) odd on 160 even-window samples  [{time.time()-t0:.0f}s]", flush=True)
    # ---------------- A4
    N = 16; t = 6; D = t + 2; C16 = Ctx(16)
    wins = [(t + 1 - c2, t - c1) for c1 in range(D) for c2 in range(c1 + 1, D)]
    zeros = {w: [] for w in wins}
    for T in itertools.combinations(range(N), t):
        e = C16.esym([C16.pts[x] for x in T])
        for w in wins:
            if Ctx.Dval(e, *w) == 0: zeros[w].append(T)
    nz = sum(len(v) for v in zeros.values())
    odd_with = sorted(w for w in wins if zeros[w]); assert all((j + jp) % 2 == 1 for j, jp in odd_with) and len(odd_with) == 12, "A4: windows"
    assert nz == 1824, nz
    norb = 0
    for w in odd_with:
        for T in zeros[w]: assert not any(minor_exact(N, list(T), *w)), "A4: exact zero"
        seen = set()
        for T in zeros[w]:
            c = min(aff_orbit(T, N))
            if c in seen: continue
            seen.add(c); norb += 1
            assert any(C16.on_coset(list(c), [d], *w) for d in C16.pool(list(c))), ("A4: sporadic at N = 16", w, c)
    assert norb == 72, norb
    print(f"A4 PASS  N = 16: 12 odd windows, 1824 zero incidences, 72 orbits, all on cosets: S(16) = 0  [{time.time()-t0:.0f}s]", flush=True)
    # ---------------- A5
    N = 32; assert len(SPORADIC_32) == 74
    S32 = 0
    for j, jp, T, mult in SPORADIC_32:
        T = list(T)
        assert not any(minor_exact(N, T, j, jp)), "A5: exact zero"
        orb = aff_orbit(T, N); m0 = sum(1 for U in orb if 0 in U)
        assert m0 == mult, ("A5: orbit size", T, m0, mult); S32 += len(orb)
        assert not any(C32.on_coset(T, [d], j, jp) for d in C32.pool(T)), ("A5: pool direction", T)
        assert not any(C32.on_coset(T, [d], j, jp) for d in C32.support3(T)), ("A5: support-3 direction", T)
        assert not any(C32.subset_identity(T, G, j, jp) for size in range(1, 8) for G in itertools.combinations(range(14), size)
                       if not (size == 7 and 0 not in G)), ("A5: subset scaling", T)
    assert S32 == 25088, S32
    print(f"A5 PASS  N = 32: 74 sporadic orbit representatives re-verified (exact zeros, no direction in the pool), S(32) = {S32}  [{time.time()-t0:.0f}s]", flush=True)
    # ---------------- A6
    h = 16; k = 5; PR = []; p = (2 ** 31 // N) * N + 1
    while len(PR) < 2:
        p -= N
        if all(p % q for q in range(2, int(p ** .5) + 1)): PR.append(p)
    def root(p):
        g = 2
        while True:
            w = pow(g, (p - 1) // N, p)
            if pow(w, N // 2, p) == p - 1: return w
            g += 1
    OMS = [root(p) for p in PR]
    Ss = [S for S in itertools.combinations(range(N), 4) if all((x + h) % N not in S for x in S)]
    Smask = np.array([sum(1 << x for x in S) for S in Ss], dtype=np.uint64)
    def esm(xs, w, p):
        e = [1]
        for x in xs:
            v = pow(w, x, p); new = e + [0]
            for i in range(len(e), 0, -1): new[i] = (new[i] + v * e[i - 1]) % p
            e = new
        return e
    E1 = []; E3 = []
    for p, w in zip(PR, OMS):
        vals = [esm(S, w, p) for S in Ss]
        E1.append(np.array([v[1] for v in vals], dtype=np.int64)); E3.append(np.array([v[3] for v in vals], dtype=np.int64))
    deg = 0; hits = 0
    for U in itertools.combinations(range(h), k):
        A = list(U) + [u + h for u in U]; ok = (Smask & np.uint64(sum(1 << x for x in A))) == 0
        coef = []
        for p, w in zip(PR, OMS):
            eu = esm([2 * u for u in U], w, p); coef.append((-eu[3] % p, eu[2] % p))
        if all(a == 0 and b == 0 for a, b in coef): deg += 1; continue
        for (a1, a3), p, e1, e3 in zip(coef, PR, E1, E3): ok &= ((a1 * e1 + a3 * e3) % p) == 0
        hits += int(ok.sum())
    assert (deg, hits) == (48, 46208), (deg, hits)
    print(f"A6 PASS  N = 32 shape (5 pairs + 4 singles, e_7 = 0): 48 degenerate bulks, 46208 zeros from the others  [{time.time()-t0:.0f}s]", flush=True)
    print(f"ALL PASS ({time.time()-t0:.0f}s). The prize is not proved.")

if __name__ == "__main__":
    main()
