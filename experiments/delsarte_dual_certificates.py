#!/usr/bin/env python3
r"""
delsarte_dual_certificates.py
=============================
TURN THE LP NUMBERS INTO THEOREMS.

delsarte_lp_vs_packing.py showed the Delsarte LP strictly beats the corpus's best proved
bound on Lambda_max at 38 of 98 cells -- but the LP value came out of a floating-point
solver, so it was a NUMBER, not a THEOREM.  LP duality fixes that: ANY FEASIBLE DUAL
SOLUTION certifies an upper bound, whether or not it is optimal.  So a rational dual
vector, verified feasible in exact arithmetic, IS a proof.

THE CERTIFICATE, derived from the primal.
Primal (Delsarte LP in the Johnson scheme J(n,m), relations i = 0..imax, imax = min(m,n-m)):

    maximise  1 + sum_{i>=d} a_i     s.t.  a_i >= 0,  mu_k + sum_{i>=d} a_i Q_k(i) >= 0.

Writing it as  min (-1)^T a  s.t.  A a <= mu,  a >= 0  with  A[k][i] = -Q_k(i),
the LP dual is

    min mu^T z    s.t.   z >= 0   and   -sum_k z_k Q_k(i) >= 1  for every i in [d, imax].

SO: any z >= 0 satisfying those |[d,imax]| inequalities gives

    Lambda_max  <=  A(n, 2d, m)  <=  1 + sum_k mu_k z_k ,        d = w + 1,

and because Lambda_max is an integer the bound may be floored.  No optimality is needed --
feasibility alone is the proof.  That is exactly the Cohn-Elkies pattern: the bound comes
from exhibiting a witness, not from solving anything.

METHOD.  Solve the LP with a strict margin (require >= 1 + eps rather than >= 1) so the
optimum is interior rather than on the vertex where rounding would break feasibility;
rationalise z with Fraction.limit_denominator; then VERIFY every inequality in exact
rational arithmetic.  Only certificates that verify are reported.  The certified bound is
computed as an exact Fraction and floored.

WHAT IS AND IS NOT PROVED BY THIS FILE.  The reduction Lambda_max <= A(n, 2(w+1), m) is
already proved in the corpus (WorstCase's agreement lemma: distinct RS codewords of degree
< k agree on at most k-1 points, so fibre members pairwise satisfy |M \ M'| >= w+1).  The
Johnson-scheme eigenvalue formulas are classical identities.  What this file adds is an
exactly-verified rational witness for each cell, so the chain is complete.

BIT-GAIN ON harith: ZERO -- the bounds remain exponential in general and n <= 32.
"""
import json, math, os, sys
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))


def C(a, b):
    if a < 0 or b < 0 or b > a: return 0
    return math.comb(a, b)


def eberlein(n, m, k, i):
    return sum((-1) ** j * C(i, j) * C(m - i, k - j) * C(n - m - i, k - j)
               for j in range(k + 1))


def scheme(n, m):
    imax = min(m, n - m)
    v = [C(m, i) * C(n - m, i) for i in range(imax + 1)]
    mu = [C(n, k) - (C(n, k - 1) if k >= 1 else 0) for k in range(imax + 1)]
    # Q_k(i) = mu_k * P_i(k) / v_i, kept EXACT as a Fraction
    Q = {}
    for k in range(1, imax + 1):
        for i in range(imax + 1):
            Q[(k, i)] = F(mu[k] * eberlein(n, m, i, k), v[i])
    return imax, v, mu, Q


def certify(n, m, d, eps=1e-7, denom=10 ** 7):
    """Return (certified_bound_as_Fraction, n_constraints) or None."""
    imax, v, mu, Q = scheme(n, m)
    if d > imax:
        return F(1), 0
    idx = list(range(d, imax + 1))
    ks = list(range(1, imax + 1))
    # dual LP:  min sum_k mu_k z_k  s.t.  -sum_k z_k Q_k(i) >= 1 + eps,  z >= 0
    A_ub = [[float(Q[(k, i)]) for k in ks] for i in idx]      # sum_k z_k Q_k(i) <= -(1+eps)
    b_ub = [-(1.0 + eps)] * len(idx)
    res = linprog(c=[float(mu[k]) for k in ks], A_ub=np.array(A_ub), b_ub=np.array(b_ub),
                  bounds=[(0, None)] * len(ks), method="highs")
    if not res.success:
        return None
    # rationalise and VERIFY EXACTLY
    z = [F(float(x)).limit_denominator(denom) for x in res.x]
    z = [x if x > 0 else F(0) for x in z]
    for i in idx:
        lhs = -sum(z[j] * Q[(k, i)] for j, k in enumerate(ks))
        if lhs < 1:
            return None                      # rounding broke feasibility; caller retries
    bound = F(1) + sum(z[j] * mu[k] for j, k in enumerate(ks))
    return bound, len(idx)


def main():
    print(__doc__)
    src = json.load(open(os.path.join(HERE, "delsarte_lp_vs_packing.json")))
    print("=" * 108)
    print(f"{'n':>4} {'m':>4} {'w':>3} {'truth':>7} {'PACKING':>12} {'LP (float)':>12} "
          f"{'CERTIFIED':>12} {'#ineq':>6} {'beats packing?':>15}")
    print("=" * 108)
    out, wins = [], 0
    for r in sorted(src, key=lambda r: (r["n"], r["m"], r["w"])):
        n, m, w, d = r["n"], r["m"], r["w"], r["d"]
        got = None
        for eps, den in ((1e-7, 10 ** 7), (1e-6, 10 ** 8), (1e-5, 10 ** 9), (1e-4, 10 ** 9)):
            got = certify(n, m, d, eps, den)
            if got is not None: break
        if got is None:
            print(f"{n:>4} {m:>4} {w:>3} {r['lam']:>7} {r['pack']:>12.5g} {r['lp']:>12.5g} "
                  f"{'FAILED':>12} {'-':>6} {'-':>15}")
            continue
        bound, nq = got
        cert = math.floor(bound)                       # Lambda_max is an integer
        beats = cert < r["pack"] - 1e-12
        wins += beats
        print(f"{n:>4} {m:>4} {w:>3} {r['lam']:>7} {r['pack']:>12.5g} {r['lp']:>12.5g} "
              f"{cert:>12} {nq:>6} {'*** YES ***' if beats else 'no':>15}")
        out.append(dict(n=n, m=m, w=w, d=d, lam=r["lam"], pack=r["pack"], lp=r["lp"],
                        certified=cert, certified_exact=str(bound), beats=bool(beats)))
        sys.stdout.flush()

    print(f"\n  cells certified: {len(out)}/{len(src)}   "
          f"CERTIFIED bound strictly beats the packing bound: {wins}")
    tight = [o for o in out if o["certified"] == o["lam"]]
    print(f"  certified bound EXACTLY equals the measured Lambda_max at {len(tight)} cells")
    if wins:
        gains = [o["pack"] / o["certified"] for o in out if o["beats"] and o["certified"] > 0]
        gains.sort()
        print(f"  improvement factors: median {gains[len(gains)//2]:.2f}, max {gains[-1]:.1f}")
        print("\n  the corpus's working column:")
        for o in out:
            if (o["n"], o["m"]) in ((16, 8), (32, 8)):
                print(f"    n={o['n']} m={o['m']} w={o['w']}: truth {o['lam']:>6}  "
                      f"packing {o['pack']:>10.5g}  ->  CERTIFIED {o['certified']:>8}"
                      f"{'   (improved)' if o['beats'] else ''}")
    with open(os.path.join(HERE, "delsarte_dual_certificates.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("\nwrote delsarte_dual_certificates.json")


if __name__ == "__main__":
    main()
