"""FRI fold of the shortened tensor code, as an equalizer of erasure patterns.

Scroll note, sections 20, 37, 40.  Exact arithmetic in Q(i).  No FFT.

The sum code is RS[k] on the rows plus the pencil span{1, z} on the columns.
h^1 is the dimension of RS[k]^perp tensor GRS_{M-2}(z) shortened to the agreement
pattern.  delta is the dimension of sum-code words supported on the complementary
erasure pattern.  An erasure pattern is uncorrectable when delta > 0.  On each
pattern named in the claims, every column has agreement coverage at least 3, so
the free-line deficit of section 40 is 0 and delta is the non-trivial dimension.

Claims asserted, N = 4, k = 2, M = 4, challenges z = (0, 1, 2, 3), domain the
powers of i:
  [P] the fold injects the shortened code into the sum of the two sector codes
      on the double-erasure image (one sector twisted by y);
  [X] spins are not units: one erased cell has h^1 = 3, and each full image
      sector has h^1 = 2;
  [X] the pattern with row z = 3 erased at exponents {0, 1, 2}, and the other
      fifteen patterns that erase three points of a single row, have delta = 1,
      while both image sectors (a single erased point on mu_2) have delta = 0;
  [T] every one of the 137 patterns with at most two erased cells has delta = 0,
      and these sixteen are the only patterns with at most three erased cells
      whose image sectors are both correctable;
  [T] the saturated row, exponents {0, 1, 2, 3}, has delta = 2, and each image
      sector has delta = 1.
The same three-point pattern at challenges (0, 1, 2, 5) has the same dimensions.

The identity delta_N = delta(even image) + delta(odd image) + rank(pin conditions),
with both images the double-erasure pattern and the rank taken on the sum code
of the any-erasure projection, reads 0 = 0 + 0 + 0 on one erased cell,
1 = 0 + 0 + 1 on the three-point pattern, and 2 = 1 + 1 + 0 on the saturated row.
[X] The smallest disagreement is N = 4, k = 2, three challenges z = (0, 1, 2),
exponents {0, 1} erased in the row z = 2: delta = 0, both image sectors
delta = 0, and the two pin conditions have rank 2.  Every pattern on two
challenges agrees, and no pattern with fewer cells on three challenges disagrees.

The corrected rank is the rank of those pin coordinates on the shortened code.
The same three patterns then read (0, 0, 0), (1, 0, 1) and (2, 1, 0).
Applied to the full-fibre part of an arbitrary pattern, the identity holds for
every erasure pattern.  At N = 8, k = 2, four challenges, it was checked on the
patterns named in the route note, including the row with exponents
{0, 1, 2, 3, 4, 5, 6}, triple (1, 0, 1).  The three-point pattern keeps pin
rank 1 at both (0, 1, 2, 3) and (0, 1, 2, 5).
Runtime: about six minutes.
"""
from fractions import Fraction
import itertools

Z0 = (Fraction(0), Fraction(0))
O = (Fraction(1), Fraction(0))
II = (Fraction(0), Fraction(1))


def gadd(u, v):
    return (u[0] + v[0], u[1] + v[1])


def gsub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def gmul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def gdiv(u, v):
    den = v[0] * v[0] + v[1] * v[1]
    return ((u[0] * v[0] + u[1] * v[1]) / den, (u[1] * v[0] - u[0] * v[1]) / den)


def giz(u):
    return u[0] == 0 and u[1] == 0


def Z(n):
    return (Fraction(n), Fraction(0))


def rank(rows, ncols):
    A = [r[:] for r in rows]
    m = len(A)
    if m == 0:
        return 0
    rnk = 0
    for c in range(ncols):
        piv = next((i for i in range(rnk, m) if not giz(A[i][c])), None)
        if piv is None:
            continue
        A[rnk], A[piv] = A[piv], A[rnk]
        inv = gdiv(O, A[rnk][c])
        A[rnk] = [gmul(x, inv) for x in A[rnk]]
        for i in range(m):
            if i != rnk and not giz(A[i][c]):
                f = A[i][c]
                A[i] = [gsub(a, gmul(f, b)) for a, b in zip(A[i], A[rnk])]
        rnk += 1
    return rnk


def kernel_basis(eqs, n):
    A = [r[:] for r in eqs]
    m = len(A)
    pivot_row = {}
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, m) if not giz(A[i][c])), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = gdiv(O, A[r][c])
        A[r] = [gmul(x, inv) for x in A[r]]
        for i in range(m):
            if i != r and not giz(A[i][c]):
                f = A[i][c]
                A[i] = [gsub(a, gmul(f, b)) for a, b in zip(A[i], A[r])]
        pivot_row[c] = r
        r += 1
    basis = []
    neg = (Fraction(-1), Fraction(0))
    for free in range(n):
        if free in pivot_row:
            continue
        v = [Z0] * n
        v[free] = O
        for c, rr in pivot_row.items():
            v[c] = gmul(neg, A[rr][free])
        basis.append(v)
    return basis


PTS4 = [O, II, (Fraction(-1), Fraction(0)), (Fraction(0), Fraction(-1))]
PTS2 = [O, (Fraction(-1), Fraction(0))]


def equations(masks, pts, k, zs, twist=0):
    N = len(pts)
    M = len(zs)
    cells = [(i, x) for i, m in enumerate(masks) for x in range(N) if ((m >> x) & 1) == 0]
    n = len(cells)
    pos = {c: t for t, c in enumerate(cells)}
    byr = [[] for _ in range(M)]
    byc = [[] for _ in range(N)]
    for i, x in cells:
        byr[i].append(x)
        byc[x].append(i)
    eqs = []
    lo, hi = (1, k + 1) if twist else (0, k)
    for i in range(M):
        for e in range(lo, hi):
            row = [Z0] * n
            for x in byr[i]:
                pe = O
                px = pts[x]
                for _ in range(e):
                    pe = gmul(pe, px)
                row[pos[(i, x)]] = pe
            eqs.append(row)
    for x in range(N):
        if not byc[x]:
            continue
        r1 = [Z0] * n
        rz = [Z0] * n
        for i in byc[x]:
            r1[pos[(i, x)]] = O
            rz[pos[(i, x)]] = zs[i]
        eqs.append(r1)
        eqs.append(rz)
    return cells, eqs


def h1(masks, pts, k, zs, twist=0):
    cells, eqs = equations(masks, pts, k, zs, twist)
    if not cells:
        return 0
    return len(cells) - rank(eqs, len(cells))


def double_image(masks):
    """Erasure on mu_{N/2}: image point c is erased only when both fibre points are."""
    out = []
    for m in masks:
        b = 0
        for c in range(2):
            if (m >> c) & 1 and (m >> (c + 2)) & 1:
                b |= 1 << c
        out.append(b)
    return tuple(out)


def primal_delta(masks, pts, k, zs):
    """dim of sum-code matrices supported on the erasure pattern."""
    N = len(pts)
    M = len(zs)
    nunk = M * k + 2 * N
    E = {(i, x) for i, m in enumerate(masks) for x in range(N) if (m >> x) & 1}

    def sol(erase):
        eqs = []
        for i in range(M):
            for x in range(N):
                if (i, x) in erase:
                    continue
                row = [Z0] * nunk
                pe = O
                px = pts[x]
                for e in range(k):
                    row[i * k + e] = pe
                    pe = gmul(pe, px)
                row[M * k + x] = O
                row[M * k + N + x] = zs[i]
                eqs.append(row)
        return nunk - rank(eqs, nunk)

    return sol(E) - sol(set())


def sector_bases(masks, zs):
    out = []
    for twist in (0, 1):
        cells, eqs = equations(masks, PTS2, 1, zs, twist)
        pos = {c: t for t, c in enumerate(cells)}
        basis = kernel_basis(eqs, len(cells)) if cells else []
        out.append((pos, basis))
    return out


def equalizer_dim(masks, zs):
    """Dimension of pairs of sector words on the double-erasure image obeying the pins.

    A fibre with both points erased is already absent from the image agreement.
    A fibre with only the section point s = i^c erased imposes alpha = -s * beta,
    and gamma = y * beta with y = s^2, so alpha + s * y^{-1} * gamma = 0.
    """
    im = double_image(masks)
    (pos0, b0), (pos1, b1) = sector_bases(im, zs)
    if not b0 and not b1:
        return 0
    conds = []
    for row in range(4):
        m = masks[row]
        for c in range(2):
            left = (m >> c) & 1
            right = (m >> (c + 2)) & 1
            if left == right:
                continue
            # exactly one point erased. Section s = i^c sits at exponent c.
            s = PTS4[c]
            y = PTS2[c]
            # erased point is s when left else -s.
            # lambda(s) = alpha + s beta, lambda(-s) = alpha - s beta.
            # If s is erased, alpha = -s beta; if -s is erased, alpha = s beta.
            sign = gsub(Z0, s) if left else s  # alpha = sign * beta
            # beta = y^{-1} gamma, alpha - sign * y^{-1} gamma = 0
            coef = gmul(sign, gdiv(O, y))
            # condition alpha - coef * gamma = 0 at (row, c)
            conds.append((row, c, coef))
    # coordinates: basis of sector 0, then sector 1
    n0, n1 = len(b0), len(b1)
    rows = []
    for row, c, coef in conds:
        if (row, c) not in pos0 or (row, c) not in pos1:
            continue
        rr = [Z0] * (n0 + n1)
        t0 = pos0[(row, c)]
        t1 = pos1[(row, c)]
        for j, v in enumerate(b0):
            rr[j] = v[t0]
        for j, v in enumerate(b1):
            rr[n0 + j] = gsub(Z0, gmul(coef, v[t1]))
        rows.append(rr)
    dropped = rank(rows, n0 + n1) if rows else 0
    return n0 + n1 - dropped


def any_image(masks):
    """Erasure on mu_{N/2}: an image point is erased when either fibre point is."""
    out = []
    for m in masks:
        b = 0
        for c in range(2):
            if (m >> c) & 1 or (m >> (c + 2)) & 1:
                b |= 1 << c
        out.append(b)
    return tuple(out)


def supported_basis(masks, pts, k, zs):
    """Basis of sum-code matrices supported on the erasure pattern."""
    N = len(pts)
    M = len(zs)
    nunk = M * k + 2 * N
    eqs = []
    for i, m in enumerate(masks):
        for x in range(N):
            if (m >> x) & 1:
                continue
            row = [Z0] * nunk
            pe = O
            px = pts[x]
            for e in range(k):
                row[i * k + e] = pe
                pe = gmul(pe, px)
            row[M * k + x] = O
            row[M * k + N + x] = zs[i]
            eqs.append(row)
    mats = []
    for v in kernel_basis(eqs, nunk):
        mat = []
        for i in range(M):
            for x in range(N):
                acc = Z0
                pe = O
                px = pts[x]
                for e in range(k):
                    acc = gadd(acc, gmul(v[i * k + e], pe))
                    pe = gmul(pe, px)
                acc = gadd(acc, v[M * k + x])
                acc = gadd(acc, gmul(zs[i], v[M * k + N + x]))
                mat.append(acc)
        mats.append(mat)
    if not mats:
        return []
    A = [row[:] for row in mats]
    m = len(A)
    rnk = 0
    for c in range(M * N):
        piv = next((i for i in range(rnk, m) if not giz(A[i][c])), None)
        if piv is None:
            continue
        A[rnk], A[piv] = A[piv], A[rnk]
        inv = gdiv(O, A[rnk][c])
        A[rnk] = [gmul(x, inv) for x in A[rnk]]
        for i in range(m):
            if i != rnk and not giz(A[i][c]):
                f = A[i][c]
                A[i] = [gsub(a, gmul(f, b)) for a, b in zip(A[i], A[rnk])]
        rnk += 1
    return A[:rnk]


def pin_rank(masks, zs):
    """Rank of the pin conditions on the sum code of the any-erasure projection.

    The value at the kept point of a fibre is zero.  Erasing the section point
    s forces A = s B; erasing the antipode forces A = -s B.
    """
    pins = []
    for row, m in enumerate(masks):
        for c in range(2):
            left = (m >> c) & 1
            right = (m >> (c + 2)) & 1
            s = PTS4[c]
            if left and not right:
                pins.append((row, c, s))
            elif right and not left:
                pins.append((row, c, gsub(Z0, s)))
    basis = supported_basis(any_image(masks), PTS2, 1, zs)
    d = len(basis)
    if not pins or d == 0:
        return 0
    rows = []
    for row, c, mult in pins:
        idx = row * 2 + c
        rr = [Z0] * (2 * d)
        for j, mat in enumerate(basis):
            rr[j] = mat[idx]
            rr[d + j] = gsub(Z0, gmul(mult, mat[idx]))
        rows.append(rr)
    return rank(rows, 2 * d)


def restricted_pin_rank(masks, pts, k, zs):
    """Rank of the pin coordinates on the shortened code.

    A pin is a fibre with one point erased.  The coordinate is the value of
    the word at that erased cell.  The ambient code of the projection is not
    used.
    """
    basis = supported_basis(masks, pts, k, zs)
    if not basis:
        return 0
    N = len(pts)
    half = N // 2
    pins = []
    for row, m in enumerate(masks):
        for c in range(half):
            left = (m >> c) & 1
            right = (m >> (c + half)) & 1
            if left and not right:
                pins.append(row * N + c)
            elif right and not left:
                pins.append(row * N + c + half)
    if not pins:
        return 0
    rows = [[mat[p] for mat in basis] for p in pins]
    return rank(rows, len(basis))


def _cyclotomic_rank():
    """Exact rank over Q(zeta_8) = Q[x]/(x^4+1), for the N=8 census."""
    zero = (Fraction(0), Fraction(0), Fraction(0), Fraction(0))
    one = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))

    def add(u, v):
        return (u[0] + v[0], u[1] + v[1], u[2] + v[2], u[3] + v[3])

    def sub(u, v):
        return (u[0] - v[0], u[1] - v[1], u[2] - v[2], u[3] - v[3])

    def mul(u, v):
        r = [Fraction(0)] * 7
        for i, a in enumerate(u):
            if a == 0:
                continue
            for j, b in enumerate(v):
                if b == 0:
                    continue
                r[i + j] += a * b
        return (r[0] - r[4], r[1] - r[5], r[2] - r[6], r[3])

    def inv(v):
        cols = [mul(v, tuple(Fraction(int(i == k)) for i in range(4))) for k in range(4)]
        A = [[cols[j][i] for j in range(4)] + [one[i]] for i in range(4)]
        for c in range(4):
            piv = next(i for i in range(c, 4) if A[i][c] != 0)
            A[c], A[piv] = A[piv], A[c]
            scale = 1 / A[c][c]
            A[c] = [x * scale for x in A[c]]
            for i in range(4):
                if i != c and A[i][c] != 0:
                    f = A[i][c]
                    A[i] = [a - f * b for a, b in zip(A[i], A[c])]
        return tuple(A[i][4] for i in range(4))

    def is0(u):
        return u[0] == 0 and u[1] == 0 and u[2] == 0 and u[3] == 0

    def rank_of(eqs, n):
        A = [row[:] for row in eqs]
        m = len(A)
        if m == 0:
            return 0
        rnk = 0
        for c in range(n):
            piv = next((i for i in range(rnk, m) if not is0(A[i][c])), None)
            if piv is None:
                continue
            A[rnk], A[piv] = A[piv], A[rnk]
            scale = inv(A[rnk][c])
            A[rnk] = [mul(x, scale) for x in A[rnk]]
            for i in range(m):
                if i != rnk and not is0(A[i][c]):
                    f = A[i][c]
                    A[i] = [sub(a, mul(f, b)) for a, b in zip(A[i], A[rnk])]
            rnk += 1
        return rnk

    zeta = (Fraction(0), Fraction(1), Fraction(0), Fraction(0))
    pts = []
    p = one
    for _ in range(8):
        pts.append(p)
        p = mul(p, zeta)
    return zero, one, mul, rank_of, pts


def fibre_union_agrees(M, N, k, zero, one, mul, rank_of, pts):
    """Every union of fibres of x |-> x^2 has delta_N = 2 delta_{N/2}."""
    half = N // 2
    nfib = half

    def mask_of(bits):
        m = 0
        for c in range(nfib):
            if (bits >> c) & 1:
                m |= (1 << c) | (1 << (c + half))
        return m

    def sol(masks, points, deg, challenges):
        nloc = len(points)
        mloc = len(challenges)
        nunk = mloc * deg + 2 * nloc
        eqs = []
        for i, msk in enumerate(masks):
            for x in range(nloc):
                if (msk >> x) & 1:
                    continue
                row = [zero] * nunk
                pe = one
                px = points[x]
                for e in range(deg):
                    row[i * deg + e] = pe
                    pe = mul(pe, px)
                row[mloc * deg + x] = one
                row[mloc * deg + nloc + x] = challenges[i]
                eqs.append(row)
        return nunk - rank_of(eqs, nunk)

    challenges = []
    for n in range(M):
        challenges.append(tuple(Fraction(n) if j == 0 else Fraction(0) for j in range(len(zero))))
    ker = sol(tuple(0 for _ in range(M)), pts, k, challenges)
    low_pts = [pts[2 * c] for c in range(nfib)]
    ker_low = sol(tuple(0 for _ in range(M)), low_pts, k // 2, challenges)
    bad = 0
    seen = 0
    for bits in itertools.product(range(1 << nfib), repeat=M):
        masks = tuple(mask_of(b) for b in bits)
        image = bits  # bit c of the image is fibre c
        dN = sol(masks, pts, k, challenges) - ker
        dI = sol(image, low_pts, k // 2, challenges) - ker_low
        if dN != dI + dI:
            bad += 1
        seen += 1
    return seen, bad


def mod_four_challenge_census():
    """Direct pin-column identity over F_65537 at N=8, k=2, four challenges.

    Returns (weight<=4 failures, two-row failures, random failures, random positive-rank count).
    """
    import random
    P = 65537

    def inv(a):
        return pow(a % P, P - 2, P)

    def rank_of(rows, n):
        A = [r[:] for r in rows]
        m = len(A)
        rnk = 0
        pivots = []
        if m == 0:
            return 0, A, pivots
        for c in range(n):
            piv = next((i for i in range(rnk, m) if A[i][c] % P), None)
            if piv is None:
                continue
            A[rnk], A[piv] = A[piv], A[rnk]
            invv = inv(A[rnk][c])
            A[rnk] = [(x * invv) % P for x in A[rnk]]
            for i in range(m):
                if i != rnk and A[i][c] % P:
                    f = A[i][c]
                    A[i] = [(a - f * b) % P for a, b in zip(A[i], A[rnk])]
            pivots.append(c)
            rnk += 1
        return rnk, A, pivots

    root = pow(3, (P - 1) // 8, P)
    pts = [pow(root, a, P) for a in range(8)]
    pts4 = [pts[2 * c] for c in range(4)]
    zs = [0, 1, 2, 3]

    def analyze(masks, points, deg):
        Np = len(points)
        nunk = 4 * deg + 2 * Np
        eqs = []
        for i, msk in enumerate(masks):
            for x in range(Np):
                if (msk >> x) & 1:
                    continue
                row = [0] * nunk
                pe = 1
                px = points[x]
                for e in range(deg):
                    row[i * deg + e] = pe
                    pe = (pe * px) % P
                row[4 * deg + x] = 1
                row[4 * deg + Np + x] = zs[i]
                eqs.append(row)
        rnk, A, pivots = rank_of(eqs, nunk)
        prow = {c: i for i, c in enumerate(pivots)}
        pset = set(pivots)
        basis = []
        for free in range(nunk):
            if free in pset:
                continue
            v = [0] * nunk
            v[free] = 1
            for c, i in prow.items():
                v[c] = (-A[i][free]) % P
            basis.append(v)
        mats = []
        for v in basis:
            mat = []
            for i in range(4):
                for x in range(Np):
                    acc = 0
                    pe = 1
                    px = points[x]
                    for e in range(deg):
                        acc = (acc + v[i * deg + e] * pe) % P
                        pe = (pe * px) % P
                    acc = (acc + v[4 * deg + x] + zs[i] * v[4 * deg + Np + x]) % P
                    mat.append(acc)
            mats.append(mat)
        rnk2, B, _ = rank_of(mats, 4 * Np)
        return B[:rnk2]

    low = {}

    def image_delta(im):
        if im not in low:
            low[im] = len(analyze(im, pts4, 1))
        return low[im]

    def ok(masks):
        basis = analyze(masks, pts, 2)
        pins = []
        im = []
        for row, msk in enumerate(masks):
            b = 0
            for c in range(4):
                left = (msk >> c) & 1
                right = (msk >> (c + 4)) & 1
                if left and right:
                    b |= 1 << c
                elif left:
                    pins.append(row * 8 + c)
                elif right:
                    pins.append(row * 8 + c + 4)
            im.append(b)
        rk = 0
        if basis and pins:
            rk = rank_of([[mat[p] for mat in basis] for p in pins], len(basis))[0]
        dI = image_delta(tuple(im))
        return len(basis) == dI + dI + rk, rk

    bad_w = 0
    cells = [(i, x) for i in range(4) for x in range(8)]
    for wt in range(5):
        for chosen in itertools.combinations(cells, wt):
            masks = [0, 0, 0, 0]
            for i, x in chosen:
                masks[i] |= 1 << x
            good, _ = ok(tuple(masks))
            if not good:
                bad_w += 1
    bad_two = 0
    for a, b in itertools.product(range(256), repeat=2):
        good, _ = ok((a, b, 0, 0))
        if not good:
            bad_two += 1
    rng = random.Random(1)
    bad_r = 0
    pos = 0
    for _ in range(20000):
        masks = tuple(rng.randrange(256) for _ in range(4))
        good, rk = ok(masks)
        if rk > 0:
            pos += 1
        if not good:
            bad_r += 1
    return bad_w, bad_two, bad_r, pos


def main():
    zs = [Z(i) for i in range(4)]
    cache2 = {}

    def sectors(masks):
        im = double_image(masks)
        out = []
        for twist in (0, 1):
            key = (im, twist)
            if key not in cache2:
                cache2[key] = h1(im, PTS2, 1, zs, twist)
            out.append(cache2[key])
        return im, out[0], out[1]

    # explicit witness: v = (1, -2, 1, 0), c = x^2 and c = x, row of z = 3 erased at {0, 1, 2}
    v = [Z(1), Z(-2), Z(1), Z(0)]
    c_even = [Z(1), Z(-1), Z(1), Z(-1)]  # x^2
    c_odd = [O, II, Z(-1), gsub(Z0, II)]  # x
    cells = [(i, x) for i in range(4) for x in range(4) if not (i == 3 and x in (0, 1, 2))]
    pos = {c: t for t, c in enumerate(cells)}
    words = []
    for cval in (c_even, c_odd):
        w = [Z0] * len(cells)
        for i in range(4):
            for x in range(4):
                if (i, x) not in pos:
                    continue
                w[pos[(i, x)]] = gmul(v[i], cval[x])
        words.append(w)
    _, eqs = equations((0, 0, 0, 7), PTS4, 2, zs, 0)
    for w in words:
        for row in eqs:
            acc = Z0
            for a, b in zip(row, w):
                acc = gadd(acc, gmul(a, b))
            assert giz(acc)
    stacked = rank(words, len(cells))
    assert stacked == 2

    # one erased cell: dimensions, not a failure
    h_one = h1((0, 0, 0, 1), PTS4, 2, zs, 0)
    im_one, a_one, b_one = sectors((0, 0, 0, 1))
    assert im_one == (0, 0, 0, 0)
    assert (h_one, a_one, b_one) == (3, 2, 2)
    assert equalizer_dim((0, 0, 0, 1), zs) == 3
    assert primal_delta((0, 0, 0, 1), PTS4, 2, zs) == 0

    # the counterexample, and the saturated row it fails to be
    for challenges in (zs, [Z(0), Z(1), Z(2), Z(5)]):
        h = h1((0, 0, 0, 7), PTS4, 2, challenges, 0)
        im, a, b = (double_image((0, 0, 0, 7)),
                    h1(double_image((0, 0, 0, 7)), PTS2, 1, challenges, 0),
                    h1(double_image((0, 0, 0, 7)), PTS2, 1, challenges, 1))
        assert im == (0, 0, 0, 1)
        assert (h, a, b) == (2, 1, 1)
        assert equalizer_dim((0, 0, 0, 7), challenges) == 2
        assert primal_delta((0, 0, 0, 7), PTS4, 2, challenges) == 1
        assert primal_delta(im, PTS2, 1, challenges) == 0
        assert restricted_pin_rank((0, 0, 0, 7), PTS4, 2, challenges) == 1

    h_sat = h1((0, 0, 0, 15), PTS4, 2, zs, 0)
    im_sat, a_sat, b_sat = sectors((0, 0, 0, 15))
    assert im_sat == (0, 0, 0, 3)
    assert (h_sat, a_sat, b_sat) == (2, 1, 1)
    assert primal_delta((0, 0, 0, 15), PTS4, 2, zs) == 2
    assert primal_delta(im_sat, PTS2, 1, zs) == 1
    assert equalizer_dim((0, 0, 0, 15), zs) == 2

    # pin-rank identity on the three patterns above, then the smallest disagreement
    assert pin_rank((0, 0, 0, 1), zs) == 0
    assert primal_delta(double_image((0, 0, 0, 1)), PTS2, 1, zs) == 0
    assert pin_rank((0, 0, 0, 7), zs) == 1
    assert pin_rank((0, 0, 0, 15), zs) == 0

    zs3 = [Z(0), Z(1), Z(2)]
    witness = (0, 0, 3)
    assert double_image(witness) == (0, 0, 0)
    assert any_image(witness) == (0, 0, 3)
    assert h1(witness, PTS4, 2, zs3, 0) == 0
    assert primal_delta(witness, PTS4, 2, zs3) == 0
    # empty image: the shortened dual is the whole dual, dimension D' = 1, and delta = 0
    assert h1((0, 0, 0), PTS2, 1, zs3, 0) == 1
    assert h1((0, 0, 0), PTS2, 1, zs3, 1) == 1
    assert primal_delta((0, 0, 0), PTS2, 1, zs3) == 0
    basis = supported_basis(any_image(witness), PTS2, 1, zs3)
    assert len(basis) == 1
    assert all(giz(basis[0][t]) for t in range(4))
    assert basis[0][4] == O and basis[0][5] == O
    forms = []
    for c, s in ((0, O), (1, II)):
        val = basis[0][4 + c]
        forms.append([val, gsub(Z0, gmul(s, val))])
    assert forms == [[O, Z(-1)], [O, gsub(Z0, II)]]
    assert rank(forms, 2) == 2
    assert pin_rank(witness, zs3) == 2

    def identity_holds(masks, challenges):
        dN = primal_delta(masks, PTS4, 2, challenges)
        dI = primal_delta(double_image(masks), PTS2, 1, challenges)
        return dN == dI + dI + pin_rank(masks, challenges)

    for masks2 in itertools.product(range(16), repeat=2):
        assert identity_holds(masks2, [Z(0), Z(1)])
    first = None
    for masks3 in itertools.product(range(16), repeat=3):
        if sum(m.bit_count() for m in masks3) > 2:
            continue
        if not identity_holds(masks3, zs3):
            first = masks3
            break
    assert first == (0, 0, 3)

    # every pattern with at most three erased cells
    heavy = {7, 11, 13, 14}  # the four three-point subsets of mu_4
    hits = []
    seen = 0
    gaps = []
    small_fail = 0
    for masks in itertools.product(range(16), repeat=4):
        weight = sum(m.bit_count() for m in masks)
        if weight > 3:
            continue
        seen += 1
        h = h1(masks, PTS4, 2, zs, 0)
        im, a, b = sectors(masks)
        assert h <= a + b
        if h < a + b:
            gaps.append(weight)
        delta = weight - 4 + h
        e2 = sum(m.bit_count() for m in im)
        d0 = e2 - 2 + a
        d1 = e2 - 2 + b
        assert delta >= 0 and d0 >= 0 and d1 >= 0
        deficit = 0
        for x in range(4):
            cov = sum(1 for m in masks if ((m >> x) & 1) == 0)
            deficit += max(0, 2 - cov)
        nontriv = delta - deficit
        assert nontriv >= 0
        if weight <= 2 and nontriv > 0:
            small_fail += 1
        if nontriv > 0 and d0 == 0 and d1 == 0:
            assert deficit == 0 and delta == 1 and h == 2 and a == 1 and b == 1
            assert tuple(sorted(m.bit_count() for m in masks)) == (0, 0, 0, 3)
            assert sum(1 for m in masks if m in heavy) == 1
            assert primal_delta(masks, PTS4, 2, zs) == 1
            assert primal_delta(im, PTS2, 1, zs) == 0
            hits.append(masks)

    assert seen == 697
    assert small_fail == 0
    assert len(hits) == 16
    assert min(gaps) == 1
    print("16 three-point rows, delta 1, both image sectors delta 0")
    print("one cell: h^1 3 against 2 + 2; saturated row: delta 2 = 1 + 1")
    print("pin identity fails at (0, 0, 3): delta 0 against 0 + 0 + rank 2")

    # corrected rank: pin coordinates on the shortened code
    basis7 = supported_basis((0, 0, 0, 7), PTS4, 2, zs)
    assert len(basis7) == 1
    assert basis7[0][12:16] == [O, gadd(O, II), II, Z0]
    assert restricted_pin_rank((0, 0, 0, 7), PTS4, 2, zs) == 1
    assert restricted_pin_rank((0, 0, 0, 15), PTS4, 2, zs) == 0
    assert restricted_pin_rank((0, 0, 0, 1), PTS4, 2, zs) == 0
    assert restricted_pin_rank(witness, PTS4, 2, zs3) == 0
    assert (0, 0, 0) == (
        primal_delta(witness, PTS4, 2, zs3),
        primal_delta((0, 0, 0), PTS2, 1, zs3),
        restricted_pin_rank(witness, PTS4, 2, zs3),
    )

    def pin_rank_of(basis, masks):
        if not basis:
            return 0
        pins = []
        for row, m in enumerate(masks):
            for c in range(2):
                left = (m >> c) & 1
                right = (m >> (c + 2)) & 1
                if left and not right:
                    pins.append(row * 4 + c)
                elif right and not left:
                    pins.append(row * 4 + c + 2)
        if not pins:
            return 0
        rows = [[mat[p] for mat in basis] for p in pins]
        return rank(rows, len(basis))

    image_dim = {}
    n3 = 0
    for masks3 in itertools.product(range(16), repeat=3):
        basis = supported_basis(masks3, PTS4, 2, zs3)
        im = double_image(masks3)
        if im not in image_dim:
            image_dim[im] = len(supported_basis(im, PTS2, 1, zs3))
        dI = image_dim[im]
        rk = pin_rank_of(basis, masks3)
        assert len(basis) == dI + dI + rk
        n3 += 1
    assert n3 == 4096

    # four challenges: every union of fibres, which is every pattern after
    # the reduction of section 6 of the note
    fibre_masks = (0, 5, 10, 15)
    n4 = 0
    for masks4 in itertools.product(fibre_masks, repeat=4):
        im4 = double_image(masks4)
        dN = primal_delta(masks4, PTS4, 2, zs)
        dI = primal_delta(im4, PTS2, 1, zs)
        assert dN == dI + dI
        assert restricted_pin_rank(masks4, PTS4, 2, zs) == 0
        n4 += 1
    assert n4 == 256

    zero8, one8, mul8, rank8, pts8 = _cyclotomic_rank()
    for m8 in (2, 3):
        seen8, bad8 = fibre_union_agrees(m8, 8, 2, zero8, one8, mul8, rank8, pts8)
        assert bad8 == 0
        assert seen8 == (1 << 4) ** m8

    # N=8, four challenges: patterns that are not unions of fibres
    ch8 = [tuple(Fraction(n) if j == 0 else Fraction(0) for j in range(4)) for n in range(4)]
    def sol8(ms, points, deg):
        nloc = len(points)
        nunk = 4 * deg + 2 * nloc
        eqs = []
        for i, msk in enumerate(ms):
            for x in range(nloc):
                if (msk >> x) & 1:
                    continue
                row = [zero8] * nunk
                pe = one8
                px = points[x]
                for e in range(deg):
                    row[i * deg + e] = pe
                    pe = mul8(pe, px)
                row[4 * deg + x] = one8
                row[4 * deg + nloc + x] = ch8[i]
                eqs.append(row)
        return nunk - rank8(eqs, nunk)
    ker8 = sol8((0, 0, 0, 0), pts8, 2)
    low8 = [pts8[2 * c] for c in range(4)]
    ker8l = sol8((0, 0, 0, 0), low8, 1)

    def triple8(masks):
        dN = sol8(masks, pts8, 2) - ker8
        im = []
        full = []
        for msk in masks:
            b = 0
            f = 0
            for c in range(4):
                left = (msk >> c) & 1
                right = (msk >> (c + 4)) & 1
                if left and right:
                    b |= 1 << c
                    f |= (1 << c) | (1 << (c + 4))
            im.append(b)
            full.append(f)
        dI = sol8(tuple(im), low8, 1) - ker8l
        dF = sol8(tuple(full), pts8, 2) - ker8
        return dN, dI, dN - dF

    # seven exponents of one row: one pin, three full fibres. Not a union of fibres.
    assert triple8((0, 0, 0, 127)) == (1, 0, 1)
    # saturated row, a union of fibres, kept as a check of the same routine
    assert triple8((0, 0, 0, 255)) == (2, 1, 0)
    # saturated row plus that pin row
    assert triple8((255, 127, 0, 0)) == (3, 1, 1)

    bad_w, bad_two, bad_r, pos = mod_four_challenge_census()
    assert (bad_w, bad_two, bad_r, pos) == (0, 0, 0, 19276)

    print("restricted pin rank: (0, 0, 0), (1, 0, 1), (2, 1, 0)")
    print("PASS")


if __name__ == "__main__":
    main()
