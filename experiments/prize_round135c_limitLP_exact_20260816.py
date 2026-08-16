#!/usr/bin/env python3
"""ROUND 135c -- the p->infinity coset LP, exact two-phase simplex.

Limit LP at rung t (T = n-k-t, d = n-k+1):
    minimize f(0)
    s.t.  L_u(f) := sum_{m>=0} (-1)^m C(n-u,m) f(u+m) >= 0   for u = 0..d-1
          f(a) >= 1 (a <= T),   f(a) >= 0 (T < a < d),   f(a) = 0 (a >= d).

KEY STRUCTURAL FACT found on the way: the pure geometric f(a) = z^{a-T}
(untruncated) satisfies L_u = z^{u-T} (1-z)^{n-u} > 0 for every z in (0,1) --
so the PD cone contains all completely monotone sequences, and the LP is about
the price of TRUNCATION at d (forced by the code's weight enumerator).

Exact rational arithmetic throughout; standard two-phase simplex (Bland).
"""
import sys
from fractions import Fraction
from math import comb, log2


def simplex(c, A, b):
    """min c.x s.t. A x = b, x >= 0.  Two-phase, Bland's rule, Fractions.
    Returns (value, x) or None."""
    m, n = len(A), len(c)
    # make b >= 0
    A = [row[:] for row in A]
    b = b[:]
    for i in range(m):
        if b[i] < 0:
            A[i] = [-v for v in A[i]]
            b[i] = -b[i]
    # phase 1
    T = [A[i][:] + [Fraction(1) if j == i else Fraction(0) for j in range(m)] + [b[i]]
         for i in range(m)]
    basis = [n + i for i in range(m)]
    cost1 = [Fraction(0)] * n + [Fraction(1)] * m

    def run(T, basis, cost, ncols):
        it = 0
        m_ = len(T)
        while it < 200000:
            it += 1
            cb = [cost[basis[i]] for i in range(m_)]
            enter = -1
            for j in range(ncols):
                zj = sum(cb[i] * T[i][j] for i in range(m_))
                if zj - cost[j] > 0:
                    enter = j
                    break
            if enter < 0:
                return True
            leave, best = -1, None
            for i in range(m_):
                if T[i][enter] > 0:
                    r = T[i][-1] / T[i][enter]
                    if best is None or r < best or (r == best and basis[i] < basis[leave]):
                        best, leave = r, i
            if leave < 0:
                return False                    # unbounded
            piv = T[leave][enter]
            T[leave] = [v / piv for v in T[leave]]
            for i in range(m_):
                if i != leave and T[i][enter] != 0:
                    f = T[i][enter]
                    T[i] = [T[i][j] - f * T[leave][j] for j in range(len(T[0]))]
            basis[leave] = enter
        return None

    ok = run(T, basis, cost1, n + m)
    if not ok:
        return None
    val1 = sum(cost1[basis[i]] * T[i][-1] for i in range(m))
    if val1 != 0:
        return None                             # infeasible
    # drive artificials out of basis if present (degenerate)
    for i in range(m):
        if basis[i] >= n:
            for j in range(n):
                if T[i][j] != 0:
                    piv = T[i][j]
                    T[i] = [v / piv for v in T[i]]
                    for i2 in range(m):
                        if i2 != i and T[i2][j] != 0:
                            f = T[i2][j]
                            T[i2] = [T[i2][jj] - f * T[i][jj] for jj in range(len(T[0]))]
                    basis[i] = j
                    break
    # phase 2: drop artificial columns
    T2 = [row[:n] + [row[-1]] for row in T]
    cost2 = list(c)
    ok = run(T2, basis, cost2, n)
    if ok is not True:
        return None
    x = [Fraction(0)] * n
    for i in range(m):
        if basis[i] < n:
            x[basis[i]] = T2[i][-1]
    return sum(c[j] * x[j] for j in range(n)), x


def limit_lp(n, k, t):
    d = n - k + 1
    T = n - k - t
    nv = d
    # variables: f(0..d-1) = y_a + lower_a with y >= 0;  slacks for L_u rows.
    lower = [Fraction(1) if a <= T else Fraction(0) for a in range(nv)]
    # L_u(y + lower) >= 0  ->  -L_u(y) <= L_u(lower)
    A_eq, b_eq, c = [], [], []
    # standard form: variables y(0..nv-1), s(0..d-1) slack:  -L_u(y) + s_u = L_u(lower)
    for u in range(d):
        row = [Fraction(0)] * (nv + d)
        for a in range(u, nv):
            row[a] = Fraction(((-1) ** (a - u + 1)) * comb(n - u, a - u))   # -L_u coeff
        row[nv + u] = Fraction(1)
        Lul = sum(Fraction(((-1) ** (a - u)) * comb(n - u, a - u)) * lower[a]
                  for a in range(u, nv))
        A_eq.append(row)
        b_eq.append(Lul)
    c = [Fraction(1) if j == 0 else Fraction(0) for j in range(nv)] + [Fraction(0)] * d
    out = simplex(c, A_eq, b_eq)
    if out is None:
        return None, None
    val, x = out
    f = [x[a] + lower[a] for a in range(nv)]
    # exact certification
    for u in range(d):
        Lu = sum(((-1) ** (a - u)) * comb(n - u, a - u) * f[a] for a in range(u, nv))
        assert Lu >= 0, (u, Lu)
    for a in range(nv):
        assert f[a] >= (1 if a <= T else 0)
    return val, f


def main():
    print("=" * 100)
    print("135c. LIMIT COSET LP, EXACT.  bound = f(0): every coset of every distance-d code")
    print("      over a large-alphabet field has <= f(0) vectors of weight <= T   [p -> infinity]")
    print("=" * 100)
    print(f"{'n':>4} {'k':>4} {'t':>3} {'T':>4} {'d':>4} {'LP f(0)':>16} {'log2':>8}"
          f" {'2^T':>12} {'LP/2^T':>8} {'witness':>10} {'LP/wit':>8}")
    import sys as _s
    for n in (16, 24, 32, 48, 64):
        k = n // 2
        for t in (2, 3, 4, 5):
            T = n - k - t
            if T < 1:
                continue
            val, f = limit_lp(n, k, t)
            if val is None:
                print(f"{n:4d} {k:4d} {t:3d} {T:4d} {n-k+1:4d}       FAILED")
                continue
            fv = float(val)
            s = k + t if (k + t) % 2 == 0 else k + t - 1
            wit = comb(n // 2, s // 2)
            print(f"{n:4d} {k:4d} {t:3d} {T:4d} {n-k+1:4d} {fv:16.3f} {log2(fv):8.3f}"
                  f" {2**T:12d} {fv/2**T:8.3f} {wit:10d} {fv/wit:8.3f}")
            _s.stdout.flush()
        print()


if __name__ == "__main__":
    main()
