#!/usr/bin/env python3
"""Exact audit for section 18 of notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md.

Claims checked (rigidity dichotomy for an exact zero e_j(T)=0, T any subset
of Z/N, N a power of two, 1 <= j < |T|):

  A zero is an antipodal matching phi of the j-subsets (sum shifts by N/2).
  Let M have rows 1_{phi(J)} - 1_J.  Either
    (split)  the rational kernel of M contains a nonconstant integer w; then
             the top level set of w(J) gives a PROPER subset G of T and an
             interior index j' with e_{j'}(T_G) = 0; or
    (rigid)  rank M = |T|-1; then for any nonsingular (|T|-1)-minor Delta,
             T is a rotate of a subset of the roots of unity of order
             2^(v_2(Delta)+1), and |Delta| <= (2 min(j,|T|-j))^((|T|-1)/2).

Pair-freeness is not used by the dichotomy; zeros exist only with antipodal
pairs in the tested range, which is what makes the mechanism testable.
Also asserted: no pair-free set in range has an interior zero.

Range: every subset of Z/8, and every subset of Z/16 of size <= 6.
Stdlib only; runs in well under a minute.  Proves nothing at other conductors.
"""
from fractions import Fraction
from itertools import combinations


def shift(a, t):
    d = len(a)
    out = [0] * d
    for r, value in enumerate(a):
        q, s = divmod(r + t, d)
        out[s] += (-1 if q % 2 else 1) * value
    return out


def records(T, N):
    d = N // 2
    out = [[1] + [0] * (d - 1)] + [[0] * d for _ in T]
    for k, t in enumerate(T):
        for j in range(k + 1, 0, -1):
            out[j] = [a + b for a, b in zip(out[j], shift(out[j - 1], t))]
    return out


def matching_rows(T, j, N):
    """Rows 1_{phi(J)} - 1_J of an antipodal matching; requires a zero."""
    d = N // 2
    n = len(T)
    classes = {}
    for J in combinations(range(n), j):
        classes.setdefault(sum(T[i] for i in J) % N, []).append(J)
    rows = []
    for r in range(d):
        lo, hi = classes.get(r, []), classes.get(r + d, [])
        assert len(lo) == len(hi)
        for J, K in zip(lo, hi):
            for A, B in ((J, K), (K, J)):
                row = [0] * n
                for i in B:
                    row[i] += 1
                for i in A:
                    row[i] -= 1
                rows.append(row)
    return rows


def reduce_rows(rows, n):
    """Return (pivot columns, reduced basis rows, indices of pivot rows)."""
    basis, pivots, used = [], [], []
    for idx, row in enumerate(rows):
        v = [Fraction(x) for x in row]
        for b, p in zip(basis, pivots):
            if v[p]:
                f = v[p]
                v = [x - f * y for x, y in zip(v, b)]
        p = next((i for i, x in enumerate(v) if x), None)
        if p is None:
            continue
        v = [x / v[p] for x in v]
        for k, b in enumerate(basis):
            if b[p]:
                f = b[p]
                basis[k] = [x - f * y for x, y in zip(b, v)]
        basis.append(v)
        pivots.append(p)
        used.append(idx)
    return pivots, basis, used


def kernel_vector(pivots, basis, n):
    """A nonconstant integer kernel vector, or None if the kernel is Q*1."""
    free = [c for c in range(n) if c not in pivots]
    for c in free:
        w = [Fraction(0)] * n
        w[c] = Fraction(1)
        for b, p in zip(basis, pivots):
            w[p] = -b[c]
        if len(set(w)) > 1:
            scale = 1
            for x in w:
                scale = scale * x.denominator
            return [int(x * scale) for x in w]
    return None


def determinant(rows):
    m = [[Fraction(x) for x in r] for r in rows]
    n = len(m)
    det = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c]), None)
        if p is None:
            return 0
        if p != c:
            m[c], m[p] = m[p], m[c]
            det = -det
        det *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            if f:
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    assert det.denominator == 1
    return int(det)


def audit(N, max_size):
    d = N // 2
    a = N.bit_length() - 1
    split = rigid = pairfree_sets = 0
    max_ratio = 0.0
    for n in range(2, max_size + 1):
        for T in combinations(range(N), n):
            rec = records(T, N)
            pairfree = len({t % d for t in T}) == n
            pairfree_sets += pairfree
            for j in range(1, n):
                if any(rec[j]):
                    continue
                assert not pairfree, (N, T, j)
                rows = matching_rows(T, j, N)
                pivots, basis, used = reduce_rows(rows, n)
                w = kernel_vector(pivots, basis, n)
                if w is not None:
                    order = sorted(w, reverse=True)
                    theta = order[j - 1]
                    above = sum(1 for x in w if x > theta)
                    G = [T[i] for i in range(n) if w[i] == theta]
                    jp = j - above
                    assert 1 <= jp < len(G) < n, (N, T, j, w)
                    assert not any(records(G, N)[jp]), (N, T, j, G, jp)
                    split += 1
                    continue
                assert len(pivots) == n - 1
                minor = [rows[i][:n - 1] for i in used]
                delta = determinant(minor)
                assert delta != 0
                bound = (2 * min(j, n - j)) ** ((n - 1) / 2)
                assert abs(delta) <= bound + 1e-9
                kappa = (delta & -delta).bit_length() - 1
                step = N >> min(kappa + 1, a)
                assert all((t - T[-1]) % step == 0 for t in T), (N, T, j)
                max_ratio = max(max_ratio, abs(delta) / bound)
                rigid += 1
    return split, rigid, pairfree_sets, max_ratio


def main():
    totals = {}
    for N, max_size in ((8, 8), (16, 6)):
        totals[N] = audit(N, max_size)
        s, r, p, q = totals[N]
        print(f"N={N} size<={max_size}: zeros split={s} rigid={r}; "
              f"pair-free sets with no interior zero={p}; "
              f"max |Delta|/Hadamard={q:.3f}")
    print("rigidity dichotomy: all assertions passed")


if __name__ == '__main__':
    main()
