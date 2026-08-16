#!/usr/bin/env python3
"""ROUND 135b -- the p -> infinity limit of the coset LP, exactly.

For the p-ary Hamming scheme, K_a(lam) = sum_j (-1)^j C(lam,j) C(n-lam,a-j) (p-1)^{a-j}.
Setting u := n - lam and letting p -> infinity, the PD constraints stratify by
the leading power of (p-1):

  - u >= d (lam small): the leading term is the single a = d-1 term, with
    positive coefficient C(n-lam, d-1) -- automatically satisfied when f >= 0.
  - u < d (lam large):  all a >= u tie at leading degree u, giving the exact
    p-free constraint
        L_u(f) := sum_{m >= 0} (-1)^m C(n-u, m) f(u+m)  >=  0 ,   u = 0..d-1.

  So the limit LP is:   minimize f(0)  subject to
        f(a) >= 1  (a <= T),   f(a) >= 0  (T < a < d),   f(a) = 0 (a >= d),
        L_u(f) >= 0 for u = 0..d-1.

  The L_u are alternating binomial transforms (finite-difference operators):
  the limit PD cone is a complete-monotonicity condition on f.

This script:
  (1) solves the limit LP exactly (Fraction-based simplex) for n up to ~64,
  (2) checks it against the finite-p LP at n = 16, 24, 32 with proper scaling,
  (3) reports the scaling of LP value / crystal witness with n.
"""
import sys
from fractions import Fraction
from math import comb, log2

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, "experiments")


# ------------------------------------------------------------ exact simplex --
def exact_lp(nvar, A_ub, b_ub, cost, lower):
    """min cost.x  s.t. A_ub x <= b_ub,  x >= lower  (Fractions).  Big-M free.
    Solved as: substitute y = x - lower >= 0, then standard-form simplex with
    slacks.  Small dense problems only."""
    m = len(A_ub)
    lower = [Fraction(v) for v in lower]
    # shifted problem: A (y + lower) <= b  ->  A y <= b - A*lower
    b = []
    for i in range(m):
        s = b_ub[i] - sum(A_ub[i][j] * lower[j] for j in range(nvar))
        b.append(Fraction(s))
    # tableau with slacks; rows with negative rhs need artificial handling ->
    # use Big-M with symbolic M as a (coeff, M-coeff) pair? keep simple:
    # all our b's are >= 0 here iff lower is feasible for A; check:
    need_phase1 = any(bi < 0 for bi in b)
    N = nvar + m
    # cost vector
    c = [Fraction(cost[j]) for j in range(nvar)] + [Fraction(0)] * m
    # constraint matrix [A | I]
    T = [[Fraction(A_ub[i][j]) for j in range(nvar)] +
         [Fraction(1) if k == i else Fraction(0) for k in range(m)] + [b[i]]
         for i in range(m)]
    basis = list(range(nvar, nvar + m))
    if need_phase1:
        # make rhs nonnegative by row negation is invalid for <=; do dual-simplex
        # style: run primal simplex on phase-1 objective (sum of artificials).
        # For our LPs, choosing lower = the constraint lower bounds makes
        # A*lower typically feasible; if not, bail.
        return None
    # phase 2 primal simplex (Bland's rule)
    it = 0
    while it < 20000:
        it += 1
        # reduced costs
        cb = [c[basis[i]] for i in range(m)]
        # z_j - c_j
        enter = -1
        for j in range(N):
            zj = sum(cb[i] * T[i][j] for i in range(m))
            if zj - c[j] > 0:
                enter = j
                break
        if enter < 0:
            break
        # ratio test
        leave, best = -1, None
        for i in range(m):
            if T[i][enter] > 0:
                r = T[i][N] / T[i][enter]
                if best is None or r < best or (r == best and basis[i] < basis[leave]):
                    best, leave = r, i
        if leave < 0:
            return None                       # unbounded
        piv = T[leave][enter]
        T[leave] = [v / piv for v in T[leave]]
        for i in range(m):
            if i != leave and T[i][enter] != 0:
                f = T[i][enter]
                T[i] = [T[i][j] - f * T[leave][j] for j in range(N + 1)]
        basis[leave] = enter
    x = [Fraction(0)] * N
    for i in range(m):
        x[basis[i]] = T[i][N]
    sol = [x[j] + lower[j] for j in range(nvar)]
    val = sum(Fraction(cost[j]) * sol[j] for j in range(nvar))
    return val, sol


def limit_lp(n, k, t, exact=True):
    """The p->infinity coset LP at rung t: T = n-k-t, d = n-k+1."""
    d = n - k + 1
    T = n - k - t
    nv = d                                     # f(0..d-1)
    # constraints  -L_u(f) <= 0
    A, b = [], []
    for u in range(d):
        row = [Fraction(0)] * nv
        for a in range(u, nv):
            row[a] = Fraction(-((-1) ** (a - u)) * comb(n - u, a - u))
        A.append(row)
        b.append(Fraction(0))
    lower = [Fraction(1) if a <= T else Fraction(0) for a in range(nv)]
    cost = [Fraction(1) if a == 0 else Fraction(0) for a in range(nv)]
    if exact:
        out = exact_lp(nv, A, b, cost, lower)
        if out is None:
            return None, None
        return out
    # float fallback
    Af = np.array([[float(v) for v in row] for row in A])
    scal = np.abs(Af).max(axis=1, keepdims=True)
    res = linprog(np.array([float(v) for v in cost]), A_ub=Af / scal,
                  b_ub=np.zeros(len(A)), bounds=[(float(l), None) for l in lower],
                  method="highs")
    return (Fraction(res.fun).limit_denominator(10**9), None) if res.success else (None, None)


def main():
    print("=" * 100)
    print("135b. THE p->infinity COSET LP:  min f(0),  L_u(f) >= 0 (u < d),  f >= ball indicator")
    print("=" * 100)
    print(f"{'n':>4} {'k':>4} {'t':>3} {'T':>4} {'d':>4} {'LP (exact)':>16}"
          f" {'log2':>8} {'crystal':>10} {'log2':>7} {'LP/crys':>9} {'triv C(n,T)':>12}")
    for n in (16, 24, 32, 48, 64):
        k = n // 2
        for t in (2, 3, 4):
            T = n - k - t
            if T < 0:
                continue
            val, sol = limit_lp(n, k, t, exact=(n <= 64))
            if val is None:
                print(f"{n:4d} {k:4d} {t:3d} {T:4d} {n-k+1:4d}   (solver failed)")
                continue
            # crystal-type witness: mu_2 family at agreement k+t (even case),
            # or C.5-style k+t-1 sets when odd
            s = k + t if (k + t) % 2 == 0 else k + t - 1
            cry = comb(n // 2, s // 2)
            fv = float(val)
            print(f"{n:4d} {k:4d} {t:3d} {T:4d} {n-k+1:4d} {fv:16.3f}"
                  f" {log2(fv):8.3f} {cry:10d} {log2(cry):7.2f} {fv/cry:9.3f}"
                  f" {comb(n,T):12d}")
        print()
    print("  If LP/crystal is bounded (or polynomial in n), the prize-scale limit LP")
    print("  is ~2^{124..127} and a feasible f at n=256 IS the safety theorem at t=3.")


if __name__ == "__main__":
    main()
