#!/usr/bin/env python3
"""
delsarte_lp.py -- Delsarte linear-programming bound for binary CONSTANT-WEIGHT codes
(the Johnson scheme J(n,m)), with an optional restriction of the DISTANCE SPECTRUM.

Motivation: a fibre {M : |M|=m, E_w(M)=z} is a constant-weight code of length n, weight m,
minimum distance 2(w+1) (separation lemma).  Plotkin on that data reproduces exactly the
Johnson radius and is provably capped there (GV coincides).  But our spectrum is not
arbitrary: in char 0 all collisions are mu_{d0}-coset exchanges, so |M \\ M'| is a MULTIPLE
of d0.  Restricting the spectrum is arithmetic input, so a spectrum-constrained LP is not
subject to that GV barrier.  This module runs that LP.

Johnson scheme J(n,m): relation R_i means |X \\ Y| = i (Hamming distance 2i), i = 0..m.
  valency         v_i = C(m,i) C(n-m,i)
  multiplicity    mu_k = C(n,k) - C(n,k-1)                      k = 0..m
  eigenvalues     P_i(k) = sum_j (-1)^j C(k,j) C(m-k,i-j) C(n-m-k,i-j)   (Eberlein)
  dual            Q_k(i) = mu_k * P_i(k) / v_i
Delsarte LP:  max sum_i a_i  s.t.  a_0 = 1, a_i >= 0, a_i = 0 off the allowed set,
                                   sum_i a_i Q_k(i) >= 0 for k = 1..m.
The optimum is an upper bound on the code size.
"""
from math import comb
import numpy as np
from scipy.optimize import linprog


def eberlein(n, m, i, k):
    """P_i(k) for J(n,m)."""
    s = 0
    for j in range(0, i + 1):
        s += (-1) ** j * comb(k, j) * comb(m - k, i - j) * comb(n - m - k, i - j)
    return s


def scheme(n, m):
    # J(n,m) has D+1 classes and D+1 eigenspaces with D = min(m, n-m)
    D = min(m, n - m)
    v = [comb(m, i) * comb(n - m, i) for i in range(D + 1)]
    mu = [comb(n, k) - (comb(n, k - 1) if k >= 1 else 0) for k in range(D + 1)]
    return v, mu


def delsarte(n, m, allowed, verbose=False):
    """LP bound on the size of a constant-weight code in J(n,m) whose nonzero distance
    classes lie in `allowed` (a set of i-values, i = |X\\Y|).  Returns the LP optimum."""
    v, mu = scheme(n, m)
    imax = min(m, n - m)          # v_i = C(m,i)C(n-m,i) = 0 beyond this: relation is empty
    idx = [0] + sorted(i for i in allowed if 1 <= i <= imax)
    # variables a_i for i in idx, with a_0 pinned to 1
    free = idx[1:]
    if not free:
        return 1.0
    # constraints: for k=1..m,  sum_i a_i Q_k(i) >= 0  ->  -sum <= 0
    rows = []
    rhs = []
    for k in range(1, imax + 1):
        Q0 = float(mu[k]) * float(eberlein(n, m, 0, k)) / float(v[0])
        coef = [float(mu[k]) * float(eberlein(n, m, i, k)) / float(v[i]) for i in free]
        sc = max(1.0, max(abs(c) for c in coef), abs(Q0))
        rows.append([-c / sc for c in coef])
        rhs.append(Q0 / sc)
    # a_i <= v_i is valid: for a fixed codeword there are at most v_i points in relation i.
    bnds = [(0.0, float(v[i])) for i in free]
    res = linprog(c=[-1.0] * len(free), A_ub=np.array(rows), b_ub=np.array(rhs),
                  bounds=bnds, method='highs')
    if res.status == 3:
        return float('inf')          # unbounded -> LP gives nothing
    if not res.success:
        return None
    return 1.0 + float(-res.fun)


def delsarte_eps(n, m, allowed, eps, forbidden_min=1):
    """JOB 3 relaxation.  The spectrum restriction is a THEOREM only in char 0; mod p a
    bounded number of sporadic pairs sit off the allowed set.  So allow total inner-distribution
    mass at most `eps` on the forbidden classes (i >= forbidden_min) and re-solve.
    eps = 0 recovers delsarte(); eps large recovers the unconstrained LP."""
    v, mu = scheme(n, m)
    imax = min(m, n - m)
    allow = sorted(i for i in allowed if 1 <= i <= imax)
    forb = sorted(i for i in range(forbidden_min, imax + 1) if i not in set(allow))
    free = allow + forb
    if not free:
        return 1.0
    rows, rhs = [], []
    for k in range(1, imax + 1):
        Q0 = float(mu[k]) * float(eberlein(n, m, 0, k)) / float(v[0])
        coef = [float(mu[k]) * float(eberlein(n, m, i, k)) / float(v[i]) for i in free]
        sc = max(1.0, max(abs(c) for c in coef), abs(Q0))
        rows.append([-c / sc for c in coef])
        rhs.append(Q0 / sc)
    # total mass on forbidden classes <= eps
    rows.append([0.0] * len(allow) + [1.0] * len(forb))
    rhs.append(float(eps))
    bnds = [(0.0, float(v[i])) for i in free]
    res = linprog(c=[-1.0] * len(free), A_ub=np.array(rows), b_ub=np.array(rhs),
                  bounds=bnds, method='highs')
    if res.status == 3:
        return float('inf')
    if not res.success:
        return None
    return 1.0 + float(-res.fun)


def plotkin(n, m, w):
    den = (w + 1) * n - m * (n - m)
    return None if den <= 0 else (w + 1) * n / den


def gv(n, m, t):
    return comb(n, m) / sum(comb(m, i) * comb(n - m, i) for i in range(t))


if __name__ == '__main__':
    print("VALIDATION of the LP implementation")
    print("  sandwich that must hold:  greedy <= A(n,2t,m) <= LP,  and  LP <= Plotkin when Plotkin applies")
    import sys
    sys.path.insert(0, '/tmp/claude-1000/-home-marios-source-proxigap/3d7131ea-18f8-4c82-8e7f-ca88a2937155/scratchpad')
    from greedy import greedy_cw
    print(f"{'n':>4}{'m':>4}{'t':>3} {'greedy lb':>10} {'LP (i>=t)':>11} {'Plotkin':>10} {'GV lb':>9}  ok?")
    for (n, m, t) in [(16,8,3),(16,8,4),(16,8,5),(16,6,3),(16,12,3),(12,6,3),(14,7,3),
                      (16,8,2),(20,10,4),(16,4,2),(10,5,3),(16,8,8),(12,4,4)]:
        g = greedy_cw(n, m, 2 * t)
        lp = delsarte(n, m, set(range(t, m + 1)))
        pk = plotkin(n, m, t - 1)
        gvb = gv(n, m, t)
        ok = (lp is not None) and (g <= lp + 1e-6) and (pk is None or lp <= pk + 1e-6)
        print(f"{n:>4}{m:>4}{t:>3} {g:>10} {lp:>11.3f} {(f'{pk:.3f}' if pk else 'vacuous'):>10} {gvb:>9.2f}  {ok}")
