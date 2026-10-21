"""Toy prize at N = 32 (notes/TOY32_PRIZE_20261021.md, section 5): the Delsarte linear-programming bound for constant-weight codes.

A family of w-subsets of an n-set with pairwise intersections <= w - delta (Johnson distance >= delta) has at most
    max 1 + sum_{i >= delta} a_i   subject to   a_i >= 0,   sum_i a_i P_i(k) / v_i >= -1   (k = 1..w),
where P_i(k) = sum_j (-1)^j C(k, j) C(w-k, i-j) C(n-w-k, i-j) are the Eberlein eigenvalues of the Johnson scheme J(n, w) and
v_i = C(w, i) C(n-w, i). A dual feasible point gives a rigorous certificate; it is checked here in exact rational arithmetic.
Usage: python3 toy32_delsarte.py n w delta        e.g. 32 12 4  (far lines at rung 4 of the 32-point toy)
"""
import sys
from fractions import Fraction
from math import comb
import numpy as np
from scipy.optimize import linprog


def eberlein(n, w, i, k):
    return sum((-1) ** j * comb(k, j) * comb(w - k, i - j) * comb(n - w - k, i - j) for j in range(0, i + 1))


def delsarte(n, w, delta):
    idx = list(range(delta, w + 1))
    v = {i: comb(w, i) * comb(n - w, i) for i in idx}
    # constraints: -sum_i a_i P_i(k)/v_i <= 1 for k = 1..w
    A = [[-eberlein(n, w, i, k) / v[i] for i in idx] for k in range(1, w + 1)]
    b = [1.0] * w
    res = linprog(c=[-1.0] * len(idx), A_ub=A, b_ub=b, bounds=[(0, None)] * len(idx), method="highs")
    assert res.status == 0, res.message
    primal = 1 + sum(res.x)
    # dual: minimize 1 + sum_k y_k  s.t.  sum_k y_k (-P_i(k)/v_i) >= 1 for each i, y >= 0  -> exact certificate
    y = np.maximum(res.ineqlin.marginals * -1, 0)
    ys = [Fraction(yk).limit_denominator(10 ** 9) for yk in y]
    # make the certificate exactly feasible: scale up so every constraint holds
    worst = min(sum(ys[k - 1] * Fraction(-eberlein(n, w, i, k), v[i]) for k in range(1, w + 1)) for i in idx)
    assert worst > 0
    ys = [yk / worst for yk in ys]
    for i in idx:
        assert sum(ys[k - 1] * Fraction(-eberlein(n, w, i, k), v[i]) for k in range(1, w + 1)) >= 1
    cert = 1 + sum(ys)
    return primal, cert, dict(zip(idx, res.x))


if __name__ == "__main__":
    if len(sys.argv) == 4:
        n, w, d = map(int, sys.argv[1:])
        pr, cert, a = delsarte(n, w, d)
        print(f"A({n}, {2 * d}, {w}) <= {pr:.2f} (LP); exact dual certificate {float(cert):.2f}")
    else:
        for n, w, d, known in [(24, 8, 4, 759), (24, 12, 4, 2576), (23, 7, 4, 253)]:
            pr, cert, _ = delsarte(n, w, d)
            print(f"sanity A({n},{2 * d},{w}): LP {pr:.2f}, certificate {float(cert):.2f}, known {known}")
