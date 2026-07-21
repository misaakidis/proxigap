#!/usr/bin/env python3
"""
delsarte_dual.py -- CERTIFIED upper bounds from the Delsarte LP dual.

The primal (Delsarte LP for a constant-weight code in J(n,m) with distance classes
restricted to a set A) is
    max 1 + sum_{i in A} a_i   s.t.  a_i >= 0,  sum_{i in A} a_i Q_k(i) >= -Q_k(0), k=1..D.
Its dual is
    min 1 + sum_k mu_k y_k     s.t.  y_k >= 0,  -sum_k y_k Q_k(i) >= 1  for all i in A.

ANY feasible dual y is a rigorous upper bound -- no reliance on solver convergence.
So: solve numerically, then RESCALE and VERIFY in exact rational arithmetic.
If s := min_{i in A} ( -sum_k y_k Q_k(i) ) > 0 then y/s is exactly feasible, giving the
certified bound  1 + (sum_k mu_k y_k)/s.   All arithmetic below is Fraction-exact.
"""
from fractions import Fraction as Fr
from math import comb
import numpy as np
from scipy.optimize import linprog


def eberlein(n, m, i, k):
    return sum((-1) ** j * comb(k, j) * comb(m - k, i - j) * comb(n - m - k, i - j)
               for j in range(i + 1))


def scheme(n, m):
    D = min(m, n - m)
    v = [comb(m, i) * comb(n - m, i) for i in range(D + 1)]
    mu = [comb(n, k) - (comb(n, k - 1) if k >= 1 else 0) for k in range(D + 1)]
    return v, mu, D


def Qexact(n, m, k, i, v, mu):
    """Q_k(i) = mu_k P_i(k) / v_i as an exact Fraction."""
    return Fr(mu[k] * eberlein(n, m, i, k), v[i])


def certified_bound(n, m, allowed, verbose=False):
    """Returns (certified_upper_bound as Fraction, numeric_primal) or (None, None)."""
    v, mu, D = scheme(n, m)
    A = sorted(i for i in allowed if 1 <= i <= D)
    if not A:
        return Fr(1), 1.0
    # numeric dual solve: min sum mu_k y_k  s.t.  -sum_k y_k Q_k(i) >= 1
    rows, rhs = [], []
    for i in A:
        rows.append([float(Qexact(n, m, k, i, v, mu)) for k in range(1, D + 1)])
        rhs.append(-1.0)
    for t in range(len(rows)):
        rsc = max(abs(x) for x in rows[t]) or 1.0
        rows[t] = [x / rsc for x in rows[t]]
        rhs[t] = rhs[t] / rsc
    cvec = [float(mu[k]) for k in range(1, D + 1)]
    cs = max(cvec)
    res = linprog(c=[x / cs for x in cvec], A_ub=np.array(rows), b_ub=np.array(rhs),
                  bounds=[(0, None)] * D, method='highs')
    if not res.success:
        return None, None
    y = [Fr(x) if x > 0 else Fr(0) for x in res.x]   # floats are exact dyadic rationals
    # exact slack s = min_i (-sum_k y_k Q_k(i)); rescale y -> y/s to certify
    slacks = []
    for i in A:
        tot = Fr(0)
        for k in range(1, D + 1):
            if y[k - 1]:
                tot += y[k - 1] * Qexact(n, m, k, i, v, mu)
        slacks.append(-tot)
    s = min(slacks)
    if s <= 0:
        # numeric solution sits on the feasibility boundary: re-solve with a margin so the
        # rounded point has strictly positive slack, then rescale exactly.
        for margin in (1.05, 1.25, 2.0, 10.0):
            res2 = linprog(c=[x / cs for x in cvec], A_ub=np.array(rows),
                           b_ub=np.array([x * margin for x in rhs]),
                           bounds=[(0, None)] * D, method='highs')
            if not res2.success:
                continue
            y = [Fr(x) if x > 0 else Fr(0) for x in res2.x]
            sl = []
            for i in A:
                tot = Fr(0)
                for k in range(1, D + 1):
                    if y[k - 1]:
                        tot += y[k - 1] * Qexact(n, m, k, i, v, mu)
                sl.append(-tot)
            s = min(sl)
            if s > 0:
                break
        if s <= 0:
            return None, None
    obj = sum(Fr(mu[k]) * y[k - 1] for k in range(1, D + 1))
    return Fr(1) + obj / s, None


if __name__ == '__main__':
    import sys; sys.path.insert(0,'/home/marios/source/proxigap')
    from experiments.delsarte_lp import delsarte
    print("VALIDATION: certified dual bound must be >= the numeric primal LP value,")
    print("and should match it closely where the primal is trustworthy.")
    print(f"{'n':>5}{'m':>5}{'d0':>5}{'r':>4} {'primal LP':>14} {'CERTIFIED dual':>18} {'ok':>5}")
    for (n, m, d0) in [(16,8,4),(32,16,8),(64,32,16),(128,64,32),(16,8,8),(32,16,16),(32,16,4),(64,32,8)]:
        D = min(m, n - m)
        A = set(i for i in range(1, D + 1) if i % d0 == 0)
        r = len(A)
        p = delsarte(n, m, A)
        c, _ = certified_bound(n, m, A)
        ok = (c is not None) and (p is None or p == float('inf') or float(c) >= p - 1e-6)
        print(f"{n:>5}{m:>5}{d0:>5}{r:>4} {(f'{p:.6g}' if p not in (None, float('inf')) else str(p)):>14} "
              f"{(f'{float(c):.6g}' if c else 'FAIL'):>18} {str(ok):>5}")


def certified_basis(n, m, allowed, tol=1e-11):
    """CERTIFIED bound via exact basis solve.

    The dual has only r = |A| constraints, so an optimal basic dual solution has at most r
    nonzero y_k.  Identify that support numerically, then solve the r x r system
        -sum_{k in S} y_k Q_k(i) = 1   (i in A)
    in EXACT rational arithmetic and verify y >= 0 and all constraints.  The resulting bound
    1 + sum_k mu_k y_k is then a rigorous upper bound, independent of solver precision."""
    v, mu, D = scheme(n, m)
    A = sorted(i for i in allowed if 1 <= i <= D)
    if not A:
        return Fr(1)
    # PER-COLUMN rescale y_k = u_k / col[k]:  keeps every matrix entry in [-1,1] and the rhs
    # at 1, which row-scaling cannot do (Q_k(i) spans ~10 orders of magnitude across i).
    Qe = [[Qexact(n, m, k, i, v, mu) for k in range(1, D + 1)] for i in A]
    # do the column scaling in EXACT arithmetic, then cast: the ratios are in [-1,1] so the
    # float conversion cannot overflow even when Q_k(i) itself exceeds the float range.
    colE = [max([abs(Qe[t][k]) for t in range(len(A))]) or Fr(1) for k in range(D)]
    rows = [[float(Qe[t][k] / colE[k]) for k in range(D)] for t in range(len(A))]
    rhs = [-1.0] * len(A)
    cvec = [float(Fr(mu[k + 1]) / colE[k]) for k in range(D)]
    cs = max(cvec) or 1.0
    res = linprog(c=[x / cs for x in cvec], A_ub=np.array(rows), b_ub=np.array(rhs),
                  bounds=[(0, None)] * D, method='highs')
    if not res.success:
        return None
    mx = max(res.x) if len(res.x) else 0.0
    S = [k + 1 for k, x in enumerate(res.x) if x > tol * max(1.0, mx)]
    if not S or len(S) > len(A):
        return None
    # exact solve on the identified support (least squares not needed: square or overdetermined)
    from fractions import Fraction
    M = [[Qexact(n, m, k, i, v, mu) for k in S] for i in A]
    b = [Fraction(-1)] * len(A)
    # Gaussian elimination in exact rationals on the first len(S) independent rows
    import itertools
    sol = None
    for rowsel in itertools.combinations(range(len(A)), len(S)):
        MM = [list(M[t]) for t in rowsel]
        bb = [b[t] for t in rowsel]
        nvar = len(S)
        aug = [MM[t] + [bb[t]] for t in range(nvar)]
        ok = True
        for col in range(nvar):
            piv = next((rr for rr in range(col, nvar) if aug[rr][col] != 0), None)
            if piv is None:
                ok = False
                break
            aug[col], aug[piv] = aug[piv], aug[col]
            pv = aug[col][col]
            aug[col] = [x / pv for x in aug[col]]
            for rr in range(nvar):
                if rr != col and aug[rr][col] != 0:
                    f = aug[rr][col]
                    aug[rr] = [a - f * c for a, c in zip(aug[rr], aug[col])]
        if not ok:
            continue
        cand = [aug[t][nvar] for t in range(nvar)]
        if any(c < 0 for c in cand):
            continue
        # verify ALL constraints exactly
        good = True
        for i in A:
            tot = sum(cand[t] * Qexact(n, m, S[t], i, v, mu) for t in range(nvar))
            if -tot < 1:
                good = False
                break
        if good:
            sol = cand
            break
    if sol is None:
        return None
    return Fr(1) + sum(Fr(mu[S[t]]) * sol[t] for t in range(len(S)))
