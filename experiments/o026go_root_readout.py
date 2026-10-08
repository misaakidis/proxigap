"""o026go -- the root read-out of the induction (discussion note, section 48).

At the root of the tree the committee sum is read through the Hasse-Wronskians W_J = det[D^(m_j) r_i(x)] of the alphabet, for 5-sets J of Hasse orders.

Claims.
  (1) [P] Hole-free alphabet r0 = (x^-2, x^-1, 1, x, x^2): W_J = x^(sum e - sum J) det[C(e_i, m_j)], e in {-2..2}.  By Lucas on the 2-adic integers
      e (-2 = ...110, -1 = ...111), C(e, m) mod 2 = [m subset e], so the column of m depends only on its type: 0, 1, 2, odd >= 3, even >= 4; these five
      columns are independent mod 2.  Hence W_J is a unit iff J = {0, 1, 2, a, b} with a odd >= 3 and b even >= 4; otherwise it carries >= one factor 2.
      Checked exhaustively for J inside {0..15}.
  (2) [T] Hole alphabet r = (c, 1/x, 1, x, 1/c), unnormalised: at a chiral x (large n) W_01234 sets the reference; 60 sets J inside {0..10} lie within one
      carry of it, the cheapest at relative valuation -12 (e.g. J = (0, 1, 2, 4, 8)): the 1/c rows' Hasse derivatives carry (1 + x^4)^-(m+1), so
      high orders are cheaper at the root and must be paid for by the routes.
  (3) [P] The read-out depends on the normalisation of the rows (scaling a point's row by f(x) mixes the Hasse rows triangularly); the route expansion
      must use the same rows.  Example: for (1, x, .., x^4) = x^2 r0 only J = {0..4} is nonzero.
Runtime: about 15 seconds.
"""
import itertools
from math import comb

import sympy as sp


def C(e, m):
    return comb(e, m) if e >= 0 else (-1) ** m * comb(m - e - 1, m)


def claim_1():
    E = [-2, -1, 0, 1, 2]
    types = {}
    for m in range(16):
        col = tuple(C(e, m) % 2 for e in E)
        t = 0 if m == 0 else 1 if m == 1 else 2 if m == 2 else ("odd" if m % 2 else "even")
        types.setdefault(t, set()).add(col)
    assert all(len(v) == 1 for v in types.values())
    M2 = sp.Matrix([list(next(iter(types[t]))) for t in (0, 1, 2, "odd", "even")]).T
    assert M2.det() % 2 == 1
    count = 0
    for J in itertools.combinations(range(16), 5):
        d = sp.Matrix(5, 5, lambda i, j: C(E[i], J[j])).det()
        accept = J[:3] == (0, 1, 2) and J[3] % 2 != J[4] % 2 and J[3] >= 3
        assert (d % 2 == 1) == accept, J
        count += accept
    return count


def hasse(f, m, x):
    return sp.diff(f, x, m) / sp.factorial(m)


def _pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, p in enumerate(a):
        if p:
            for j, q in enumerate(b):
                if q:
                    r[i + j] += p * q
    return r


def _padd(a, b):
    n_ = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n_)]


def _pdet(Mx):
    if len(Mx) == 1:
        return Mx[0][0]
    tot = [0]
    for j in range(len(Mx)):
        t = _pmul(Mx[0][j], _pdet([row[:j] + row[j + 1:] for row in Mx[1:]]))
        tot = _padd(tot, t if j % 2 == 0 else [-c for c in t])
    return tot


def claim_2_3():
    x = sp.symbols("x")
    c = x**2 + x**-2
    alph = [c, 1 / x, sp.Integer(1), x, 1 / c]
    Mmax = 10
    cols = {}
    for m in range(Mmax + 1):
        cols[m] = [[int(v) for v in sp.Poly(sp.expand(sp.cancel(hasse(f, m, x) * x ** (m + 3) * (1 + x**4) ** (m + 1))), x).all_coeffs()[::-1]]
                   for f in alph]

    def v_chiral(coeffs):
        best = None
        for k in range(len(coeffs)):
            q = sum(coeffs[i] * comb(i, k) for i in range(k, len(coeffs)))
            if q:
                vv = 10**6 * ((q & -q).bit_length() - 1) + k
                best = vv if best is None else min(best, vv)
        return best

    res = {}
    for J in itertools.combinations(range(Mmax + 1), 5):
        p = _pdet([[cols[m][i] for m in J] for i in range(5)])
        if any(p):
            res[J] = v_chiral(p) - 4 * sum(m + 1 for m in J)
    base = res[(0, 1, 2, 3, 4)]
    within = [J for J, v in res.items() if v - base < 10**6]
    cheapest = min(v - base for v in res.values())
    assert len(within) == 60 and cheapest == -12 and res[(0, 1, 2, 4, 8)] - base == -12, (len(within), cheapest)
    nz = [J for J in itertools.combinations(range(12), 5) if sp.Matrix(5, 5, lambda i, j: comb(i, J[j])).det() != 0]
    assert nz == [(0, 1, 2, 3, 4)]
    return len(within), cheapest


if __name__ == "__main__":
    print("(1) hole-free root accepts exactly J = {0,1,2,odd>=3,even>=4}: %d such J inside {0..15}" % claim_1())
    w, ch = claim_2_3()
    print("(2)-(3) hole alphabet: %d J within one carry of W_01234, cheapest relative valuation %d; x^2-normalised rows accept only {0..4}" % (w, ch))
    print("all claims pass")
