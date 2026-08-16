#!/usr/bin/env python3
"""ROUND 144 -- the PAIR-REFINED coset LP: feeding the involution to R135's LP.

R135's LP used only the Hamming weight enumerator and lost 0.42 bits/coord.
The involution (the one domain property that matters at the binding rungs,
R117) refines every object:

  - vectors v in F_p^n classify per antipodal pair {i, i+n/2} into types
    0 (both coords zero), 1 (one), 2 (both):  profile (n0, n1, n2);
  - the code's refined enumerator: nonzero codewords have n1 + 2 n2 >= d;
  - positive-definiteness refines to the pair-group (F_p^2)^{n/2}, with the
    exact 3x3 per-pair character kernel  kappa(tau', tau):

        tau'\\tau     0        1          2
          0        [ 1,   2(p-1),   (p-1)^2 ]
          1        [ 1,    p-2,     -(p-1)  ]
          2        [ 1,    -2,        1     ]

  - profile-Krawtchouk:  What(m) = sum_prof f[prof] * [x^prof] g0^m0 g1^m1 g2^m2,
    g_{tau'}(x) = sum_tau kappa(tau',tau) x_tau.

LP:  minimize f[(h,0,0)]   subject to
     f[prof] >= 1  when n1 + 2 n2 <= T,
     f[prof] >= 0  when T < n1 + 2 n2 < d,
     f[prof]  = 0  when n1 + 2 n2 >= d,
     What(m) >= 0  for every dual profile m.
Then every coset of every PAIR-SYMMETRIC code with min distance d has at
most f[(h,0,0)] vectors of weight <= T.   Compare with R135's plain LP.
"""
import itertools
from fractions import Fraction
from math import comb, log2

import numpy as np
from scipy.optimize import linprog


def profiles(h):
    return [(a, b, h - a - b) for a in range(h + 1) for b in range(h + 1 - a)]


def build_W(h, p):
    """W[m][prof] exact ints: [x^prof] g0^m0 g1^m1 g2^m2."""
    kap = [[1, 2 * (p - 1), (p - 1) ** 2],
           [1, p - 2, -(p - 1)],
           [1, -2, 1]]
    profs = profiles(h)
    idx = {pr: i for i, pr in enumerate(profs)}

    def polmul(A, B):
        C = {}
        for pa, va in A.items():
            for pb, vb in B.items():
                key = (pa[0] + pb[0], pa[1] + pb[1], pa[2] + pb[2])
                C[key] = C.get(key, 0) + va * vb
        return C

    W = {}
    for m in profs:
        poly = {(0, 0, 0): 1}
        for tp, cnt in enumerate(m):
            base = {(1 if t == 0 else 0, 1 if t == 1 else 0, 1 if t == 2 else 0):
                    kap[tp][t] for t in range(3)}
            for _ in range(cnt):
                poly = polmul(poly, base)
        W[m] = [poly.get(pr, 0) for pr in profs]
    return profs, idx, W


def pair_lp(n, k, t, p):
    h = n // 2
    d = n - k + 1
    T = n - k - t
    profs, idx, W = build_W(h, p)
    nv = len(profs)
    free = []                                   # variable indices (not forced 0)
    lower = []
    for pr in profs:
        wgt = pr[1] + 2 * pr[2]
        if wgt >= d:
            continue
        free.append(idx[pr])
        lower.append(1.0 if wgt <= T else 0.0)
    fmap = {v: i for i, v in enumerate(free)}
    A_ub, b_ub = [], []
    for m in profs:
        row = np.zeros(len(free))
        for v in free:
            row[fmap[v]] = -float(W[m][v])
        mx = np.abs(row).max()
        if mx == 0:
            continue
        A_ub.append(row / mx)
        b_ub.append(0.0)
    c = np.zeros(len(free))
    c[fmap[idx[(h, 0, 0)]]] = 1.0
    res = linprog(c, A_ub=np.array(A_ub), b_ub=np.array(b_ub),
                  bounds=[(lo, None) for lo in lower], method="highs")
    if not res.success:
        return None
    # exact certification
    fr = {}
    for v in free:
        fr[v] = Fraction(res.x[fmap[v]]).limit_denominator(10 ** 10)
    def worst():
        w0 = None
        for m in profs:
            s = sum(fr[v] * W[m][v] for v in free)
            w0 = s if w0 is None else min(w0, s)
        return w0
    w = worst()
    bumps = 0
    v0 = idx[(h, 0, 0)]
    while w < 0 and bumps < 200:
        fr[v0] += Fraction(-w, min(W[m][v0] for m in profs if W[m][v0] > 0) or 1) + Fraction(1, 10 ** 8)
        w = worst()
        bumps += 1
    ok = w >= 0
    return float(res.fun), (float(fr[v0]) if ok else None)


def main():
    print("=" * 100)
    print("144. THE PAIR-REFINED COSET LP -- the involution fed to the LP")
    print("=" * 100)
    plain = {(16, 3): 77.0, (16, 4): 25.0, (24, 3): 5942.2, (24, 4): 1484.8,
             (32, 3): 620309.0, (32, 4): 124061.0}
    print(f"{'n':>4} {'t':>3} {'T':>4} {'p':>7} {'pair-LP':>14} {'certified':>11}"
          f" {'plain LP':>12} {'gain (bits)':>11}")
    for n in (16, 24, 32):
        k = n // 2
        for t in (3, 4):
            T = n - k - t
            if T < 1:
                continue
            for p in (1153,):
                out = pair_lp(n, k, t, p)
                if out is None:
                    print(f"{n:4d} {t:3d} {T:4d} {p:7d}         FAILED")
                    continue
                lp, cert = out
                pl = plain.get((n, t))
                gain = (log2(pl) - log2(lp)) if pl else float('nan')
                print(f"{n:4d} {t:3d} {T:4d} {p:7d} {lp:14.3f}"
                      f" {str(round(cert,3) if cert else '--'):>11}"
                      f" {pl if pl else float('nan'):12.1f} {gain:11.3f}")
        print()
    print("  bound applies to every coset of every code whose nonzero words have")
    print("  pair-weight n1 + 2 n2 >= d  (mu-RS qualifies; so does any negation-closed domain).")


if __name__ == "__main__":
    main()
