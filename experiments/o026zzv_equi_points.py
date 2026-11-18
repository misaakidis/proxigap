#!/usr/bin/env python3
"""Point count of one Hankel scroll against a rational normal scroll of the same degree.

Harness for notes/ROUTE_EQUI_POINTS_20261118.md. Exact arithmetic in F_17 and an
exhaustive check in F_5. Runtime: under a second.

Claims encoded by the asserts.
[P] The rational normal curve (s:t) -> (s^2:st:t^2) is a bijection from P^1 onto
    the conic Y^2 = XZ, so that conic has p+1 points. Checked at p = 17.
[P] For t = 1 the only minor is a binary quadratic, nonzero when the syndromes
    are independent, so a scroll in P^1 has at most 2 points. At N = 4, p = 5 the
    maximum is 2, and every codimension-0 pencil fills P^t.
[T] N = 8, p = 17, words supported at {0} and at {1}: syndromes (1,1,1,1) and
    (9,13,15,16), no coordinate zero, 35 points of the scroll in P^2.
    The form is 4*(l0+l1+l2)*(l0+9*l1+13*l2). Discriminant 0.
    Words supported at {0,1} and at {0,2}: syndromes (10,14,16,0) and (14,0,5,2),
    not a sector pencil, 18 points, discriminant 3.
[T] Syndromes (1,0,1,1) and (0,1,1,2), realized by the words
    (6,6,13,12,0,0,0,0) and (13,7,0,4,0,0,0,0), give a rank-2 conic with
    discriminant 0 and exactly 1 point. On a complement of the radical the
    binary discriminant is 14, a nonsquare. The 35-point form has rank 2 and
    binary discriminant 13, a square. The 18-point form has rank 3.
[P] A nonzero ternary quadratic over an odd prime field has point count p+1
    (rank 3, or rank 1), 2p+1 (split rank 2), or 1 (non-split rank 2). The
    length-4 Hankel minor is that form, and it is identically zero precisely
    when the two syndromes are parallel. No fourth count.
[T] The same two words, read to length 5, give three rank-3 minors in P^2.
    Each has 18 points. Any two meet in 4 points. All three meet in 3 points.
[X] A complete intersection of two rank-3 quadrics in P^2 has 4 points. The
    scroll has 3. The rank does not determine the count.
The prize is not proved.
"""

import itertools

P8 = 17
N8 = 8
P4 = 5


def primitive_root_power(N, p):
    g = next(
        r
        for r in range(2, p)
        if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1
    )
    om = pow(g, (p - 1) // N, p)
    return [pow(om, i, p) for i in range(N)]


def syndrome(u, X, p, w):
    N = len(X)
    return [sum(u[i] * pow(X[i], j, p) for i in range(N)) % p for j in range(1, w + 1)]


def apply_hankel(s, lam, c, p):
    t = len(lam) - 1
    return [sum(lam[i] * s[j + i] for i in range(t + 1)) % p for j in range(c)]


def rank_at_most_one(va, vb, p):
    for i in range(len(va)):
        for j in range(i + 1, len(va)):
            if (va[i] * vb[j] - va[j] * vb[i]) % p:
                return False
    return True


def projective_canon(coords, p):
    i = next(j for j, c in enumerate(coords) if c % p)
    inv = pow(coords[i], -1, p)
    return tuple((c * inv) % p for c in coords)


def scroll_points(a, b, c, p):
    t = len(a) - c
    seen = set()
    for coords in itertools.product(range(p), repeat=t + 1):
        if all(x == 0 for x in coords):
            continue
        can = projective_canon(coords, p)
        if can in seen:
            continue
        va = apply_hankel(a, coords, c, p)
        vb = apply_hankel(b, coords, c, p)
        if rank_at_most_one(va, vb, p):
            seen.add(can)
    return len(seen)


def conic_points(p):
    """F_p-points of Y^2 = XZ in P^2, and the image of (s:t) -> (s^2:st:t^2)."""
    seen = set()
    for X, Y, Z in itertools.product(range(p), repeat=3):
        if (X, Y, Z) == (0, 0, 0):
            continue
        if (Y * Y - X * Z) % p:
            continue
        seen.add(projective_canon((X, Y, Z), p))
    image = set()
    for s, t in itertools.product(range(p), repeat=2):
        if (s, t) == (0, 0):
            continue
        image.add(projective_canon((s * s % p, s * t % p, t * t % p), p))
    assert image == seen
    return len(seen)


def _spread(a, b, p):
    """True when the 2 x w matrix has rank 2. Used when some b-entry vanishes."""
    w = len(a)
    rank = 0
    rows = [list(a), list(b)]
    col = 0
    while rank < 2 and col < w:
        piv = next((i for i in range(rank, 2) if rows[i][col] % p), None)
        if piv is None:
            col += 1
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][col], -1, p)
        rows[rank] = [(v * inv) % p for v in rows[rank]]
        other = 1 - rank
        if rows[other][col] % p:
            f = rows[other][col]
            rows[other] = [(v - f * u) % p for v, u in zip(rows[other], rows[rank])]
        rank += 1
        col += 1
    return rank == 2


def sector_supported(a, b, N):
    w = len(a)
    for m in range(2, N + 1):
        if N % m:
            continue
        for r in range(m):
            def on_class(s, m=m, r=r):
                return all(s[j] == 0 or (j + 1) % m == r for j in range(w))

            if on_class(a) and on_class(b):
                return True
    return False


def symmetric_matrix(a, b, p):
    """Matrix of Q(lambda) = lambda^T M lambda, for the 2x2 Hankel minor."""

    def minor(i, j):
        return (a[i] * b[j] - a[j] * b[i]) % p

    p01, p02, p03 = minor(0, 1), minor(0, 2), minor(0, 3)
    p12, p13, p23 = minor(1, 2), minor(1, 3), minor(2, 3)
    half = pow(2, -1, p)
    return [
        [p01, p02 * half % p, (p03 - p12) * half % p],
        [p02 * half % p, p12, p13 * half % p],
        [(p03 - p12) * half % p, p13 * half % p, p23],
    ]


def det3(M, p):
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    ) % p


def binary_discriminant(M, p):
    """Discriminant of Q on the complement of ker M, for rank exactly 2.

    The kernel vector is normalized to 1 on the unique non-pivot coordinate,
    and the complement is the other two standard basis vectors. The returned
    value is H^2 - AB for that binary matrix. It is a square precisely when
    the form splits into distinct linear factors over F_p.
    """
    A = [row[:] for row in M]
    where = []
    rank = 0
    for col in range(3):
        piv = next((i for i in range(rank, 3) if A[i][col] % p), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], -1, p)
        A[rank] = [(x * inv) % p for x in A[rank]]
        for i in range(3):
            if i != rank and A[i][col] % p:
                f = A[i][col]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rank])]
        where.append(col)
        rank += 1
    assert rank == 2 and len(where) == 2
    free = next(j for j in range(3) if j not in where)
    kernel = [0, 0, 0]
    kernel[free] = 1
    for i, col in enumerate(where):
        kernel[col] = (-A[i][free]) % p
    axes = [j for j in range(3) if j != next(i for i in range(3) if kernel[i] % p)]
    basis = []
    for j in axes:
        vec = [0, 0, 0]
        vec[j] = 1
        basis.append(vec)

    def bilinear(u, w):
        return sum(u[r] * sum(M[r][c] * w[c] for c in range(3)) for r in range(3)) % p

    aa, hh, bb = bilinear(basis[0], basis[0]), bilinear(basis[0], basis[1]), bilinear(basis[1], basis[1])
    delta = (hh * hh - aa * bb) % p
    assert delta % p
    return kernel, delta


def legendre(a, p):
    return pow(a % p, (p - 1) // 2, p)


def matrix_rank(M, p):
    A = [row[:] for row in M]
    rank = 0
    for col in range(len(A[0])):
        piv = next((i for i in range(rank, len(A)) if A[i][col] % p), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], -1, p)
        A[rank] = [(x * inv) % p for x in A[rank]]
        for i in range(len(A)):
            if i != rank and A[i][col] % p:
                f = A[i][col]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rank])]
        rank += 1
    return rank


def quad_is_degree_two(a, b, p):
    """The single 2x2 minor, for t = c = 2, is homogeneous of degree 2 and not zero."""
    # lam = (l0, l1, l2); columns are Hankel images.
    coeffs = {}

    def add(mon, val):
        coeffs[mon] = (coeffs.get(mon, 0) + val) % p

    # Expand (a·l)_0 * (b·l)_1 - (a·l)_1 * (b·l)_0 with the shifts of length 4.
    A = [a[0], a[1], a[2]]
    B = [a[1], a[2], a[3]]
    C = [b[0], b[1], b[2]]
    D = [b[1], b[2], b[3]]
    for i in range(3):
        for j in range(3):
            mon = [0, 0, 0]
            mon[i] += 1
            mon[j] += 1
            add(tuple(mon), A[i] * D[j] - B[i] * C[j])
    assert all(sum(mon) == 2 for mon in coeffs)
    assert any(v % p for v in coeffs.values())
    return coeffs


def binary_matches_minors():
    """The t=1 minor is the three Pluecker coordinates of the two syndrome rows."""
    for a in itertools.product(range(-1, 2), repeat=3):
        for b in itertools.product(range(-1, 2), repeat=3):
            c20 = a[0] * b[1] - a[1] * b[0]
            c11 = (a[0] * b[2] + a[1] * b[1]) - (a[1] * b[1] + a[2] * b[0])
            c02 = a[1] * b[2] - a[2] * b[1]
            assert (c20, c11, c02) == (
                a[0] * b[1] - a[1] * b[0],
                a[0] * b[2] - a[2] * b[0],
                a[1] * b[2] - a[2] * b[1],
            )
    # Parallel rows: every coefficient vanishes. Independent rows: not all do.
    assert binary_coeffs_zero((2, 3, 6), (4, 6, 12))
    assert not binary_coeffs_zero((1, 0, 0), (0, 1, 0))


def monomial_coeffs(a, b):
    """Integer coefficients of the length-4 Hankel minor, as a quadratic in λ."""
    coeffs = {}

    def add(mon, val):
        coeffs[mon] = coeffs.get(mon, 0) + val

    rows = ([a[0], a[1], a[2]], [a[1], a[2], a[3]], [b[0], b[1], b[2]], [b[1], b[2], b[3]])
    A, B, C, D = rows
    for i in range(3):
        for j in range(3):
            mon = [0, 0, 0]
            mon[i] += 1
            mon[j] += 1
            add(tuple(mon), A[i] * D[j] - B[i] * C[j])
    return coeffs


def plucker_coeffs(a, b):
    """The same six coefficients, written as Plücker coordinates of the two rows."""

    def minor(i, j):
        return a[i] * b[j] - a[j] * b[i]

    return {
        (2, 0, 0): minor(0, 1),
        (0, 2, 0): minor(1, 2),
        (0, 0, 2): minor(2, 3),
        (1, 1, 0): minor(0, 2),
        (0, 1, 1): minor(1, 3),
        (1, 0, 1): minor(0, 3) - minor(1, 2),
    }


def hankel_coeffs_are_plucker():
    """The minor vanishes if and only if the two length-4 syndromes are parallel.

    Both sides are bilinear in the syndrome rows, so agreement on {0,1}^4 is
    the identity. The six expressions are zero together exactly when every
    2×2 minor is zero.
    """
    keys = ((2, 0, 0), (0, 2, 0), (0, 0, 2), (1, 1, 0), (0, 1, 1), (1, 0, 1))
    for a in itertools.product(range(2), repeat=4):
        for b in itertools.product(range(2), repeat=4):
            got = monomial_coeffs(a, b)
            want = plucker_coeffs(a, b)
            for mon in keys:
                assert got.get(mon, 0) == want[mon]
            p12 = want[(0, 2, 0)]
            minors = (
                want[(2, 0, 0)],
                want[(1, 1, 0)],
                want[(1, 0, 1)] + p12,
                p12,
                want[(0, 1, 1)],
                want[(0, 0, 2)],
            )
            assert all(v == 0 for v in want.values()) == all(v == 0 for v in minors)
    assert all(v == 0 for v in plucker_coeffs((1, 2, 3, 4), (2, 4, 6, 8)).values())
    assert any(plucker_coeffs((1, 0, 0, 0), (0, 1, 0, 0)).values())


def row_conic_matrix(ra, rb, sa, sb, p):
    """Symmetric matrix of (ra·λ)(sb·λ) - (rb·λ)(sa·λ) on P^2."""
    n = 3
    coeff = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            coeff[i][j] = (ra[i] * sb[j] - rb[i] * sa[j]) % p
    half = pow(2, -1, p)
    M = [[0] * n for _ in range(n)]
    for i in range(n):
        M[i][i] = coeff[i][i]
        for j in range(i + 1, n):
            cij = (coeff[i][j] + coeff[j][i]) % p
            M[i][j] = M[j][i] = cij * half % p
    return M


def conic_zero_set(M, p):
    seen = set()
    for coords in itertools.product(range(p), repeat=3):
        if all(x == 0 for x in coords):
            continue
        value = sum(coords[i] * sum(M[i][j] * coords[j] for j in range(3)) for i in range(3)) % p
        if value:
            continue
        seen.add(projective_canon(coords, p))
    return seen


def projective_zeros(p, predicate):
    seen = set()
    for coords in itertools.product(range(p), repeat=3):
        if all(x == 0 for x in coords):
            continue
        if predicate(*coords) % p:
            continue
        seen.add(projective_canon(coords, p))
    return len(seen)


def binary_coeffs_zero(a, b):
    return (
        a[0] * b[1] - a[1] * b[0] == 0
        and a[0] * b[2] - a[2] * b[0] == 0
        and a[1] * b[2] - a[2] * b[1] == 0
    )


def census_n4():
    """Independent syndrome pairs at N = 4, p = 5.

    A 1-row matrix has no 2x2 minor, so the locus is all of P^t.
    The remaining shape is a binary quadratic on P^1, counted by enumeration.
    """
    p = P4
    whole = {}
    for t, ambient in ((1, p + 1), (2, (p**3 - 1) // (p - 1))):
        # one independent pair is enough: the ideal is empty for every pencil
        a = [1] + [0] * t
        b = [0, 1] + [0] * (t - 1)
        assert scroll_points(a, b, 1, p) == ambient
        whole[(t + 1, t, 1)] = ambient
    top = 0
    for aval in itertools.product(range(p), repeat=3):
        for bval in itertools.product(range(p), repeat=3):
            if not _spread(aval, bval, p):
                continue
            # P^1 = {(1:λ)} ∪ {(0:1)}. One minor, two linear forms in (λ0, λ1).
            n = 0
            for lam in [(1, x) for x in range(p)] + [(0, 1)]:
                va = apply_hankel(aval, lam, 2, p)
                vb = apply_hankel(bval, lam, 2, p)
                n += rank_at_most_one(va, vb, p)
            top = max(top, n)
    assert top == 2
    whole[(3, 1, 2)] = top
    return whole


def main():
    binary_matches_minors()
    hankel_coeffs_are_plucker()
    p = P8
    assert conic_points(p) == p + 1
    # Normal forms of a ternary quadratic: the three counts, and no other.
    assert projective_zeros(p, lambda x, y, z: x * x) == p + 1
    assert projective_zeros(p, lambda x, y, z: x * y) == 2 * p + 1
    assert projective_zeros(p, lambda x, y, z: (x * x - 3 * y * y) % p) == 1

    X = primitive_root_power(N8, p)
    u = [0] * N8
    v = [0] * N8
    u[0] = 1
    v[1] = 1
    a = syndrome(u, X, p, 4)
    b = syndrome(v, X, p, 4)
    assert a == [1, 1, 1, 1]
    assert b == [9, 13, 15, 16]
    assert not sector_supported(a, b, N8)
    quad_is_degree_two(a, b, p)
    witness = scroll_points(a, b, 2, p)
    assert witness == 35
    assert witness > p + 1
    assert witness < (p**3 - 1) // (p - 1)

    u2 = [0] * N8
    v2 = [0] * N8
    u2[0] = u2[1] = 1
    v2[0] = v2[2] = 1
    a2 = syndrome(u2, X, p, 4)
    b2 = syndrome(v2, X, p, 4)
    assert a2 == [10, 14, 16, 0]
    assert b2 == [14, 0, 5, 2]
    assert not sector_supported(a2, b2, N8)
    assert scroll_points(a2, b2, 2, p) == p + 1
    smooth = symmetric_matrix(a2, b2, p)
    assert det3(smooth, p) == 3
    assert matrix_rank(smooth, p) == 3

    form = quad_is_degree_two(a, b, p)
    product = {}
    left, right, scale = (1, 1, 1), (1, 9, 13), 4
    assert all(left) and all(right)
    for i, fi in enumerate(left):
        for j, gj in enumerate(right):
            mon = [0, 0, 0]
            mon[i] += 1
            mon[j] += 1
            key = tuple(mon)
            product[key] = (product.get(key, 0) + scale * fi * gj) % p
    for mon in [(2, 0, 0), (0, 2, 0), (0, 0, 2), (1, 1, 0), (1, 0, 1), (0, 1, 1)]:
        assert form.get(mon, 0) % p == product.get(mon, 0) % p
    split_m = symmetric_matrix(a, b, p)
    assert det3(split_m, p) == 0
    assert matrix_rank(split_m, p) == 2
    _split_vertex, split_delta = binary_discriminant(split_m, p)
    assert split_delta == 13 and legendre(split_delta, p) == 1

    ua = [6, 6, 13, 12, 0, 0, 0, 0]
    ub = [13, 7, 0, 4, 0, 0, 0, 0]
    aa = syndrome(ua, X, p, 4)
    bb = syndrome(ub, X, p, 4)
    assert aa == [1, 0, 1, 1]
    assert bb == [0, 1, 1, 2]
    aniso = symmetric_matrix(aa, bb, p)
    assert det3(aniso, p) == 0
    assert matrix_rank(aniso, p) == 2
    _vertex, aniso_delta = binary_discriminant(aniso, p)
    assert aniso_delta == 14 and legendre(aniso_delta, p) == p - 1
    one = scroll_points(aa, bb, 2, p)
    assert one == 1
    assert one != p + 1 and one != 2 * p + 1

    # Length 5: three minors in P^2. The scroll is their common zero locus.
    a5 = syndrome(u2, X, p, 5)
    b5 = syndrome(v2, X, p, 5)
    assert a5 == [10, 14, 16, 0, 9]
    assert b5 == [14, 0, 5, 2, 14]
    Ha = [a5[0:3], a5[1:4], a5[2:5]]
    Hb = [b5[0:3], b5[1:4], b5[2:5]]
    assert matrix_rank(Ha + Hb, p) == 3
    zeros = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        M = row_conic_matrix(Ha[i], Ha[j], Hb[i], Hb[j], p)
        assert matrix_rank(M, p) == 3
        zeros.append(conic_zero_set(M, p))
        assert len(zeros[-1]) == p + 1
    assert zeros[0] == conic_zero_set(smooth, p)
    for i in range(3):
        for j in range(i + 1, 3):
            assert len(zeros[i] & zeros[j]) == 4
    common = zeros[0] & zeros[1] & zeros[2]
    assert common == {
        (1, 11, 8),
        (1, 12, 4),
        (1, 14, 2),
    }
    assert scroll_points(a5, b5, 3, p) == 3
    assert len(common) != 4

    worst4 = census_n4()
    print(
        f"rank3 {p + 1}; split-rank2 {witness}; nonsplit-rank2 {one}; three-minors {len(common)}; N=4 maxima {worst4}",
        flush=True,
    )
    print("PASS")


if __name__ == "__main__":
    main()
