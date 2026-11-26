"""Equality case and transfers for the degree-d locator theorem.

Companion to notes/LOCATOR_EQUALITY_AND_TRANSFERS_20261125.md.
Runtime about 7 minutes. The scalar census of u + u^{-1} + 1 through
mu_{2^24} is about three minutes, on top of the mirror-line census
through C(29, 14) and C(61, 6). The trace-line checks add under a second.

Claims checked here:
[P]/[T] Every nonzero polynomial of total degree <= 2 in (e1, e2) whose zero set on the
    2-subsets has size C(n, 2) - C(n - 2, 2) is a two-star: the subsets that meet a fixed
    pair of points. Checked for all such polynomials at (n, p) = (5, 11), (6, 7) and (7, 11),
    and for all of them over F_8 at n = 5.
[T] The value (bound - 1) occurs at (5, 2) and does not occur at (6, 2) or (7, 2).
[T] The evaluation map of degree <= 2 on pairs has kernel dimension 3 at n = 3 and
    kernel dimension 0 for n = 4, 5, 6 (the radical threshold n >= q + d).
[T] A Hankel 2 x 2 minor of two shifted sequences, on the 2-subsets of a 6-set in F_7,
    attains the two-star (sequences (1, 2, 5, 5) and (0, 1, 2, 5)) and the full set
    (proportional sequences). No size strictly between the two-star and the full set occurs.
[P] On mu_n with 2n invertible, the sum over s != alpha of 1/(alpha - s) equals (n - 1)/(2 alpha).
    Moving one foot multiplies the meeting ratio by (alpha - s)/(beta - s).
[T] In F_65537 the cross-factor products are injective on a generic 8-set (20 of 20) and
    smaller on the smooth domain: 12 of 20 on mu_8, 565 of 3003 on mu_16 at length 6,
    60014 of 593775 on mu_32 at length 6, for the chord from 1 to the smallest primitive
    root. At lengths 8 and 10 on mu_32 that chord fills F^x, 65536 values.
[P] The Möbius transformations preserving mu_n are the dihedral group of order 2n.
    Checked exhaustively for n = 4, 8 and 16. The stabilizer of a chord has order 2,
    or 4 if the poles are antipodal, and acts by lambda |-> c^q / lambda.
[T] Length-6 images on mu_16 are (565, 914, 565, 654, 565, 914, 565, 242). On mu_32
    they run from 23300 to 62188, and every chord has cross factors generating F^x.
    Symmetry-related colliding pairs are 6 against 17245 on the adjacent chord of mu_16,
    and 1556 against 39357 on the antipodal chord.
[P] With M invertible, the character matrix of a fibre satisfies C* C = M I, so every function
    on the fibre, including a point mass and a full fibre, is its M Fourier coordinates.
    A constant excites only frequency 0; a point mass excites every frequency.
    At a* = 8193 the hit vector is (2,1,...,1) for M = 8192 and (3,2,...,2) for M = 4096.
[P] The scalar prime has v_2(r - 1) = 32, so X^N - 1 splits into distinct linear factors over F_r.
    At a* = 8193 the hit vector is mirror-symmetric and the extra row is on residue 0.
    The unread quotient spaces have dimensions 126 and 127. The budget admits 2^126 and excludes 2^127.
[T] The odd geometric sum is h, -h, or 0. The Planck gate r^{1/32} lies between 249 and 250, and the
    sub-Planck gate r^{1/64} lies between 15 and 16.
[P] A two-moment condition on mu_n has no solution with exterior support of size 1 or 2, and a secant
    contributes exactly its two feet. Unions of orbits of z |-> ab/z lie on one line; a third moment
    rejects those functions. The four weights at zeta^3, zeta^4, zeta^{n/2-1}, zeta^{-1} multiply to zeta^2.
[T] Mirror-line tables in F_65537, the F_17 three-pole maxima (2, 3, 4, 0), (2, 3, 4, 0),
    (2, 3, 5, 0), (2, 3, 1, 0), the F_65537 collinear maxima (3, 4, 5, 1), orbit-union collisions,
    and C(126, 63) * 2^132 < r < C(126, 63) * 2^133.
[P] At M = 2^14 the window hits 8193 packets once and misses 8191. The Planck unread
    dimensions are 126 and 127, and 128 - 2 = 256/2 - 2. The sub-Planck gate is the square
    root of the Planck gate: 15^2 < 249 and 16^2 > 250, with 2^6 <= 126 < 2^7.
[P] T^n - 1 is separable for n invertible. Functions on mu_n are the M Fourier coordinates
    on the quotient. Subgroups of mu_{2^v} are the kernels of x |-> x^{2^j}. The power sum
    of a coset alpha H is |H| alpha^k when |H| divides k, and 0 otherwise. The square
    Vandermonde on a support has full rank.
[T] 2^124 <= C(128, 64) < 2^125 and C(128, 64) * 2^128 < r. The two-star
    C(256, 126) - C(254, 126) lies strictly between 2^251 and 2^252 and over the budget.
[P] x^s Lambda = A + x^M B with B monic of degree s - 1, and
    x^s Lambda - (A + beta B) = (x^M - beta) B. A root of Lambda lies on the output
    iff B vanishes there or the root's M-th power equals beta.
[P] A pure kernel reproduces at its own fibre for every shift, and the shift is
    transverse iff s is odd. An antipodal omission, s odd, splits as the kept fibre
    plus the mirror alpha^2/delta. An antipodal omission, s even, reproduces and
    is not transverse.
[T] On mu_8, mu_16 at folds 4 and 8, every transverse shift has at most one beta
    whose output splits, and every split output meets the input. The transverse
    splits are odd pure kernels, odd antipodal mirrors, and one even mirror family.
    Odd antipodal slots have exactly one split beta. The mirror quadric for a
    non-antipodal pair is empty on these horizons and nonempty on mu_128.
[T] In the scalar field every vanishing sum of 4 or of 8 elements of mu_64 is a
    union of antipodal pairs. In F_65537 the element 2 has order 32, so that model
    field has the relation 1 + 1 + (-2) = 0.
[P] For the shift by one place, the singleton cofactor is a scalar times
    T(u) = sum_{k<M-1} u^k - sum_{j=1}^{M/2-1} b^j u^{M-1-2j}, with
    S = -(u-1)(u^2-b) T, and T has no root on u^M = 1 when b^{M/2} != 1.
    The halves satisfy T(u)T(-u) = E(y)^2 - y O(y)^2.
[P] For M = 4 the folded signatures of u + u^{-1} + 1 - b are the thirteen
    shapes below. Square-mass 2, the monomials ±2 and 4, and the coefficient-3
    shapes do not vanish in the scalar field. Square-mass 4 and 6 lie under the
    sub-Planck gate, so they do not vanish on mu_256.
[T] In the scalar field, u + u^{-1} + 1 lies in mu_{2^32} for u in mu_{2^24}
    only at the two elements of order 4 and at u = -1. The loop takes about
    three minutes. The same count holds for the sum of two roots equal to 2
    on mu_{2^20}: only 1 + 1.
[P] For M = 2^a, a >= 2, the centered cofactor is P(u) - b^{M/4} Q(b/u^2),
    with P and Q the reciprocal kernels of lengths M-1 and M/2-1. On a
    2-Sylow in characteristic not dividing M-1, a root is that ratio.
[P] Over C, conjugation forces b^{M/2} = 1. Checked in Z[zeta] at conductors
    16, 64 and 256: the only vanishing coefficient vectors lie on that fibre,
    and the counts are 3, 21 and 105 at M = 4, 8 and 16.
[T] F_65537 has 65533 roots of b = u + u^{-1} + 1 with b^2 != 1. At M = 8 the
    pair (2, 57656) is a root with b^4 != 1. The same exponents have
    square-mass 4 and 10 in Z[zeta_{2^16}].
[P] For odd s = 2p+1 the singleton cofactor is delta^{M+s-2} W, with
    W = H - b^p G + R. The fibre identity is W = b^p W_1 - (b^{M/2}-1) R.
    The inversion discrepancy of the correction is divisible by b^{M/2}-1,
    and on 2-power torsion the cofactor of that factor is a unit, so every
    complex zero lies on b^{M/2} = 1. Along b = u^2 the half-basis coefficient
    of u is -1.
[T] At the conductors checked for T, every odd shift has the same integral
    zero counts, 3, 21 and 105, and the off-fibre count is 0.
[P] phi_{k+1} = phi_k^2 - 2 unfolds to
    phi_v(Y) - 2 = (Y-3)(Y+1)(Y-1)^2 * prod_{j=1}^{v-2} phi_j(Y)^2.
    The gcd with Y^{2^v}-1 over Q is Y^2-1. For u of order exactly 2^t the
    factor phi_{t-2}(u+u^{-1}+1) vanishes identically.
[P] (u^2+u+1)^2 - u^2 = (u^2+1)(u+1)^2, so in characteristic not 2 the ratio
    equals ±1 exactly at u = -1 and at u^2 = -1. The derivative
    (u^2-1)/u^2 vanishes on the 2-power torsion only at those poles.
    (u^2+u+1)(u^2-u+1) = u^4+u^2+1. The trace polynomial satisfies
    Q_2(Y) = Y and Q_v(Y) = Q_{v-1}(Y^2-2), with Norm(1+2cos(2π/2^v)) = -1
    for v >= 3, and X^{deg} Q_v(X+X^{-1}) = X^{2^{v-1}} + 1.
[T] In the scalar field both images of 1+√2 lie outside the 2-Sylow, the
    product of u+u^{-1}+1 over pairs of exact order 2^v equals -1 through
    conductor 2^16, and r ≡ 1+2^32 (mod 2^33). The fold-unit checks add a
    few seconds.
[P] syn(u)^N = (1-u^3)^N / (1-u)^N, (1-u)^N (1+u)^N = (1-u^2)^N, and
    (1-u^{-1})^N = (1-u)^N. The monic polynomial with roots 1+zeta+zeta^2
    over primitive 2^k-th roots is Psi(X-1), Psi(Z) = Z^{2M} + U_M(Z) + 1,
    M = 2^{k-2}. For s >= 2 the gcd of (Y^2+Y+1)^{2^s}-1 and Y^{2^s}-1
    is (Y+1)(Y^2+1), and a prime q ≡ 1 mod 2^s divides the cofactor
    resultant exactly when the Sylow has an exotic solution. The product
    of 1+g over the N-th roots other than -1 equals N.
[T] The cofactor resultants R_2 through R_5 match the factorisations in
    section 21, R_6 is negative and has 2295 bits, the even doubling
    equation on Z/16Z has four free values, F_65537 has the exotic
    witness u = 3, and the forty Phi_12 primes below 2^50 have no exotic
    solution. These checks add under a minute.
[P] The norm of 1+zeta+zeta^2-zeta^t under zeta |-> -zeta is
    1+w+w^2-2w^s-2w^{s+1}+w^{2s} or 1+w+w^2+2w^{s+1}-w^{2s+1},
    w=zeta^2. For degree m >= 8 its square-mass is at most 26, and at
    most 12 off four residues. Those four are w^2+3w+4, 4w^2+3w+1 and
    two quartics. Discriminant -63 is not a square in the scalar field,
    and neither quartic has a root in the scalar 2-Sylow. Square-mass 12
    lies under r^{2/128} and over r^{2/256}.
[T] On groups of order 128, 256 and 512 the second fold has primitive
    square-mass at most 258, with two residues at 258 and four under 16.
    The third fold has six residues under 249 and maximum 66498.
    The self-energy of the neutral charge on the 128-cycle is 5461/512.
    These checks add under a second.
The prize is not proved.
"""
import itertools
from math import comb


def C(n, k):
    if n < 0 or k < 0 or k > n:
        return 0
    return comb(n, k)


def two_star_pair(zset, n):
    zset = set(zset)
    for a, b in itertools.combinations(range(n), 2):
        pred = {P for P in itertools.combinations(range(n), 2) if a in P or b in P}
        if pred == zset:
            return (a, b)
    return None


def scan_prime(n, p):
    subsets = list(itertools.combinations(range(n), 2))
    bound = C(n, 2) - C(n - 2, 2)
    attain = 0
    bound_minus = 0
    for coeffs in itertools.product(range(p), repeat=6):
        if all(x == 0 for x in coeffs):
            continue
        c0, c1, c2, c3, c4, c5 = coeffs
        zeros = []
        for a, b in subsets:
            e1 = (a + b) % p
            e2 = (a * b) % p
            val = (c0 + c1 * e1 + c2 * e2 + c3 * e1 * e1 + c4 * e1 * e2 + c5 * e2 * e2) % p
            if val == 0:
                zeros.append((a, b))
        if len(zeros) == bound:
            attain += 1
            assert two_star_pair(zeros, n) is not None, (n, p, coeffs)
        elif len(zeros) == bound - 1:
            bound_minus += 1
        elif len(zeros) > bound:
            raise AssertionError((n, p, len(zeros), bound))
    return attain, bound_minus, bound


def gf8_mul(a, b):
    p = 0
    while b:
        if b & 1:
            p ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 0b1011  # x^3 + x + 1
    return p


def scan_gf8(n=5):
    # ground set: n distinct elements of F_8
    Y = list(range(n))
    subsets = list(itertools.combinations(Y, 2))
    bound = C(n, 2) - C(n - 2, 2)
    attain = 0
    for coeffs in itertools.product(range(8), repeat=6):
        if all(x == 0 for x in coeffs):
            continue
        c0, c1, c2, c3, c4, c5 = coeffs
        zeros = []
        for a, b in subsets:
            e1 = a ^ b
            e2 = gf8_mul(a, b)
            val = c0
            val ^= gf8_mul(c1, e1)
            val ^= gf8_mul(c2, e2)
            val ^= gf8_mul(c3, gf8_mul(e1, e1))
            val ^= gf8_mul(c4, gf8_mul(e1, e2))
            val ^= gf8_mul(c5, gf8_mul(e2, e2))
            if val == 0:
                zeros.append((a, b))
        if len(zeros) > bound:
            raise AssertionError(len(zeros))
        if len(zeros) == bound:
            attain += 1
            assert two_star_pair(zeros, n) is not None
    assert attain > 0
    return attain, bound


def eval_rank(n, p):
    mons = [(i, j) for i in range(3) for j in range(3) if i + j <= 2]
    rows = []
    for a, b in itertools.combinations(range(n), 2):
        e1 = (a + b) % p
        e2 = (a * b) % p
        rows.append([pow(e1, i, p) * pow(e2, j, p) % p for (i, j) in mons])
    A = [r[:] for r in rows]
    m = len(mons)
    rank = 0
    row = 0
    for col in range(m):
        piv = next((i for i in range(row, len(A)) if A[i][col] % p), None)
        if piv is None:
            continue
        A[row], A[piv] = A[piv], A[row]
        inv = pow(A[row][col], p - 2, p)
        A[row] = [(x * inv) % p for x in A[row]]
        for i in range(len(A)):
            if i != row and A[i][col] % p:
                f = A[i][col]
                A[i] = [(A[i][j] - f * A[row][j]) % p for j in range(m)]
        rank += 1
        row += 1
    return rank, m - rank, m


def hankel_sizes(n, q, p):
    subsets = list(itertools.combinations(range(n), q))
    es = []
    for P in subsets:
        poly = [1]
        for y in P:
            nxt = [0] * (len(poly) + 1)
            for i, a in enumerate(poly):
                nxt[i] = (nxt[i] + a) % p
                nxt[i + 1] = (nxt[i + 1] + a * y) % p
            poly = nxt
        es.append(poly)
    L = q + 2
    raw = list(itertools.product(range(p), repeat=L))
    cus = []
    for cu in raw:
        if all(x == 0 for x in cu):
            continue
        i = next(j for j, x in enumerate(cu) if x)
        inv = pow(cu[i], p - 2, p)
        cus.append(tuple((x * inv) % p for x in cu))
    cus = list(set(cus))
    sizes = set()
    bound = C(n, q) - C(n - 2, q)
    full = C(n, q)

    def lin(c, shift, poly):
        s = 0
        for k in range(q + 1):
            s = (s + c[k + shift] * poly[k]) % p
        return s

    for cu in cus:
        for cv in raw:
            if all(x == 0 for x in cv):
                continue
            z = 0
            for poly in es:
                g = (lin(cu, 0, poly) * lin(cv, 1, poly) - lin(cu, 1, poly) * lin(cv, 0, poly)) % p
                if g == 0:
                    z += 1
            sizes.add(z)
    return sizes, bound, full


def explicit_hankel(n, p, cu, cv):
    q = 2
    zeros = []
    for a, b in itertools.combinations(range(n), q):
        poly = [1]
        for y in (a, b):
            nxt = [0] * (len(poly) + 1)
            for i, t in enumerate(poly):
                nxt[i] = (nxt[i] + t) % p
                nxt[i + 1] = (nxt[i + 1] + t * y) % p
            poly = nxt

        def lin(c, shift):
            return sum(c[k + shift] * poly[k] for k in range(q + 1)) % p

        if (lin(cu, 0) * lin(cv, 1) - lin(cu, 1) * lin(cv, 0)) % p == 0:
            zeros.append((a, b))
    return zeros


def mu(n, p):
    zeta = None
    for a in range(2, p):
        if pow(a, n, p) == 1 and pow(a, n // 2, p) != 1:
            zeta = a
            break
    assert zeta is not None
    Y = [pow(zeta, i, p) for i in range(n)]
    assert len(set(Y)) == n
    return Y


def product_image(Y, q, p, alpha, beta):
    vals = {}
    total = 0
    for S in itertools.combinations(Y, q):
        if alpha in S or beta in S:
            continue
        qa = 1
        qb = 1
        for y in S:
            qa = (qa * (alpha - y)) % p
            qb = (qb * (beta - y)) % p
        total += 1
        r = (qa * pow(qb, p - 2, p)) % p
        vals[r] = vals.get(r, 0) + 1
    return len(vals), total, max(vals.values())


def meeting_derivative():
    p = 65537
    # Residue sum, for several smooth domains. 2n is invertible in this field.
    for n in (8, 16, 32):
        Y = mu(n, p)
        alpha = Y[0]
        got = sum(pow((alpha - y) % p, p - 2, p) for y in Y if y != alpha) % p
        expect = ((n - 1) * pow((2 * alpha) % p, p - 2, p)) % p
        assert got == expect, (n, got, expect)
    # The factored derivative: extending U by s multiplies the ratio by (alpha - s)/(beta - s),
    # and that factor equals the exponential of the 1-form 1/(s-alpha) - 1/(s-beta).
    Y = mu(16, p)
    alpha, beta = Y[0], Y[3]
    feet = [y for y in Y if y not in (alpha, beta)]
    for q in (1, 2, 3):
        for U in itertools.combinations(feet, q):
            qa = qb = 1
            for y in U:
                qa = (qa * (alpha - y)) % p
                qb = (qb * (beta - y)) % p
            for s in feet:
                if s in U:
                    continue
                extended = (qa * (alpha - s) * pow(qb * (beta - s) % p, p - 2, p)) % p
                factor = ((alpha - s) * pow((beta - s) % p, p - 2, p)) % p
                base = (qa * pow(qb, p - 2, p)) % p if qb else 0
                assert extended == (base * factor) % p
    s = feet[0]
    form = (pow((s - alpha) % p, p - 2, p) - pow((s - beta) % p, p - 2, p)) % p
    mobius = ((alpha - beta) * pow(((alpha - s) * (beta - s)) % p, p - 2, p)) % p
    assert form == mobius
    # A plane through exactly one pole meets the secant at that pole.
    for S in itertools.combinations(Y, 4):
        qa = qb = 1
        for y in S:
            qa = (qa * (alpha - y)) % p
            qb = (qb * (beta - y)) % p
        if alpha in S and beta not in S:
            assert qa == 0 and qb != 0
        elif beta in S and alpha not in S:
            assert qb == 0 and qa != 0
        elif alpha in S and beta in S:
            assert qa == 0 and qb == 0
    # Generic versus smooth images.
    generic = list(range(3, 11))
    g_im, g_tot, _g_mx = product_image(generic, 3, p, generic[0], generic[1])
    assert (g_im, g_tot) == (20, 20)
    Y8 = mu(8, p)
    s_im, s_tot, _s_mx = product_image(Y8, 3, p, Y8[0], Y8[1])
    assert (s_im, s_tot) == (12, 20)
    Y16 = mu(16, p)
    im16, tot16, mx16 = product_image(Y16, 6, p, Y16[0], Y16[1])
    assert (im16, tot16, mx16) == (565, 3003, 47), (im16, tot16, mx16)
    Y32 = mu(32, p)
    im6, tot6, _mx6 = product_image(Y32, 6, p, Y32[0], Y32[1])
    assert (im6, tot6) == (60014, 593775), (im6, tot6)
    im8, tot8, _mx8 = product_image(Y32, 8, p, Y32[0], Y32[1])
    assert (im8, tot8) == (65536, 5852925), (im8, tot8)
    im10, tot10, _mx10 = product_image(Y32, 10, p, Y32[0], Y32[1])
    assert (im10, tot10) == (65536, 30045015), (im10, tot10)
    return im6, im8, im10


def _dlog(target, p):
    base = 3
    exp = 0
    for b in range(16):
        half = (p - 1) // (1 << (b + 1))
        if pow(target, half, p) != pow(base, (exp * half) % (p - 1), p):
            exp += 1 << b
    assert pow(base, exp, p) == target
    return exp


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def ambient_automorphisms(n, p):
    """Möbius transformations preserving mu_n, found from every 3-point frame."""
    Y = mu(n, p)
    Yset = set(Y)
    found = set()
    for im in itertools.permutations(Y, 3):
        A = []
        for s, t in zip(Y[:3], im):
            A.append([s % p, 1, (-t * s) % p, (-t) % p])
        rank = 0
        pivots = []
        for col in range(4):
            piv = next((i for i in range(rank, 3) if A[i][col] % p != 0), None)
            if piv is None:
                continue
            A[rank], A[piv] = A[piv], A[rank]
            inv = pow(A[rank][col], p - 2, p)
            A[rank] = [(x * inv) % p for x in A[rank]]
            for i in range(3):
                if i != rank and A[i][col] % p != 0:
                    fac = A[i][col]
                    A[i] = [(A[i][j] - fac * A[rank][j]) % p for j in range(4)]
            pivots.append(col)
            rank += 1
        free = [j for j in range(4) if j not in pivots]
        if len(free) != 1:
            continue
        sol = [0, 0, 0, 0]
        sol[free[0]] = 1
        for i, col in enumerate(pivots):
            sol[col] = (-A[i][free[0]]) % p
        a, b, c, d = sol
        if (a * d - b * c) % p == 0:
            continue
        perm = []
        ok = True
        for y in Y:
            den = (c * y + d) % p
            if den == 0:
                ok = False
                break
            perm.append((a * y + b) * pow(den, p - 2, p) % p)
        if ok and set(perm) == Yset:
            found.add(tuple(perm))
    zeta = Y[1]
    predicted = set()
    for k in range(n):
        zk = pow(zeta, k, p)
        predicted.add(tuple((zk * y) % p for y in Y))
        predicted.add(tuple((zk * pow(y, p - 2, p)) % p for y in Y))
    assert found == predicted
    assert len(found) == 2 * n
    return Y, zeta


def chord_coincidence(n, q, p):
    Y = mu(n, p)
    zeta = Y[1]
    images = []
    reports = []
    for k in range(1, n // 2 + 1):
        alpha, beta = Y[0], Y[k]
        feet = [y for y in Y if y not in (alpha, beta)]
        f = {y: ((y - alpha) * pow((y - beta) % p, p - 2, p)) % p for y in feet}
        assert len(set(f.values())) == n - 2
        c = (alpha * pow(beta, p - 2, p)) % p
        for y in feet:
            gy = (alpha * beta * pow(y, p - 2, p)) % p
            assert (f[gy] * f[y]) % p == c
        groups = {}
        for S in itertools.combinations(feet, q):
            r = 1
            for y in S:
                r = r * f[y] % p
            groups.setdefault(r, []).append(frozenset(S))
        image = set(groups)
        cq = pow(c, q, p)
        assert image == {(cq * pow(r, p - 2, p)) % p for r in image}
        syms = []
        for kk in range(n):
            zk = pow(zeta, kk, p)
            for kind in (0, 1):
                if kind == 0:
                    perm = tuple((zk * y) % p for y in feet)
                else:
                    perm = tuple((zk * pow(y, p - 2, p)) % p for y in feet)
                images_of_poles = {
                    (zk * alpha) % p if kind == 0 else (zk * pow(alpha, p - 2, p)) % p,
                    (zk * beta) % p if kind == 0 else (zk * pow(beta, p - 2, p)) % p,
                }
                moved = {
                    (zk * y) % p if kind == 0 else (zk * pow(y, p - 2, p)) % p for y in feet
                }
                if images_of_poles == {alpha, beta} and moved == set(feet):
                    syms.append(perm)
        assert len(set(syms)) == (4 if beta == (-alpha) % p else 2)
        sym_pairs = extra = 0
        min_diff = None
        for grp in groups.values():
            for i in range(len(grp)):
                for j in range(i + 1, len(grp)):
                    A, B = grp[i], grp[j]
                    diff = len(A ^ B)
                    min_diff = diff if min_diff is None else min(min_diff, diff)
                    related = False
                    for perm in syms:
                        mp = {feet[t]: perm[t] for t in range(len(feet))}
                        if frozenset(mp[y] for y in A) == B:
                            related = True
                            break
                    if related:
                        sym_pairs += 1
                    else:
                        extra += 1
        assert min_diff is None or min_diff >= 4
        g = 0
        for val in f.values():
            g = _gcd(g, _dlog(val, p))
        images.append(len(groups))
        reports.append((len(groups), max(map(len, groups.values())), sym_pairs, extra, g, len(set(syms))))
    return images, reports


def symmetry_and_coincidence():
    p = 65537
    ambient_automorphisms(4, p)
    ambient_automorphisms(8, p)
    ambient_automorphisms(16, p)
    im16, rep16 = chord_coincidence(16, 6, p)
    assert im16 == [565, 914, 565, 654, 565, 914, 565, 242], im16
    assert rep16[0] == (565, 47, 6, 17245, 1, 2), rep16[0]
    assert rep16[7] == (242, 71, 1556, 39357, 2, 4), rep16[7]
    assert all(row[4] == (1 if k % 2 else 2) for k, row in enumerate(rep16, start=1))
    im8, rep8 = chord_coincidence(8, 3, p)
    assert im8 == [12, 18, 12, 10], im8
    assert rep8[0][2:] == (0, 10, 4, 2), rep8[0]
    assert rep8[3][2:] == (2, 14, 8, 4), rep8[3]
    Y = mu(32, p)
    images32 = []
    gcds = []
    for k in range(1, 17):
        alpha, beta = Y[0], Y[k]
        feet = [y for y in Y if y not in (alpha, beta)]
        im, total, _mx = product_image(Y, 6, p, alpha, beta)
        assert total == 593775
        images32.append(im)
        g = 0
        for y in feet:
            val = ((y - alpha) * pow((y - beta) % p, p - 2, p)) % p
            g = _gcd(g, _dlog(val, p))
        gcds.append(g)
    assert images32 == [
        60014, 62188, 57270, 59134, 58201, 60886, 55292, 55200,
        54850, 58066, 55474, 61878, 57662, 61274, 56129, 23300,
    ], images32
    assert gcds == [1] * 16
    assert max(images32) == 62188 and min(images32) == 23300
    return im16, images32


def hit_vector(a, modulus):
    return [((a - 1 - rho) // modulus) + 1 for rho in range(modulus)]


def smooth_fibre():
    """The fibre Fourier transform is an isomorphism precisely when M is invertible."""
    p = 65537
    M = 8
    Y = mu(M, p)
    zeta = Y[1]
    # C* C = M I
    for rho in range(M):
        for sigma in range(M):
            acc = sum(pow(zeta, (sigma - rho) * t, p) for t in range(M)) % p
            expect = M % p if rho == sigma else 0
            assert acc == expect, (rho, sigma, acc, expect)
    # Round trip, including a one-point pattern and a constant pattern.
    x_y = 3
    y = pow(x_y, M, p)
    fibre = [(x_y * Y[t]) % p for t in range(M)]
    assert len(set(fibre)) == M and all(pow(x, M, p) == y for x in fibre)
    for pattern in (
        [1] + [0] * (M - 1),
        [1] * M,
        [(t * t + 3) % p for t in range(M)],
    ):
        W = []
        for rho in range(M):
            acc = 0
            for t, val in enumerate(pattern):
                acc = (acc + val * pow(fibre[t], rho, p)) % p
            W.append(acc)
        for s, val in enumerate(pattern):
            back = 0
            inv_x = pow(fibre[s], p - 2, p)
            for rho in range(M):
                back = (back + W[rho] * pow(inv_x, rho, p)) % p
            back = back * pow(M, p - 2, p) % p
            assert back == val, (pattern, s, back, val)
        if pattern == [1] * M:
            assert W[0] == M % p and all(w == 0 for w in W[1:])
        if pattern == [1] + [0] * (M - 1):
            assert all(w != 0 for w in W)
    # Derivative of the fibre polynomial is nonzero on the fibre.
    for x in fibre:
        assert (M * pow(x, M - 1, p)) % p != 0
    # Syndromes interlace as moments of the quotient functions.
    N = 16
    domain = mu(N, p)
    word = {x: (3 * x + 1) % p for x in domain}
    syndromes = []
    for j in range(N):
        syndromes.append(sum(word[x] * pow(x, j, p) for x in domain) % p)
    for rho in range(M):
        for k in range((N - rho) // M):
            acc = 0
            # quotient points are the M-th powers, each fibre once
            seen = set()
            for x in domain:
                y = pow(x, M, p)
                if y in seen:
                    continue
                seen.add(y)
                Wy = sum(word[z] * pow(z, rho, p) for z in domain if pow(z, M, p) == y) % p
                acc = (acc + Wy * pow(y, k, p)) % p
            assert acc == syndromes[rho + M * k]
    planck = hit_vector(8193, 8192)
    sub = hit_vector(8193, 4096)
    assert planck[0] == 2 and planck[1:] == [1] * 8191
    assert sub[0] == 3 and sub[1:] == [2] * 4095
    assert 1 not in sub
    return planck[0], sub[0]


def prime_unbalance():
    """The window crop is mirror-symmetric; the prime cuts between 2^126 and 2^127."""
    r = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
    n_domain = 1 << 20
    assert r.bit_length() == 255
    assert ((r - 1) & -(r - 1)).bit_length() - 1 == 32
    assert (r - 1) % n_domain == 0
    assert (r - 1) % (1 << 33) != 0
    assert (1 << 254) < r < (1 << 255)
    assert 2 * r <= (1 << 256) < 3 * r

    def mirror_symmetric(hits, modulus):
        return all(hits[rho] == hits[-rho % modulus] for rho in range(modulus))

    for modulus in range(2, 17):
        for copies in (0, 1, 2):
            axis = hit_vector(copies * modulus + 1, modulus)
            full = hit_vector((copies + 1) * modulus, modulus)
            broken = hit_vector(copies * modulus + 2, modulus)
            assert mirror_symmetric(axis, modulus)
            assert mirror_symmetric(full, modulus)
            assert axis[0] == copies + 1
            assert full[0] == copies + 1 and len(set(full)) == 1
            if modulus > 2:
                assert not mirror_symmetric(broken, modulus)

    planck = hit_vector(8193, 8192)
    sub = hit_vector(8193, 4096)
    assert planck[0] == 2 and set(planck[1:]) == {1}
    assert sub[0] == 3 and set(sub[1:]) == {2}
    assert all(planck[rho] == planck[-rho % 8192] for rho in range(8192))
    assert all(sub[rho] == sub[-rho % 4096] for rho in range(4096))
    assert (128 - planck[0], 128 - planck[1]) == (126, 127)
    assert (256 - sub[0], 256 - sub[1]) == (253, 254)

    # odd geometric sums, and the squared-mass identity on vectors of length h
    p = 65537
    for v in (3, 4, 5):
        n = 1 << v
        h = n // 2
        zeta = mu(n, p)[1]
        for d in range(n):
            acc = sum(pow(zeta, g * d, p) for g in range(1, n, 2)) % p
            if d % n == 0:
                expect = h % p
            elif d % n == h:
                expect = (-h) % p
            else:
                expect = 0
            assert acc == expect, (v, d, acc, expect)
        coeffs = [(b * b + 3 * b + 1) % p for b in range(h)]
        mass = sum(c * c for c in coeffs) % p
        quad = 0
        for g in range(1, n, 2):
            left = sum(coeffs[b] * pow(zeta, g * b, p) for b in range(h)) % p
            right = sum(coeffs[b] * pow(zeta, (-g * b) % n, p) for b in range(h)) % p
            quad = (quad + left * right) % p
        assert quad == (h * mass) % p

    assert 64 ** 64 < r * r < 250 ** 64
    assert 249 ** 64 < r * r
    assert 15 ** 128 < r * r < 16 ** 128
    return 126, 127


def _orbit_data(n, p, pole_idx=(0, 1, 2)):
    Y = mu(n, p)
    a, b, c = (Y[i] for i in pole_idx)
    rho = b * pow(a, p - 2, p) % p
    kappa = a * b % p
    index = {Y[i]: i for i in range(n)}
    poles = set(pole_idx)
    comp = [i for i in range(n) if i not in poles]
    seen = set()
    free = []
    single = []
    for i in comp:
        if i in seen:
            continue
        partner = index[kappa * pow(Y[i], p - 2, p) % p]
        if partner == i or partner in poles:
            single.append(i)
            seen.add(i)
        else:
            free.append(tuple(sorted((i, partner))))
            seen.add(i)
            seen.add(partner)
    weights = {}
    for i in comp:
        s = Y[i]
        weights[i] = (b - s) % p * pow((a - s) % p, p - 2, p) % p
    return Y, a, b, c, rho, free, single, weights, comp


def _norm_point(xs, p):
    for value in xs:
        if value % p:
            inv = pow(int(value), p - 2, p)
            return tuple((int(x) * inv) % p for x in xs)
    return None


def smooth_quotient_line():
    """Two-moment challenges of a smooth quotient: feet, mirror line, budget."""
    p = 65537
    # Every free orbit multiplies to b/a, and the four-weight defect is zeta^2.
    for n in (16, 32, 64, 256):
        _Y, a, b, _c, rho, free, single, weights, _comp = _orbit_data(n, p)
        assert a == 1 and b == rho
        assert len(free) == n // 2 - 2
        assert single == [n - 1]
        for orbit in free:
            assert weights[orbit[0]] * weights[orbit[1]] % p == rho
        acc = 1
        for i in (3, 4, n // 2 - 1, n - 1):
            acc = acc * weights[i] % p
        assert acc == rho * rho % p
        reps = [orbit[0] for orbit in free]
        hits = []
        target = rho * rho % p
        for trip in itertools.combinations(range(len(free)), 3):
            prod = weights[single[0]]
            for t in trip:
                prod = prod * weights[reps[t]] % p
            if prod == target:
                hits.append(tuple(reps[t] for t in trip))
        if n < 256:
            assert hits == [(3, 4, n // 2 - 1)], (n, hits)
        else:
            assert hits == [
                (3, 4, 127),
                (4, 40, 76),
                (15, 74, 102),
                (32, 73, 122),
                (44, 95, 110),
                (75, 103, 112),
            ]

    # Moments 0 and 1 of the Vieta weights vanish; moment 2 does not.
    Y, a, b, c, _rho, free, _single, _w, _comp = _orbit_data(16, p)
    omega = ((b - c) % p, (c - a) % p, (a - b) % p)
    sm = sm1 = sm2 = 0
    for y, om in zip((a, b, c), omega):
        sm = (sm + om) % p
        sm1 = (sm1 + om * y) % p
        sm2 = (sm2 + om * y * y) % p
    assert sm == 0 and sm1 == 0 and sm2 != 0
    assert sm2 == (a - b) * (a - c) * (b - c) % p
    # On one orbit union, f = omega / Q satisfies f Q = omega, so the moments are the same sums.
    union = free[0] + free[1]

    def q_at(y):
        acc = 1
        for i in union:
            acc = acc * (y - Y[i]) % p
        return acc

    built = [0, 0, 0]
    for y, om in zip((a, b, c), omega):
        value = om * pow(q_at(y), p - 2, p) % p
        for k in range(3):
            built[k] = (built[k] + value * q_at(y) * pow(y, k, p)) % p
    assert built == [0, 0, sm2]

    # Secant: image size 2, no exterior point, correlated agreement is C(n-2, q-2).
    for n, q, field in ((8, 3, 17), (8, 3, p), (16, 6, p)):
        Y = mu(n, field)
        g, h = Y[0], Y[1]
        keys = set()
        ca = exterior = 0
        for S in itertools.combinations(range(n), q):
            def locator(i, S=S):
                y = Y[i]
                acc = 1
                for s in S:
                    acc = acc * (y - Y[s]) % field
                return acc

            qg, qh = locator(0), locator(1)
            if qg == 0 and qh == 0:
                ca += 1
                continue
            if (h - g) * qg * qh % field != 0:
                continue
            if qg == 0:
                keys.add((1, 0))
            elif qh == 0:
                keys.add((0, 1))
            else:
                exterior += 1
        assert keys == {(1, 0), (0, 1)} and exterior == 0
        assert ca == C(n - 2, q - 2), (n, q, field, ca)

    # Mirror line: (orbit supports, supports on the line, distinct points).
    expected = {
        (16, 2): (6, 6, 6),
        (16, 4): (15, 18, 18),
        (16, 6): (20, 27, 27),
        (16, 8): (15, 20, 20),
        (16, 10): (6, 7, 7),
        (32, 2): (14, 14, 14),
        (32, 4): (91, 102, 102),
        (32, 6): (364, 490, 482),
        (32, 8): (1001, 1667, 1584),
        (32, 10): (2002, 4081, 3695),
        (32, 12): (3003, 7140, 6175),
        (32, 14): (3432, 8827, 7473),
        (64, 2): (30, 30, 30),
        (64, 4): (435, 477, 474),
        (64, 6): (4060, 5864, 5515),
    }
    for (n, q), want in expected.items():
        Y, a, b, c, rho, free, _single, weights, comp = _orbit_data(n, p)
        target = pow(rho, q // 2, p)
        on_line = 0
        ratios = set()
        for S in itertools.combinations(comp, q):
            prod = 1
            for i in S:
                prod = prod * weights[i] % p
            if prod != target:
                continue
            on_line += 1
            qa = qc = 1
            for i in S:
                s = Y[i]
                qa = qa * (a - s) % p
                qc = qc * (c - s) % p
            ratios.add(qa * pow(qc, p - 2, p) % p)
        got = (C(len(free), q // 2), on_line, len(ratios))
        assert got == want, ((n, q), got, want)

    # Collisions among the orbit unions themselves.
    pure_want = {
        (32, 4): (1001, 999),
        (32, 5): (2002, 1986),
        (32, 7): (3432, 3364),
        (64, 2): (435, 433),
        (64, 3): (4060, 3907),
        (64, 4): (27405, 21934),
    }
    for (n, r), (pure, distinct) in pure_want.items():
        Y, a, _b, c, _rho, free, _single, _w, _comp = _orbit_data(n, p)
        ratios = set()
        for choice in itertools.combinations(range(len(free)), r):
            qa = qc = 1
            for t in choice:
                for i in free[t]:
                    s = Y[i]
                    qa = qa * (a - s) % p
                    qc = qc * (c - s) % p
            ratios.add(qa * pow(qc, p - 2, p) % p)
        assert (C(len(free), r), len(ratios)) == (pure, distinct), (n, r, len(ratios))

    # Every 3-pole pencil on mu_8 over F_17. Sizes 1 and 2 stay empty.
    f17 = {}
    for q in (2, 3, 4, 5):
        f17[q] = _three_pole_max(8, q, 17)
    assert f17 == {2: (2, 3, 4, 0), 3: (2, 3, 4, 0), 4: (2, 3, 5, 0), 5: (2, 3, 1, 0)}, f17

    # Same triples over F_65537, counted by collinearity of the Vieta points.
    collinear = {q: _max_collinear_vieta(8, q, p) for q in (2, 3, 4, 5)}
    assert collinear == {2: 3, 3: 4, 4: 5, 5: 1}, collinear

    # Orbit supports sit between 4 and 5 bits under the budget; the degree-1 bound does not.
    r = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
    orbits = C(126, 63)
    assert orbits << 132 < r < orbits << 133
    assert C(252, 125) << 128 > r
    return f17[4], collinear[2], expected[(32, 14)][2]


def _three_pole_max(n, q, p):
    """Max (geometric, capture, exterior, forbidden) challenges over 3-pole pencils."""
    Y = mu(n, p)
    prepared = []
    for S in itertools.combinations(range(n), q):
        inside = set(S)
        roots = [Y[i] for i in S]
        outside = []
        vals = []
        for j in range(n):
            if j in inside:
                continue
            outside.append(j)
            y = Y[j]
            acc = 1
            for root in roots:
                acc = acc * (y - root) % p
            vals.append(acc)
        prepared.append((vals, outside))
    forms = [(a, b, 1) for a in range(p) for b in range(p)]
    forms += [(a, 1, 0) for a in range(p)]
    forms.append((1, 0, 0))
    best = [0, 0, 0, 0]
    pencils = 0
    for poles in itertools.combinations(range(n), 3):
        for form in forms:
            a, b, c = form
            if c:
                inv = pow(c, p - 2, p)
                basis = ((1, 0, (-a * inv) % p), (0, 1, (-b * inv) % p))
            elif b:
                inv = pow(b, p - 2, p)
                basis = ((1, (-a * inv) % p, 0), (0, 0, 1))
            else:
                basis = ((0, 1, 0), (0, 0, 1))
            A = [0] * n
            B = [0] * n
            for src, coef in ((A, basis[0]), (B, basis[1])):
                for t, pole in enumerate(poles):
                    src[pole] = coef[t]
            pencils += 1
            labels = {}
            for vals, outside in prepared:
                sA = sAy = sB = sBy = 0
                for value, j in zip(vals, outside):
                    y = Y[j]
                    sA = (sA + A[j] * value) % p
                    sAy = (sAy + A[j] * y * value) % p
                    sB = (sB + B[j] * value) % p
                    sBy = (sBy + B[j] * y * value) % p
                if (sA, sAy, sB, sBy) == (0, 0, 0, 0):
                    continue
                if (sA * sBy - sAy * sB) % p:
                    continue
                if (sB, sBy) == (0, 0):
                    key = (0, 1)
                elif (sA, sAy) == (0, 0):
                    key = (1, 0)
                elif sA:
                    key = (((-sB) * pow(sA, p - 2, p)) % p, 1)
                else:
                    key = (((-sBy) * pow(sAy, p - 2, p)) % p, 1)
                l0, l1 = key
                support = []
                exterior_support = []
                outside_set = set(outside)
                direct = direct_y = 0
                for j in range(n):
                    coefficient = (l0 * A[j] + l1 * B[j]) % p
                    if coefficient:
                        support.append(j)
                        if j in outside_set:
                            exterior_support.append(j)
                for value, j in zip(vals, outside):
                    coefficient = (l0 * A[j] + l1 * B[j]) % p
                    direct = (direct + coefficient * value) % p
                    direct_y = (direct_y + coefficient * Y[j] * value) % p
                assert direct == 0 and direct_y == 0, (poles, key, direct, direct_y)
                size = len(exterior_support)
                if size in (1, 2):
                    severity = 3
                elif len(support) <= 1:
                    severity = 0
                elif size == 0:
                    severity = 1
                else:
                    severity = 2
                labels[key] = max(labels.get(key, -1), severity)
            counts = [0, 0, 0, 0]
            for severity in labels.values():
                counts[severity] += 1
            for i in range(4):
                if counts[i] > best[i]:
                    best[i] = counts[i]
    assert pencils == C(n, 3) * (p * p + p + 1)
    return tuple(best)


def _max_collinear_vieta(n, q, p):
    Y = mu(n, p)
    best = 1
    for poles in itertools.combinations(range(n), 3):
        a, b, c = (Y[i] for i in poles)
        comp = [Y[i] for i in range(n) if i not in poles]
        points = []
        for S in itertools.combinations(comp, q):
            def locator(y, S=S):
                acc = 1
                for s in S:
                    acc = acc * (y - s) % p
                return acc

            point = _norm_point(
                (pow(locator(a), p - 2, p), pow(locator(b), p - 2, p), pow(locator(c), p - 2, p)),
                p,
            )
            points.append(point)
        uniq = list(set(points))
        if len(uniq) <= 1:
            best = max(best, len(uniq))
            continue
        for i, left in enumerate(uniq[:-1]):
            buckets = {}
            for right in uniq[i + 1 :]:
                direction = _norm_point(tuple((right[k] - left[k]) % p for k in range(3)), p)
                buckets[direction] = buckets.get(direction, 0) + 1
            if buckets:
                best = max(best, 1 + max(buckets.values()))
    return best


def planck_scale():
    """The cutoff integers: one quantum on the axis, and the same 126 one octave down."""
    r = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
    coarse = hit_vector(8193, 1 << 14)
    assert coarse.count(1) == 8193 and coarse.count(0) == 8191
    assert max(coarse) == 1
    planck = hit_vector(8193, 1 << 13)
    sub = hit_vector(8193, 1 << 12)
    assert (128 - planck[0], 128 - planck[1]) == (126, 127)
    assert (256 - sub[0], 256 - sub[1]) == (253, 254)
    # One fold doubles the quotient; halving and removing two poles returns 128 - 2.
    assert 128 - 2 == (256 // 2) - 2 == 126
    assert (1 << 13) * (1 << 7) == (1 << 20)
    # Dimension 126 holds between 6 and 7 bits. The budget holds between 126 and 127.
    assert (1 << 6) <= 126 < (1 << 7)
    assert (1 << 126) * (1 << 128) <= r < (1 << 127) * (1 << 128)
    # r^{1/64} is the square root of r^{1/32}. Squaring the integer bracket (15, 16)
    # produces (225, 256), which contains the tighter bracket (249, 250).
    assert 15 ** 2 < 249 < 250 < 16 ** 2
    assert 249 ** 64 < r * r < 250 ** 64
    assert 15 ** 128 < r * r < 16 ** 128
    return 126, coarse.count(0)


def faithful_transport():
    """Separability, Fourier inversion, coset power sums, and the two budget layers."""
    p = 65537
    # T^n - 1 and its derivative share no root on mu_n.
    for n in (8, 16, 32):
        Y = mu(n, p)
        for z in Y:
            assert pow(z, n, p) == 1
            assert (n * pow(z, n - 1, p)) % p != 0

    # Inversion: a point mass and a pullback, on one fibre of x |-> x^4 inside mu_16.
    n, M = 16, 4
    Y = mu(n, p)
    zeta = mu(M, p)[1]
    # fibre over y = 1 is mu_M, sitting in mu_16 as the 4th powers' kernel.
    fibre = [z for z in Y if pow(z, M, p) == 1]
    assert len(fibre) == M
    # order the fibre as x0 * zeta^t
    x0 = 1
    ordered = [pow(zeta, t, p) for t in range(M)]
    assert set(ordered) == set(fibre)

    def invert(weights):
        recovered = []
        for t in range(M):
            acc = 0
            x = ordered[t]
            for rho in range(M):
                acc = (acc + weights[rho] * pow(x, -rho, p)) % p
            recovered.append(acc * pow(M, p - 2, p) % p)
        return recovered

    # Point mass at zeta^1.
    point = [1 if t == 1 else 0 for t in range(M)]
    weights = []
    for rho in range(M):
        acc = 0
        for t in range(M):
            acc = (acc + point[t] * pow(ordered[t], rho, p)) % p
        weights.append(acc)
    assert invert(weights) == point
    # Positive frequencies of a pullback vanish, and moment 0 is M times the value.
    pull = [3, 3, 3, 3]
    weights = []
    for rho in range(M):
        acc = sum(pull[t] * pow(ordered[t], rho, p) for t in range(M)) % p
        weights.append(acc)
    assert weights[0] == (3 * M) % p
    assert weights[1:] == [0, 0, 0]
    assert invert(weights) == pull

    # Subgroups, progressions, and the character sum.
    n = 32
    Y = mu(n, p)
    subgroups = []
    for j in range(6):
        group = [z for z in Y if pow(z, 1 << j, p) == 1]
        assert len(group) == 1 << j
        subgroups.append(group)
        # Every proper subgroup of a larger group sits inside the next kernel.
        if j:
            assert set(subgroups[j - 1]) <= set(group)
    # A progression of length equal to the order is the coset. A shorter one is not.
    rho = Y[1]
    assert pow(rho, n, p) == 1 and pow(rho, n // 2, p) != 1
    full = [pow(rho, j, p) for j in range(n)]
    assert set(full) == set(Y)
    short = full[: n // 2]
    assert len(set(short)) == n // 2
    assert set(short) != set(Y)
    for d, group in enumerate(subgroups):
        m = 1 << d
        for alpha in (1, rho, pow(rho, 3, p)):
            coset = [alpha * h % p for h in group]
            for k in range(n):
                total = sum(pow(x, k, p) for x in coset) % p
                if k % m == 0:
                    assert total == m * pow(alpha, k, p) % p
                else:
                    assert total == 0
    # Packet visibility at m = 3, M = 8, against the same sums. n = 32.
    M = 8
    for d, group in enumerate(subgroups):
        for rho_idx in range(M):
            for j in range(n // M):
                k = rho_idx + j * M
                total = sum(pow(x, k, p) for x in group) % p
                if d <= 3:
                    expect_nonzero = (rho_idx % (1 << d) == 0)
                else:
                    expect_nonzero = (rho_idx == 0) and (j % (1 << (d - 3)) == 0)
                assert (total != 0) == expect_nonzero

    # Square Vandermonde rank: a polynomial of degree < |S| has no |S| roots on mu_16.
    Y = mu(16, p)
    for size in (1, 2, 3, 5):
        cols = list(range(size))
        # det of (Y[c]^j)
        mat = [[pow(Y[c], j, p) for c in cols] for j in range(size)]
        # Gaussian elimination
        rank = 0
        used = [False] * size
        for col in range(size):
            pivot = None
            for row in range(size):
                if not used[row] and mat[row][col] % p:
                    pivot = row
                    break
            if pivot is None:
                continue
            used[pivot] = True
            rank += 1
            inv = pow(mat[pivot][col], p - 2, p)
            for row in range(size):
                if row == pivot or mat[row][col] % p == 0:
                    continue
                factor = mat[row][col] * inv % p
                for k in range(size):
                    mat[row][k] = (mat[row][k] - factor * mat[pivot][k]) % p
        assert rank == size

    r = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
    layer = C(128, 64)
    assert (1 << 124) <= layer < (1 << 125)
    assert layer << 128 < r
    star = C(256, 126) - C(254, 126)
    assert (1 << 251) < star < (1 << 252)
    assert star << 128 > r
    return layer.bit_length() - 1, star.bit_length() - 1


def _locator(support, p):
    coef = [1]
    for r in support:
        nxt = [0] * (len(coef) + 1)
        for k, a in enumerate(coef):
            nxt[k] = (nxt[k] - r * a) % p
            nxt[k + 1] = (nxt[k + 1] + a) % p
        coef = nxt
    return coef


def _horner(poly, x, p):
    y = 0
    for c in reversed(poly):
        y = (y * x + c) % p
    return y


def _slices(lam, s, M):
    """Low piece A and high piece B of x^s Lambda, both degree < M."""
    A = [0] * M
    B = [0] * M
    for k in range(M - s):
        A[k + s] = lam[k]
    for k in range(M - s, M):
        B[k - (M - s)] = lam[k]
    return A, B


def _roots_on(poly, group, p):
    return [r for r in group if _horner(poly, r, p) == 0]


def parametric_shift():
    """Division identity, the odd-shift mirror, and the transverse census.

    Runtime a few seconds in F_65537, plus the length-8 pairing check in the
    scalar field (about two seconds).
    """
    p = 65537
    r_scalar = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001

    def group(n):
        zeta = pow(3, (p - 1) // n, p)
        return [pow(zeta, i, p) for i in range(n)]

    # --- identity and root criterion, every degree-(M-1) locator on mu_16 ---
    G = group(16)
    M = 4
    for comb in itertools.combinations(range(16), M - 1):
        lam = _locator([G[i] for i in comb], p)
        assert lam[-1] % p == 1
        for s in range(1, M):
            A, B = _slices(lam, s, M)
            assert B[s - 1] % p == 1 and all(B[j] % p == 0 for j in range(s, M))
            for beta in (0, 1, G[1]):
                L = [(A[j] + beta * B[j]) % p for j in range(M)]
                assert L[-1] % p == lam[M - 1 - s] % p
                # x^s Lambda - L = (x^M - beta) B, compared through degree M + s - 1
                left = [0] * (M + s)
                for k, a in enumerate(lam):
                    left[k + s] = a % p
                for j in range(M):
                    left[j] = (left[j] - L[j]) % p
                right = [0] * (M + s)
                for j in range(s):
                    right[j] = (-beta * B[j]) % p
                    right[j + M] = B[j] % p
                assert left == right
            for rho in (G[i] for i in comb):
                for beta in (0, 1, pow(rho, M, p), G[3]):
                    L = [(A[j] + beta * B[j]) % p for j in range(M)]
                    assert _horner(L, rho, p) == ((beta - pow(rho, M, p)) * _horner(B, rho, p)) % p

    # --- pure kernel: reproduction for every s, transverse iff s is odd ---
    pure_beta_counts = {}
    for n, M in ((16, 4), (16, 8), (32, 8)):
        G = group(n)
        fibre = [x for x in G if pow(x, M, p) == 1]
        alpha = fibre[0]
        lam = _locator([x for x in fibre if x != alpha], p)
        beta0 = pow(alpha, M, p)
        images = set(pow(x, M, p) for x in G)
        for s in range(1, M):
            A, B = _slices(lam, s, M)
            L = [(A[j] + beta0 * B[j]) % p for j in range(M)]
            scale = pow(alpha, s, p)
            assert L == [(scale * lam[j]) % p for j in range(M)]
            transverse = all(_horner(B, rho, p) != 0 for rho in fibre if rho != alpha)
            assert transverse == (s % 2 == 1)
            goods = []
            for beta in images:
                poly = [(A[j] + beta * B[j]) % p for j in range(M)]
                if poly[-1] % p == 0:
                    continue
                if len(_roots_on(poly, G, p)) == M - 1:
                    goods.append(beta)
            pure_beta_counts[(n, M, s)] = len(goods)
            if s % 2 == 1 or (n, M) == (16, 8):
                assert goods == [beta0]

    # Even escapes with three betas: s = 2 on a 4-point quotient, and s = 4 at (32, 8).
    assert pure_beta_counts[(16, 4, 2)] == 3
    assert pure_beta_counts[(32, 8, 4)] == 3
    assert all(pure_beta_counts[(32, 8, s)] == 1 for s in (1, 2, 3, 5, 6, 7))

    # --- antipodal omission ---
    def antipodal_check(n, M):
        G = group(n)
        odd_one = 0
        even_repro = 0
        even_multi = 0
        for beta0 in set(pow(x, M, p) for x in G):
            fibre = [x for x in G if pow(x, M, p) == beta0]
            images = set(pow(x, M, p) for x in G)
            # one antipodal pair per point: {-alpha} is the partner, so pairs are unordered
            seen = set()
            for alpha in fibre:
                gamma = (-alpha) % p
                pair = frozenset((alpha, gamma))
                if pair in seen:
                    continue
                seen.add(pair)
                kept = [x for x in fibre if x not in pair]
                for delta in G:
                    if pow(delta, M, p) == beta0:
                        continue
                    lam = _locator(kept + [delta], p)
                    # closed form of the coefficients
                    for j in range(M):
                        if j % 2 == 1:
                            expect = pow(alpha, M - 1 - j, p)
                        else:
                            expect = (-delta * pow(alpha, M - 2 - j, p)) % p
                        assert lam[j] % p == expect
                    for s in range(1, M):
                        A, B = _slices(lam, s, M)
                        poly = [(A[j] + beta0 * B[j]) % p for j in range(M)]
                        lead = poly[-1] % p
                        assert lead != 0
                        rs = _roots_on(poly, G, p)
                        assert len(rs) == M - 1
                        if s % 2 == 1:
                            mirror = (alpha * alpha % p) * pow(delta, p - 2, p) % p
                            assert set(rs) == set(kept) | {mirror}
                            assert all(_horner(B, rho, p) != 0 for rho in kept + [delta])
                            # singleton fibre
                            b1 = pow(delta, M, p)
                            poly1 = [(A[j] + b1 * B[j]) % p for j in range(M)]
                            assert len(_roots_on(poly1, G, p)) == 1
                            # exactly one split beta among the quotient
                            goods = 0
                            for beta in images:
                                out = [(A[j] + beta * B[j]) % p for j in range(M)]
                                if out[-1] % p == 0:
                                    continue
                                if len(_roots_on(out, G, p)) == M - 1:
                                    goods += 1
                            assert goods == 1
                            odd_one += 1
                        else:
                            scale = pow(alpha, s, p)
                            assert poly == [(scale * lam[j]) % p for j in range(M)]
                            assert _horner(B, delta, p) == 0
                            even_repro += 1
                            goods = 0
                            for beta in images:
                                out = [(A[j] + beta * B[j]) % p for j in range(M)]
                                if out[-1] % p == 0:
                                    continue
                                if len(_roots_on(out, G, p)) == M - 1:
                                    goods += 1
                            if goods > 1:
                                even_multi += 1
        return odd_one, even_repro, even_multi

    # (16, 4): 4 fibres, 2 antipodal pairs each, 12 external singletons.
    # Odd shifts 1 and 3: 192 slots, each with one beta. Even shift 2: 96 slots.
    odd4, even4, multi4 = antipodal_check(16, 4)
    assert odd4 == 192 and even4 == 96 and multi4 == 96
    odd8, even8, multi8 = antipodal_check(16, 8)
    # fibres 2, pairs per fibre 4, external 8, odd shifts 4: 2*4*8*4 = 256
    # even shifts 3: 2*4*8*3 = 192, and every even slot had exactly one beta
    assert odd8 == 256 and even8 == 192 and multi8 == 0

    # --- transverse census of every degree-(M-1) locator ---
    expected = {
        (8, 4): {
            (1, 2, 2, 2, 2): 16,
            (1, 3, 3, 1, 1): 8,
            (2, 2, 2, 2, 2): 16,
            (3, 2, 2, 2, 2): 16,
            (3, 3, 3, 1, 1): 8,
        },
        (16, 4): {
            (1, 2, 2, 2, 2): 96,
            (1, 3, 3, 1, 1): 16,
            (2, 2, 2, 2, 2): 32,
            (3, 2, 2, 2, 2): 96,
            (3, 3, 3, 1, 1): 16,
        },
        (16, 8): {
            (1, 6, 6, 2, 2): 64,
            (1, 7, 7, 1, 1): 16,
            (3, 6, 6, 2, 2): 64,
            (3, 7, 7, 1, 1): 16,
            (4, 6, 6, 2, 2): 64,
            (5, 6, 6, 2, 2): 64,
            (5, 7, 7, 1, 1): 16,
            (7, 6, 6, 2, 2): 64,
            (7, 7, 7, 1, 1): 16,
        },
    }
    multi_nontrans = {}
    for n, M in ((8, 4), (16, 4), (16, 8)):
        G = group(n)
        images = list(set(pow(x, M, p) for x in G))
        kind = {}
        multi_t = 0
        multi_n = 0
        miss = 0
        odd_not_antipodal = 0
        for comb in itertools.combinations(range(n), M - 1):
            S = [G[i] for i in comb]
            lam = _locator(S, p)
            Sset = set(S)
            fib = {}
            for x in S:
                y = pow(x, M, p)
                fib[y] = fib.get(y, 0) + 1
            for s in range(1, M):
                A, B = _slices(lam, s, M)
                transverse = all(_horner(B, rho, p) != 0 for rho in S)
                goods = []
                for beta in images:
                    poly = [(A[j] + beta * B[j]) % p for j in range(M)]
                    if poly[-1] % p == 0:
                        continue
                    rs = _roots_on(poly, G, p)
                    if len(rs) != M - 1:
                        continue
                    goods.append((beta, rs))
                if transverse and len(goods) > 1:
                    multi_t += 1
                if (not transverse) and len(goods) > 1:
                    multi_n += 1
                for beta, rs in goods:
                    shared = [x for x in rs if x in Sset]
                    if not shared:
                        miss += 1
                    if not transverse:
                        continue
                    out_fib = len(set(pow(x, M, p) for x in rs))
                    key = (s, len(shared), fib[beta], len(fib), out_fib)
                    kind[key] = kind.get(key, 0) + 1
                    if s % 2 == 1 and fib[beta] == M - 2:
                        omitted = [x for x in G if pow(x, M, p) == beta and x not in Sset]
                        assert len(omitted) == 2
                        assert omitted[0] == (-omitted[1]) % p
                    if s % 2 == 1 and len(fib) == 2 and fib[beta] != M - 2 and fib[beta] != M - 1:
                        odd_not_antipodal += 1
                    if len(shared) == M - 2:
                        omitted = [x for x in G if pow(x, M, p) == beta and x not in Sset]
                        single = [x for x in S if pow(x, M, p) != beta]
                        assert len(omitted) == 2 and len(single) == 1
                        mirror = (-omitted[0] * omitted[1] % p) * pow(single[0], p - 2, p) % p
                        extra = [x for x in rs if x not in Sset]
                        assert extra == [mirror]
        assert kind == expected[(n, M)]
        assert multi_t == 0 and miss == 0 and odd_not_antipodal == 0
        multi_nontrans[(n, M)] = multi_n
    assert multi_nontrans == {(8, 4): 16, (16, 4): 112, (16, 8): 224}

    # --- the mirror quadric is empty at the census horizons and nonempty at 128 ---
    def mirror_solutions(n, M):
        """Odd-shift solutions on the fibre of 1 with a non-antipodal omitted pair
        and the singleton off the fibre. Returns (solutions, how many fully split)."""
        G = group(n)
        square_roots = {}
        for x in G:
            square_roots.setdefault(pow(x, 2, p), []).append(x)
        fibre = [x for x in G if pow(x, M, p) == 1]
        solutions = 0
        splits = 0
        for a, g in itertools.combinations(fibre, 2):
            if g == (-a) % p:
                continue
            for s in range(1, M, 2):
                den = (pow(a, s - 1, p) - pow(g, s - 1, p)) % p
                num = (pow(a, s + 1, p) - pow(g, s + 1, p)) % p
                if den == 0:
                    continue
                ratio = num * pow(den, p - 2, p) % p
                for delta in square_roots.get(ratio, []):
                    if pow(delta, M, p) == 1:
                        continue
                    solutions += 1
                    kept = [x for x in fibre if x != a and x != g]
                    lam = _locator(kept + [delta], p)
                    A, B = _slices(lam, s, M)
                    beta = 1  # fibre of 1
                    poly = [(A[j] + beta * B[j]) % p for j in range(M)]
                    if poly[-1] % p == 0:
                        continue
                    if len(_roots_on(poly, G, p)) == M - 1:
                        mirror = (-a * g % p) * pow(delta, p - 2, p) % p
                        assert _horner(poly, mirror, p) == 0
                        splits += 1
        return solutions, splits

    for n, M in ((16, 4), (16, 8), (32, 8), (32, 16), (64, 16), (64, 32)):
        assert mirror_solutions(n, M) == (0, 0)
    # Verifying every solution at conductor 128 is a few million field operations.
    sol32, split32 = mirror_solutions(128, 32)
    sol64, split64 = mirror_solutions(128, 64)
    assert (sol32, split32) == (1024, 1024)
    assert (sol64, split64) == (5120, 5120)

    # --- reduction of the antipodal relation at the scalar prime, small lengths ---
    assert pow(2, 32, p) == 1 and pow(2, 16, p) != 1
    assert pow(2, 1 << 32, r_scalar) != 1
    zeta = pow(5, (r_scalar - 1) >> 6, r_scalar)  # order 64
    R = [pow(zeta, i, r_scalar) for i in range(64)]
    index = {R[i]: i for i in range(64)}

    def paired(mult):
        cnt = {}
        for t in mult:
            cnt[t] = cnt.get(t, 0) + 1
        seen = set()
        for t, c in cnt.items():
            if t in seen:
                continue
            ap = (t + 32) % 64
            if cnt.get(ap, 0) != c:
                return False
            seen.add(t)
            seen.add(ap)
        return True

    # length 4
    for i in range(64):
        for j in range(i, 64):
            for k in range(j, 64):
                need = (-(R[i] + R[j] + R[k])) % r_scalar
                if need not in index:
                    continue
                ell = index[need]
                if ell < k:
                    continue
                assert paired((i, j, k, ell))
    # length 8, as a pair of nondecreasing 4-multisets
    buckets = {}
    for i in range(64):
        for j in range(i, 64):
            for k in range(j, 64):
                acc = (R[i] + R[j] + R[k]) % r_scalar
                for ell in range(k, 64):
                    buckets.setdefault((acc + R[ell]) % r_scalar, []).append((i, j, k, ell))
    for s, lst in buckets.items():
        neg = (-s) % r_scalar
        if neg not in buckets or neg < s:
            continue
        for a in lst:
            for b in buckets[neg]:
                if s == neg and b < a:
                    continue
                assert paired(a + b)

    return pure_beta_counts[(16, 4, 1)], multi_nontrans[(16, 8)], (sol32, sol64)


_FOLD_SIGNATURES = {
    (),
    (2,),
    (-2,),
    (4,),
    (-1, 1),
    (1, 1),
    (-1, -1),
    (-1, 3),
    (1, 3),
    (-1, -1, 1, 1),
    (-1, 1, 1, 1),
    (-2, 1, 1),
    (-1, 1, 2),
}


def _poly_term(poly, du, db, coeff):
    key = (du, db)
    poly[key] = poly.get(key, 0) + coeff
    if poly[key] == 0:
        del poly[key]


def _poly_mul(left, right):
    out = {}
    for (du, db), coeff in left.items():
        for (eu, eb), other in right.items():
            _poly_term(out, du + eu, db + eb, coeff * other)
    return out


def _poly_sub(left, right):
    out = dict(left)
    for key, coeff in right.items():
        _poly_term(out, key[0], key[1], -coeff)
    return out


def _lane_polynomial(M):
    """T as an element of Z[b][u], keyed by (degree in u, degree in b)."""
    poly = {}
    for k in range(M - 1):
        _poly_term(poly, k, 0, 1)
    for j in range(1, M // 2):
        _poly_term(poly, M - 1 - 2 * j, j, -1)
    return poly


def _fold_signatures(level):
    n = 1 << level
    half = n >> 1
    found = set()
    for x in range(n):
        for y in range(n):
            acc = {}
            for exp, sign in (
                (x & (n - 1), 1),
                ((-x) & (n - 1), 1),
                (0, 1),
                (y & (n - 1), -1),
            ):
                if exp >= half:
                    exp -= half
                    sign = -sign
                acc[exp] = acc.get(exp, 0) + sign
            found.add(tuple(sorted(val for val in acc.values() if val)))
    return found


def butterfly_cofactor():
    """The s = 1 cofactor, its folded signatures, and the scalar census.

    The identity is exact in Z[b][u]. The census through mu_{2^24} is the
    three-minute loop; the sum-of-two-roots check stops at mu_{2^20}.
    """
    scalar = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
    one = {(0, 0): 1}
    u_var = {(1, 0): 1}
    u_minus_1 = {(1, 0): 1, (0, 0): -1}
    u2_minus_b = {(2, 0): 1, (0, 1): -1}

    for M in (2, 4, 8, 16, 32):
        tee = _lane_polynomial(M)
        cleared = _poly_mul(_poly_mul(u_minus_1, u2_minus_b), tee)
        u_M = {(M, 0): 1}
        b_power = {(0, M // 2): 1}
        ess = _poly_sub(
            _poly_mul(_poly_mul(u_var, u_minus_1), _poly_sub(u_M, b_power)),
            _poly_mul(_poly_sub(u_M, one), u2_minus_b),
        )
        assert _poly_sub(ess, {k: -v for k, v in cleared.items()}) == {}

    # M = 4 is the quadratic u^2 + (1 - b) u + 1.
    assert _lane_polynomial(4) == {(0, 0): 1, (1, 0): 1, (1, 1): -1, (2, 0): 1}

    # On the fibre u^M = 1 the closed value is nonzero when b^{M/2} != 1.
    mod = 65537
    zeta = pow(3, (mod - 1) // 64, mod)
    for M in (2, 4, 8, 16):
        for t in range(1, M):
            u = pow(zeta, (64 // M) * t, mod)
            assert pow(u, M, mod) == 1 and u != 1
            for b in (zeta, pow(zeta, 3, mod)):
                if pow(b, M // 2, mod) == 1:
                    continue
                value = 0
                power = 1
                for k in range(M - 1):
                    value = (value + power) % mod
                    power = power * u % mod
                for j in range(1, M // 2):
                    value = (value - pow(b, j, mod) * pow(u, M - 1 - 2 * j, mod)) % mod
                tee = value
                closed = u * (pow(b, M // 2, mod) - 1) % mod
                closed = closed * pow((u * u - b) % mod, mod - 2, mod) % mod
                assert tee == closed and tee != 0

    # The cofactor of an explicit antipodal locator is the scalar multiple of T.
    p = 65537
    root = pow(3, (p - 1) // 32, p)
    M = 8
    alpha = root
    delta = pow(root, 3, p)
    assert pow(alpha, M, p) != pow(delta, M, p)
    step = pow(root, 32 // M, p)
    fibre = [alpha * pow(step, k, p) % p for k in range(M)]
    assert len(set(pow(z, M, p) for z in fibre)) == 1
    kept = [z for z in fibre if z != alpha and z != (-alpha) % p]
    lam = _locator(kept + [delta], p)
    A, B = _slices(lam, 1, M)
    assert B[0] % p == 1 and all(B[j] % p == 0 for j in range(1, M))
    beta = pow(delta, M, p)
    ell = [(A[j] + beta * B[j]) % p for j in range(M)]
    # L(delta) = 0, and L(x) = (x - delta) C(x). Compare C(delta u) with -delta^{M-1} T(u).
    assert _horner(ell, delta, p) == 0
    scale = pow(delta, M - 1, p)
    b = pow(alpha * pow(delta, p - 2, p) % p, 2, p)
    for u in (2, 3, root, pow(root, 5, p)):
        tee = 0
        power = 1
        for k in range(M - 1):
            tee = (tee + power) % p
            power = power * u % p
        for j in range(1, M // 2):
            tee = (tee - pow(b, j, p) * pow(u, M - 1 - 2 * j, p)) % p
        expect = (-scale * tee) % p
        assert _horner(ell, delta * u % p, p) == ((delta * u - delta) % p) * expect % p

    assert _fold_signatures(4) == _FOLD_SIGNATURES
    assert _fold_signatures(6) == _FOLD_SIGNATURES
    assert _fold_signatures(8) == _FOLD_SIGNATURES

    assert pow(3, 1 << 32, scalar) != 1
    assert pow((-3) % scalar, 1 << 32, scalar) != 1
    assert 10**64 < scalar
    assert 15**64 < scalar < 16**64

    generator = pow(5, (scalar - 1) >> 32, scalar)
    inverse = pow(generator, scalar - 2, scalar)

    def membership_counts(bits):
        step = pow(generator, 1 << (32 - bits), scalar)
        step_inv = pow(inverse, 1 << (32 - bits), scalar)
        u = 1
        inv = 1
        hits = 0
        excluded = 0
        for _ in range(1 << bits):
            value = (u + inv + 1) % scalar
            power = value
            for _square in range(32):
                power = power * power % scalar
            if power == 1:
                if pow(value, 2, scalar) == 1:
                    excluded += 1
                else:
                    hits += 1
            u = u * step % scalar
            inv = inv * step_inv % scalar
        return hits, excluded

    assert membership_counts(8) == (0, 3)
    assert membership_counts(16) == (0, 3)
    assert membership_counts(20) == (0, 3)
    # The level-24 count is the same loop run to the top of the checked range.
    assert membership_counts(24) == (0, 3)

    # eta + xi = 2 on mu_{2^20}: only the double root 1.
    step = pow(generator, 1 << (32 - 20), scalar)
    w = 1
    sums = []
    for i in range(1 << 20):
        value = (2 * w - 1) % scalar
        power = value
        for _square in range(32):
            power = power * power % scalar
        if power == 1:
            sums.append(i)
        w = w * step % scalar
    assert sums == [0]

    return membership_counts(8)


def _centered_difference(M):
    """Centered correction minus b^{M/4} Q(b u^{-2}), as a Laurent polynomial."""
    m = M // 2
    corr = {}
    for j in range(1, m):
        _poly_term(corr, m - 2 * j, j, 1)
    right = {}
    half = m // 2
    for k in range(-(half - 1), half):
        _poly_term(right, -2 * k, half + k, 1)
    return _poly_sub(corr, right)


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def _integral_zero_count(M, level):
    n = 1 << level
    half = n >> 1
    m = M // 2
    # b^{M/2} = 1 iff n divides y*m iff y is a multiple of n/gcd(m, n).
    step = n // _gcd(m, n)
    zeros = 0
    off = 0
    for x in range(n):
        for y in range(n):
            acc = {}
            for k in range(M - 1):
                exp = (x * k) % n
                sign = 1
                if exp >= half:
                    exp -= half
                    sign = -1
                acc[exp] = acc.get(exp, 0) + sign
            for j in range(1, m):
                exp = (y * j + x * (M - 1 - 2 * j)) % n
                sign = -1
                if exp >= half:
                    exp -= half
                    sign = -sign
                acc[exp] = acc.get(exp, 0) + sign
            if all(val == 0 for val in acc.values()):
                zeros += 1
                if y % step != 0:
                    off += 1
    return zeros, off


def _folded_mass(M, level, x, y):
    n = 1 << level
    half = n >> 1
    acc = {}

    def add(exp, sign):
        exp %= n
        if exp >= half:
            exp -= half
            sign = -sign
        acc[exp] = acc.get(exp, 0) + sign

    for k in range(M - 1):
        add(x * k, 1)
    for j in range(1, M // 2):
        add(y * j + x * (M - 1 - 2 * j), -1)
    return sum(val * val for val in acc.values() if val)


def trace_line():
    """The reciprocal kernels, their complex zeros, and a place where reduction adds roots."""
    for M in (4, 8, 16, 32, 64):
        assert _centered_difference(M) == {}

    # M = 4: Q is the constant 1, so the centered correction is b.
    assert _centered_difference(4) == {}
    m4 = {}
    _poly_term(m4, 0, 1, 1)
    corr4 = {}
    for j in range(1, 2):
        _poly_term(corr4, 2 - 2 * j, j, 1)
    assert corr4 == m4

    for level in (4, 6):
        assert _integral_zero_count(4, level) == (3, 0)
        assert _integral_zero_count(8, level) == (21, 0)
        assert _integral_zero_count(16, level) == (105, 0)
    assert _integral_zero_count(4, 8) == (3, 0)
    assert _integral_zero_count(8, 8) == (21, 0)

    scalar = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
    generator = pow(5, (scalar - 1) >> 32, scalar)
    step = pow(generator, 1 << (32 - 8), scalar)
    u = 1
    for M in (4, 8, 16, 32):
        width = M - 1
        for _ in range(1 << 8):
            # P(u) = u^{-(m-1)} G(u). At a 2-power root this is nonzero.
            if u == 1:
                assert (M - 1) % scalar != 0
            else:
                geometric = (pow(u, width, scalar) - 1) * pow(u - 1, scalar - 2, scalar) % scalar
                assert geometric != 0
            u = u * step % scalar
        u = 1

    mod = 65537
    assert pow(3, mod - 1, mod) == 1
    off = 0
    for unit in range(1, mod):
        value = (unit + pow(unit, mod - 2, mod) + 1) % mod
        assert value != 0
        if pow(value, 2, mod) != 1:
            off += 1
    assert off == 65533
    unit = 3
    value = (unit + pow(unit, mod - 2, mod) + 1) % mod
    assert value == 21850 and pow(value, 2, mod) != 1

    u8, b8 = 2, 57656
    tee = 0
    power = 1
    for k in range(7):
        tee = (tee + power) % mod
        power = power * u8 % mod
    for j in range(1, 4):
        tee = (tee - pow(b8, j, mod) * pow(u8, 7 - 2 * j, mod)) % mod
    assert tee == 0 and pow(b8, 4, mod) == 10742

    assert _folded_mass(4, 16, 1, 47047) == 4
    assert _folded_mass(8, 16, 55296, 1591) == 10
    return off, (u8, b8)


def _odd_w(M, s):
    """W = H - b^p G + R in Z[b][u], keyed by (degree in u, degree in b)."""
    m = M // 2
    p = (s - 1) // 2
    q = m - 1 - p
    poly = {}
    for j in range(q):
        _poly_term(poly, s + 2 * j, m - 1 - j, 1)
    for k in range(M - 1):
        _poly_term(poly, k, p, -1)
    for i in range(p):
        _poly_term(poly, 2 * i + 1, p - 1 - i, 1)
    return poly, p, q


def _odd_zero_count(M, s, level):
    n = 1 << level
    half = n >> 1
    m = M // 2
    poly, _, _ = _odd_w(M, s)
    step = n // _gcd(m, n)
    zeros = 0
    off = 0
    for x in range(n):
        for y in range(n):
            acc = {}
            for (du, db), coeff in poly.items():
                exp = (x * du + y * db) % n
                sign = coeff
                if exp >= half:
                    exp -= half
                    sign = -sign
                acc[exp] = acc.get(exp, 0) + sign
            if all(val == 0 for val in acc.values()):
                zeros += 1
                if y % step != 0:
                    off += 1
    return zeros, off


def _poly_scale_b(poly, shift):
    out = {}
    for (du, db), coeff in poly.items():
        _poly_term(out, du, db + shift, coeff)
    return out


def _dickson_product(max_v):
    """phi_{k+1} = phi_k^2 - 2 and the unfolded product, as coeff lists."""

    def mul(left, right):
        out = [0] * (len(left) + len(right) - 1)
        for i, ca in enumerate(left):
            if ca == 0:
                continue
            for j, cb in enumerate(right):
                out[i + j] += ca * cb
        return out

    def add_const(poly, const):
        out = poly[:]
        out[0] += const
        return out

    phi = [-1, 1]
    stored = []
    for v in range(0, max_v + 1):
        stored.append(phi)
        nxt = add_const(mul(phi, phi), -2)
        if v >= 1:
            assert add_const(nxt, -2) == mul(add_const(phi, -2), add_const(phi, 2))
            assert add_const(nxt, 2) == mul(phi, phi)
        if v >= 2:
            right = mul(mul([-3, 1], [1, 1]), mul([-1, 1], [-1, 1]))
            for j in range(1, v - 1):
                square = mul(stored[j], stored[j])
                right = mul(right, square)
            assert add_const(stored[v], -2) == right
            # phi_j(±1) != 0 for j >= 1, read off the orbit.
            assert sum(stored[v]) != 0 or v == 0
        phi = nxt
    # Orbits of b = ±1 never return to a root of phi_j, j >= 1.
    for start in (0, -2):
        value = start
        for _j in range(1, max_v + 1):
            value = value * value - 2
            assert value != 0
    # Over Q the gcd with Y^{2^v}-1 is Y^2-1 for small v. The general
    # statement is the complex zero theorem plus this product.
    for v in range(2, 7):
        assert _primitive(_poly_gcd(add_const(stored[v], -2), _cyclotomic_power(v))) == [-1, 0, 1]
    return max_v


def _poly_gcd(left, right):
    """Monic gcd in Q[Y], coefficients as Fractions."""
    from fractions import Fraction

    def trim(poly):
        out = list(poly)
        while len(out) > 1 and out[-1] == 0:
            out.pop()
        return out

    a = trim([Fraction(c) for c in left])
    b = trim([Fraction(c) for c in right])
    while any(b):
        while len(a) >= len(b) and (len(a) > 1 or a[-1] != 0):
            factor = a[-1] / b[-1]
            shift = len(a) - len(b)
            for i, coeff in enumerate(b):
                a[i + shift] -= factor * coeff
            a = trim(a)
            if len(a) < len(b):
                break
        a, b = b, a
    lead = a[-1]
    return [coeff / lead for coeff in a]


def _primitive(poly):
    """Clear denominators and content, with positive leading coefficient."""
    from fractions import Fraction
    from math import gcd

    values = [Fraction(c) for c in poly]
    den = 1
    for value in values:
        den = den * value.denominator // gcd(den, value.denominator)
    ints = [int(value * den) for value in values]
    content = 0
    for value in ints:
        content = gcd(content, abs(value))
    ints = [value // content for value in ints]
    if ints[-1] < 0:
        ints = [-value for value in ints]
    return ints


def _cyclotomic_power(v):
    """Y^{2^v} - 1 as a coefficient list."""
    poly = [0] * ((1 << v) + 1)
    poly[0] = -1
    poly[-1] = 1
    return poly


def odd_shift_parametric():
    """Odd-shift cofactor, its fibre identity, and the duplication product.

    The integral census repeats the conductors of the trace line, for every
    odd shift. With the rational gcd through v = 6 it runs in about eight
    seconds.
    """
    for M in (4, 8, 16, 32):
        w1, _, _ = _odd_w(M, 1)
        # s = 1 is -T.
        assert _poly_sub(w1, {key: -val for key, val in _lane_polynomial(M).items()}) == {}
        m = M // 2
        for s in range(1, M, 2):
            poly, p, q = _odd_w(M, s)
            assert (p - q) % 2 == 1
            scaled = _poly_scale_b(w1, p)
            remainder = {}
            for i in range(p):
                _poly_term(remainder, 2 * i + 1, p - 1 - i + m, 1)
                _poly_term(remainder, 2 * i + 1, p - 1 - i, -1)
            # W = b^p W_1 - (b^m - 1) R.
            assert _poly_sub(poly, _poly_sub(scaled, remainder)) == {}
            head = {}
            for (du, db), coeff in poly.items():
                if db != p or du >= M - 1:
                    _poly_term(head, du, db, coeff)
            # (b - u^2)(H + R) = (b^m - 1) u^{2p+1} - b^{p+1} u^{M-1} + b^p u.
            factor = {(0, 1): 1, (2, 0): -1}
            cleared = _poly_mul(factor, head)
            numer = {}
            _poly_term(numer, 2 * p + 1, m, 1)
            _poly_term(numer, 2 * p + 1, 0, -1)
            _poly_term(numer, M - 1, p + 1, -1)
            _poly_term(numer, 1, p, 1)
            assert _poly_sub(cleared, numer) == {}

    expected = {(4, 4): (3, 0), (8, 4): (21, 0), (16, 4): (105, 0),
                (4, 6): (3, 0), (8, 6): (21, 0), (16, 6): (105, 0),
                (4, 8): (3, 0), (8, 8): (21, 0)}
    for (M, level), count in expected.items():
        for s in range(1, M, 2):
            assert _odd_zero_count(M, s, level) == count

    mod = 65537
    zeta = pow(3, (mod - 1) // 32, mod)
    delta = 3
    samples = (1, 2, 3, zeta, pow(zeta, 5, mod), pow(zeta, 7, mod))
    for M in (4, 8, 16):
        alpha = zeta
        assert pow(alpha, M, mod) != pow(delta, M, mod)
        step = pow(zeta, 32 // M, mod)
        fibre = [alpha * pow(step, k, mod) % mod for k in range(M)]
        kept = [z for z in fibre if z != alpha and z != (-alpha) % mod]
        lam = _locator(kept + [delta], mod)
        b_val = pow(alpha * pow(delta, mod - 2, mod) % mod, 2, mod)
        for s in range(1, M, 2):
            A, B = _slices(lam, s, M)
            beta = pow(delta, M, mod)
            ell = [(A[j] + beta * B[j]) % mod for j in range(M)]
            acc = 0
            quot = []
            for coeff in reversed(ell):
                acc = (acc * delta + coeff) % mod
                quot.append(acc)
            assert quot[-1] == 0
            cofactor = list(reversed(quot[:-1]))
            scale = pow(delta, M + s - 2, mod)
            for u in samples:
                got = _horner(cofactor, delta * u % mod, mod)
                expect = scale * _eval_w(M, s, u, b_val, mod) % mod
                assert got == expect

    assert _dickson_product(8) == 8
    # An element of order exactly 2^t has phi_{t-2}(b) = 0 and phi_t(b) = 2.
    for t in range(2, 6):
        order = 1 << t
        unit = pow(zeta, 32 // order, mod)
        assert pow(unit, order, mod) == 1
        assert pow(unit, order // 2, mod) == mod - 1
        value = (unit + pow(unit, mod - 2, mod) + 1) % mod
        assert _eval_phi(t - 2, value, mod) == 0
        assert _eval_phi(t, value, mod) == 2
    return expected[(4, 4)][0], expected[(8, 4)][0], expected[(16, 4)][0]


def _eval_phi(v, value, mod):
    """phi_v(value), with phi_0 = Y - 1 and phi_{k+1} = phi_k^2 - 2."""
    current = (value - 1) % mod
    for _ in range(v):
        current = (current * current - 2) % mod
    return current


def _eval_w(M, s, u, b, mod):
    m = M // 2
    p = (s - 1) // 2
    q = m - 1 - p
    acc = 0
    for j in range(q):
        acc = (acc + pow(b, m - 1 - j, mod) * pow(u, s + 2 * j, mod)) % mod
    geometric = 0
    power = 1
    for _k in range(M - 1):
        geometric = (geometric + power) % mod
        power = power * u % mod
    acc = (acc - pow(b, p, mod) * geometric) % mod
    for i in range(p):
        acc = (acc + pow(b, p - 1 - i, mod) * pow(u, 2 * i + 1, mod)) % mod
    return acc


def _coeff_add(left, right):
    out = [0] * max(len(left), len(right))
    for i, value in enumerate(left):
        out[i] += value
    for i, value in enumerate(right):
        out[i] += value
    return _coeff_trim(out)


def _coeff_scale(poly, factor):
    return [factor * value for value in poly]


def _coeff_mul(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, value in enumerate(left):
        if value == 0:
            continue
        for j, other in enumerate(right):
            out[i + j] += value * other
    return _coeff_trim(out)


def _coeff_trim(poly):
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def _coeff_eval(poly, point):
    acc = 0
    for value in reversed(poly):
        acc = acc * point + value
    return acc


def _subst_double(poly):
    """Q(Y^2 - 2), low coefficients first."""
    acc = [1]
    result = [0]
    step = [-2, 0, 1]
    for value in poly:
        if value:
            result = _coeff_add(result, _coeff_scale(acc, value))
        acc = _coeff_mul(acc, step)
    return result


def _trace_polynomials(max_v):
    """Q_v for v = 2..max_v, with Q_2 = Y and Q_v = Q_{v-1}(Y^2 - 2)."""
    current = [0, 1]
    out = {2: current}
    for v in range(3, max_v + 1):
        current = _subst_double(current)
        out[v] = current
    return out


def _cyclotomic_from_trace(poly):
    """X^{deg} Q(X + X^{-1}) = sum_k a_k X^{deg-k} (X^2 + 1)^k."""
    degree = len(poly) - 1
    result = [0]
    for power, value in enumerate(poly):
        if value == 0:
            continue
        term = _coeff_scale(_pow_x2_plus_1(power), value)
        shifted = [0] * (degree - power) + term
        result = _coeff_add(result, shifted)
    return result


def _pow_x2_plus_1(power):
    acc = [1]
    step = [1, 0, 1]
    for _ in range(power):
        acc = _coeff_mul(acc, step)
    return acc


def _tonelli(value, prime):
    value %= prime
    if value == 0:
        return 0
    if pow(value, (prime - 1) // 2, prime) != 1:
        raise ValueError("not a square")
    shift = 0
    odd = prime - 1
    while odd % 2 == 0:
        odd //= 2
        shift += 1
    nonresidue = 2
    while pow(nonresidue, (prime - 1) // 2, prime) != prime - 1:
        nonresidue += 1
    level = shift
    seed = pow(nonresidue, odd, prime)
    root = pow(value, (odd + 1) // 2, prime)
    current = pow(value, odd, prime)
    while current != 1:
        probe = (current * current) % prime
        index = 1
        while probe != 1:
            probe = (probe * probe) % prime
            index += 1
        bridge = pow(seed, 1 << (level - index - 1), prime)
        root = (root * bridge) % prime
        seed = (bridge * bridge) % prime
        current = (current * seed) % prime
        level = index
    return root


def _sylow_generator(prime, valuation):
    nonresidue = 2
    while pow(nonresidue, (prime - 1) // 2, prime) != prime - 1:
        nonresidue += 1
    generator = pow(nonresidue, (prime - 1) // (1 << valuation), prime)
    return generator


def fold_unit():
    """Norm of the fold unit 1 + 2 cos(2π/2^v), and its scalar product.

    The trace polynomials are built through conductor 2^10, the cyclotomic
    identification through conductor 2^8, and the product in the scalar field
    through conductor 2^16. Runs in a few seconds.
    """
    left = _coeff_add(_coeff_mul([1, 1, 1], [1, 1, 1]), _coeff_scale([0, 0, 1], -1))
    right = _coeff_mul([1, 0, 1], _coeff_mul([1, 1], [1, 1]))
    assert left == right
    assert _coeff_mul([1, 1, 1], [1, -1, 1]) == [1, 0, 1, 0, 1]
    # (2u+1)u - (u^2+u+1) = u^2 - 1.
    derivative = _coeff_add(_coeff_mul([1, 2], [0, 1]), _coeff_scale([1, 1, 1], -1))
    assert derivative == [-1, 0, 1]
    # In characteristic 2 the fold factors coincide and the derivative is a square.
    assert [(c % 2) for c in [1, -1, 1]] == [1, 1, 1]
    assert [(c % 2) for c in [-1, 0, 1]] == [1, 0, 1]

    polynomials = _trace_polynomials(10)
    assert polynomials[3] == [-2, 0, 1]
    assert polynomials[4] == [2, 0, -4, 0, 1]
    for v, poly in polynomials.items():
        degree = len(poly) - 1
        assert degree == 1 << (v - 2)
        assert poly[-1] == 1
        assert _coeff_eval(poly, -1) == -1
        norm = ((-1) ** degree) * _coeff_eval(poly, -1)
        if v == 2:
            assert norm == 1
            assert _coeff_eval(poly, 0) == 0
        else:
            assert norm == -1
        if v >= 4:
            assert _coeff_eval(poly, 0) == 2
            assert _coeff_eval(poly, -2) == 2
            assert _coeff_eval(poly, 2) == 2
    assert _coeff_eval(polynomials[3], 0) == -2
    assert _coeff_eval(polynomials[3], -2) == 2

    for v in range(2, 9):
        lifted = _cyclotomic_from_trace(polynomials[v])
        expect = [0] * ((1 << (v - 1)) + 1)
        expect[0] = 1
        expect[-1] = 1
        assert lifted == expect

    # The partial binary product has quadratic coefficient (1 - 4^{-n})/6,
    # which tends to 1/6. The cleared geometric sum is (4^n - 1)/3.
    for n in range(1, 9):
        total = sum(4 ** (n - k) for k in range(1, n + 1))
        assert 3 * total == 4 ** n - 1

    prime = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
    assert prime % 2 == 1
    assert prime % (1 << 33) == 1 + (1 << 32)
    root_two = _tonelli(2, prime)
    assert (root_two * root_two) % prime == 2
    for sign in (root_two, (-root_two) % prime):
        eta = (1 + sign) % prime
        assert (eta * eta - 2 * eta - 1) % prime == 0
        assert pow(eta, 1 << 32, prime) != 1

    generator = _sylow_generator(prime, 32)
    assert pow(generator, 1 << 32, prime) == 1
    assert pow(generator, 1 << 31, prime) == prime - 1
    for v in range(3, 17):
        zeta = pow(generator, 1 << (32 - v), prime)
        step = pow(zeta, 2, prime)
        element = zeta
        product = 1
        for _ in range(1 << (v - 2)):
            inverse = pow(element, prime - 2, prime)
            product = product * ((element + inverse + 1) % prime) % prime
            element = element * step % prime
        assert product == prime - 1
    return -1


def _trim(poly):
    poly = list(poly)
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def _poly_pow(base, exponent):
    acc = [1]
    step = list(base)
    while exponent:
        if exponent & 1:
            out = [0] * (len(acc) + len(step) - 1)
            for i, left in enumerate(acc):
                for j, right in enumerate(step):
                    out[i + j] += left * right
            acc = out
        exponent >>= 1
        if exponent:
            out = [0] * (2 * len(step) - 1)
            for i, left in enumerate(step):
                for j, right in enumerate(step):
                    out[i + j] += left * right
            step = out
    return acc


def _exact_div(poly, divisor):
    poly = list(poly)
    degree = len(poly) - len(divisor)
    quot = [0] * (degree + 1)
    for k in range(degree, -1, -1):
        lead = poly[k + len(divisor) - 1] // divisor[-1]
        quot[k] = lead
        for i, coeff in enumerate(divisor):
            poly[k + i] -= lead * coeff
    assert all(coeff == 0 for coeff in poly)
    return quot


def _resultant(left, right):
    from fractions import Fraction

    first = _trim([Fraction(c) for c in left])
    second = _trim([Fraction(c) for c in right])
    extra = Fraction(1)
    while True:
        first = _trim(first)
        second = _trim(second)
        deg_a, deg_b = len(first) - 1, len(second) - 1
        if deg_b > deg_a:
            first, second = second, first
            if deg_a * deg_b % 2:
                extra = -extra
            continue
        if deg_b == 0:
            value = extra * (second[0] ** deg_a)
            assert value.denominator == 1
            return int(value)
        remainder = first[:]
        while len(remainder) - 1 >= deg_b:
            shift = len(remainder) - 1 - deg_b
            lead = remainder[-1] / second[-1]
            for i, coeff in enumerate(second):
                remainder[i + shift] -= lead * coeff
            remainder = _trim(remainder)
            if len(remainder) == 1 and remainder[0] == 0:
                return 0
        deg_r = len(remainder) - 1
        extra *= second[-1] ** (deg_a - deg_r)
        if deg_a * deg_b % 2:
            extra = -extra
        first, second = second, remainder


def _lucas_shifted(conductor_log):
    half = 1 << (conductor_log - 2)
    sequence = [1, 2]
    length = 1
    while length < half:
        square = _poly_pow(sequence, 2)
        monomial = [0] * (2 * length) + [2]
        width = max(len(square), len(monomial))
        square += [0] * (width - len(square))
        monomial += [0] * (width - len(monomial))
        sequence = [a - b for a, b in zip(square, monomial)]
        length *= 2
    psi = [0] * (2 * half + 1)
    psi[0] = 1
    psi[2 * half] = 1
    for i, coeff in enumerate(sequence):
        psi[i] += coeff
    shifted = [0] * len(psi)
    power = [1]
    for coeff in psi:
        for j, term in enumerate(power):
            shifted[j] += coeff * term
        nxt = [0] * (len(power) + 1)
        for j, term in enumerate(power):
            nxt[j] -= term
            nxt[j + 1] += term
        power = nxt
    return _trim(shifted)


def _orbit_poly(conductor_log):
    degree = 1 << (conductor_log - 1)
    modulus = 2 * degree

    def place(target, exponent, scale=1):
        exponent %= modulus
        if exponent < degree:
            target[exponent] += scale
        else:
            target[exponent - degree] -= scale

    def mul(left, right):
        red = [0] * degree
        for i, x in enumerate(left):
            if x == 0:
                continue
            for j, y in enumerate(right):
                if y == 0:
                    continue
                index = i + j
                if index < degree:
                    red[index] += x * y
                else:
                    red[index - degree] -= x * y
        return red

    zero = [0] * degree
    one = [1] + [0] * (degree - 1)
    product = [one]
    for odd in range(1, modulus, 2):
        gamma = [0] * degree
        place(gamma, 0, 1)
        place(gamma, odd, 1)
        place(gamma, 2 * odd, 1)
        nxt = [zero[:] for _ in range(len(product) + 1)]
        for i, coeff in enumerate(product):
            nxt[i + 1] = [a + b for a, b in zip(nxt[i + 1], coeff)]
            mixed = mul(coeff, gamma)
            nxt[i] = [a - b for a, b in zip(nxt[i], mixed)]
        product = nxt
    integers = []
    for coeff in product:
        assert all(entry == 0 for entry in coeff[1:])
        integers.append(coeff[0])
    return _trim(integers)


def _poly_gcd(left, right):
    from fractions import Fraction

    first = _trim([Fraction(c) for c in left])
    second = _trim([Fraction(c) for c in right])
    while not (len(second) == 1 and second[0] == 0):
        first = _trim(first)
        second = _trim(second)
        if len(second) > len(first):
            first, second = second, first
            continue
        deg_b = len(second) - 1
        while len(first) - 1 >= deg_b and not (len(first) == 1 and first[0] == 0):
            shift = len(first) - 1 - deg_b
            lead = first[-1] / second[-1]
            for i, coeff in enumerate(second):
                first[i + shift] -= lead * coeff
            first = _trim(first)
        first, second = second, first
    scale = first[-1]
    return _trim([int(c / scale) for c in first])


def _cofactor_resultant(level):
    order = 1 << level
    powered = _poly_pow([1, 1, 1], order)
    powered[0] -= 1
    quotient = _exact_div(powered, [1, 1, 1, 1])
    assert _poly_gcd(quotient, [1, 1, 1, 1]) == [1]
    assert _resultant(quotient, [1, 1, 1, 1]) == 5 * (1 << (3 * level - 4))
    cyclotomic = [-1] + [0] * (order - 1) + [1]
    return _resultant(quotient, cyclotomic)


def syn_anti_prime():
    """H-component identities, the Lucas polynomial, and the cofactor resultant.

    The orbit comparison runs through conductor 2^6, the resultant through
    conductor 2^6, and the Phi_12 census over the forty primes below 2^50.
    Runs in under a minute.
    """
    assert _coeff_mul([1, 1, 1], [1, -1, 1]) == [1, 0, 1, 0, 1]
    assert _lucas_shifted(2) == [1, 0, 1]
    assert _lucas_shifted(3) == [1, -4, 8, -4, 1]
    for conductor_log in range(2, 7):
        assert _lucas_shifted(conductor_log) == _orbit_poly(conductor_log)
        poly = _lucas_shifted(conductor_log)
        derivative = [i * poly[i] for i in range(1, len(poly))]
        assert _poly_gcd(poly, derivative) == [1]

    # At order 2 the factor Y^2+1 does not divide the numerator.
    square = _poly_pow([1, 1, 1], 2)
    square[0] -= 1
    try:
        _exact_div(square, [1, 1, 1, 1])
    except AssertionError:
        pass
    else:
        raise AssertionError("order 2 should keep a larger gcd")

    for level in range(2, 7):
        order = 1 << level
        powered = _poly_pow([1, 1, 1], order)
        powered[0] -= 1
        quotient = _exact_div(powered, [1, 1, 1, 1])
        real = 0
        imag = 0
        for degree, coeff in enumerate(quotient):
            slot = degree % 4
            if slot == 0:
                real += coeff
            elif slot == 1:
                imag += coeff
            elif slot == 2:
                real -= coeff
            else:
                imag -= coeff
        assert real == -(1 << (level - 2)) * 3
        assert imag == -(1 << (level - 2))
        assert sum((-1) ** k * quotient[k] for k in range(len(quotient))) == -(1 << (level - 1))

    factors = {
        2: {2: 4, 5: 2},
        3: {2: 19, 3: 4, 5: 2, 41: 1},
        4: {2: 52, 3: 4, 5: 2, 17: 13, 41: 1, 113: 2, 193: 1},
        5: {
            2: 121, 3: 4, 5: 2, 17: 13, 41: 1, 97: 8, 113: 2, 193: 5,
            257: 4, 449: 2, 577: 4, 641: 6, 673: 2, 929: 2, 1217: 2,
            2113: 2, 32993: 2, 21523361: 1,
        },
    }
    previous = None
    for level, factor in factors.items():
        value = _cofactor_resultant(level)
        assert value < 0
        absolute = -value
        for prime, exponent in factor.items():
            absolute //= prime ** exponent
        assert absolute == 1
        assert _v2(-value) == 9 * (1 << (level - 1)) - 3 * level - 8
        if previous is not None:
            assert (-value) % (-previous) == 0
            ratio = (-value) // (-previous)
            odd = ratio
            while odd % 2 == 0:
                odd //= 2
            assert odd > 1
        previous = value
    level_six = _cofactor_resultant(6)
    assert level_six < 0 and (-level_six).bit_length() == 2295

    # Even solutions of f(k)+f(k+8)=f(2k) on Z/16Z, values in Q.
    from fractions import Fraction

    width = 15
    rows = []
    for k in range(1, 8):
        row = [Fraction(0)] * width
        row[k - 1] += 1
        row[(k + 8) % 16 - 1] += 1
        row[(2 * k) % 16 - 1] -= 1
        rows.append(row)
    for k in range(1, 16):
        row = [Fraction(0)] * width
        row[k - 1] += 1
        row[(16 - k) % 16 - 1] -= 1
        rows.append(row)
    rank = 0
    for pivot_col in range(width):
        source = None
        for i in range(rank, len(rows)):
            if rows[i][pivot_col] != 0:
                source = i
                break
        if source is None:
            continue
        rows[rank], rows[source] = rows[source], rows[rank]
        scale = rows[rank][pivot_col]
        rows[rank] = [entry / scale for entry in rows[rank]]
        for i, other in enumerate(rows):
            if i != rank and other[pivot_col] != 0:
                factor = other[pivot_col]
                rows[i] = [a - factor * b for a, b in zip(other, rows[rank])]
        rank += 1
    assert width - rank == 4

    prime = 241
    order = 16
    kappa = (prime - 1) // order
    generator = pow(7, kappa, prime)
    assert pow(generator, order // 2, prime) == prime - 1
    element = generator
    logs = {}
    for k in range(1, order):
        delta = pow((1 - element) % prime, order, prime)
        logs[k] = delta
        element = element * generator % prime
    for k in range(1, 8):
        assert logs[k] * logs[(k + 8) % order] % prime == logs[(2 * k) % order]
        assert logs[k] == logs[(-k) % order]
    element = generator
    exotic = 0
    for k in range(1, order):
        syn = (1 + element + element * element) % prime
        ratio = pow((1 - pow(element, 3, prime)) % prime, order, prime)
        ratio = ratio * pow(pow((1 - element) % prime, order, prime), prime - 2, prime) % prime
        assert pow(syn, order, prime) == ratio
        if pow(syn, order, prime) == 1 and pow(element, 4, prime) != 1:
            exotic += 1
        element = element * generator % prime
    assert exotic == 0
    product = 1
    element = generator
    for _ in range(order):
        if element != prime - 1:
            product = product * ((1 + element) % prime) % prime
        element = element * generator % prime
    assert product == order % prime

    field = 65537
    witness = 3
    value = (1 + witness + witness * witness) % field
    assert value == 13
    sylow = 1 << 16
    assert pow(witness, sylow, field) == 1
    assert pow(value, sylow, field) == 1
    assert pow(witness, 4, field) != 1

    scalar = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
    assert pow(2, 1 << 37, scalar) != 1
    root = _sylow_generator(scalar, 32)
    small = pow(root, 1 << (32 - 8), scalar)
    product = 1
    element = small
    subgroup = 1 << 8
    for _ in range(subgroup):
        if element != scalar - 1:
            product = product * ((1 + element) % scalar) % scalar
        element = element * small % scalar
    assert product == subgroup % scalar

    def valuation(number):
        power = 0
        while number % 2 == 0:
            number //= 2
            power += 1
        return power

    def prime_p(number):
        if number < 2:
            return False
        if number % 2 == 0:
            return number == 2
        d = 3
        while d * d <= number:
            if number % d == 0:
                return False
            d += 2
        return True

    expectation = 0.0
    found = 0
    for shift in range(2, 10):
        odd = 1
        while odd < 80:
            parameter = -(1 << shift) * odd
            candidate = parameter ** 4 - parameter * parameter + 1
            odd += 2
            if candidate.bit_length() > 50 or not prime_p(candidate):
                continue
            level = valuation(candidate - 1)
            if level > 18:
                continue
            order_n = 1 << level
            found += 1
            expectation += (order_n * order_n) / candidate
            base_root = None
            for base in range(2, 40):
                zeta = pow(base, (candidate - 1) // order_n, candidate)
                if pow(zeta, order_n // 2, candidate) == candidate - 1:
                    base_root = zeta
                    break
            assert base_root is not None
            element = base_root
            exotic = 0
            distance = 0
            for _ in range(order_n):
                if element != 1:
                    alpha = (1 + element + element * element) % candidate
                    if pow(alpha, order_n, candidate) == 1 and pow(element, 4, candidate) != 1:
                        exotic += 1
                    if element != candidate - 1 and pow((1 + element) % candidate, order_n, candidate) == 1:
                        distance += 1
                element = element * base_root % candidate
            assert exotic == 0 and distance == 0
    assert found == 40 and 1.0 < expectation < 1.2
    return -1


def _v2(number):
    power = 0
    while number % 2 == 0:
        number //= 2
        power += 1
    return power


def _norm_poly(coeffs, prime):
    coeffs = [c % prime for c in coeffs]
    while coeffs and coeffs[-1] == 0:
        coeffs.pop()
    return coeffs


def _divmod_poly(left, right, prime):
    left = _norm_poly(left, prime)
    right = _norm_poly(right, prime)
    inverse = pow(right[-1], prime - 2, prime)
    while len(left) >= len(right) and left:
        coef = left[-1] * inverse % prime
        shift = len(left) - len(right)
        for index, value in enumerate(right):
            left[index + shift] = (left[index + shift] - coef * value) % prime
        left.pop()
        left = _norm_poly(left, prime)
    return left


def _gcd_poly(left, right, prime):
    left = _norm_poly(left, prime)
    right = _norm_poly(right, prime)
    while right:
        left, right = right, _divmod_poly(left, right, prime)
    return left


def _x_power_mod(exp, poly, prime):
    acc = [1]
    base = [0, 1]
    while exp:
        if exp & 1:
            acc = _divmod_poly(_mul_plain(acc, base, prime), poly, prime)
        base = _divmod_poly(_mul_plain(base, base, prime), poly, prime)
        exp >>= 1
    return acc


def _mul_plain(left, right, prime):
    red = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        if x % prime == 0:
            continue
        for j, y in enumerate(right):
            if y % prime:
                red[i + j] = (red[i + j] + x * y) % prime
    return red


def _sylow_gcd_degree(coeffs, prime):
    poly = _norm_poly(coeffs, prime)
    power = _x_power_mod(1 << 32, poly, prime)
    if not power:
        difference = [prime - 1]
    else:
        difference = power[:]
        difference[0] = (difference[0] - 1) % prime
    common = _gcd_poly(poly, difference, prime)
    return len(common) - 1 if common else 0


def _place(length, exp, coef, acc):
    exp %= 2 * length
    if exp < length:
        acc[exp] += coef
    else:
        acc[exp - length] -= coef


def _square_mass(acc):
    return sum(value * value for value in acc)


def _even_vector(s, m):
    acc = [0] * m
    for exp, coef in ((0, 1), (1, 1), (2, 1), (s, -2), (s + 1, -2), (2 * s, 1)):
        _place(m, exp, coef, acc)
    return acc


def _odd_vector(s, m):
    acc = [0] * m
    for exp, coef in ((0, 1), (1, 1), (2, 1), (s + 1, 2), (2 * s + 1, -1)):
        _place(m, exp, coef, acc)
    return acc


def _ring_mul(left, right):
    degree = len(left)
    red = [0] * degree
    for i, x in enumerate(left):
        if not x:
            continue
        for j, y in enumerate(right):
            if not y:
                continue
            k = i + j
            if k < degree:
                red[k] += x * y
            else:
                red[k - degree] -= x * y
    return red


def _relative_norm(vec):
    degree = len(vec)
    image = [0] * degree
    for index, coef in enumerate(vec):
        _place(degree, index, coef if index % 2 == 0 else -coef, image)
    product = _ring_mul(vec, image)
    half = degree // 2
    return [product[2 * j] for j in range(half)]


def _primitive_mass(vec):
    from math import gcd
    content = 0
    for value in vec:
        content = gcd(content, abs(value))
    if content == 0:
        return 0, 0
    return content, sum((value // content) ** 2 for value in vec)


def trit_fold():
    """Square-mass of the fold zeta |-> -zeta, and the charge on the cycle."""
    scalar = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
    # (-63/r) = -1 by reciprocity: r ≡ 1 (mod 4), r ≡ 3 (mod 7), and 3 is not a square mod 7.
    assert scalar % 4 == 1 and scalar % 7 == 3
    assert all(i * i % 7 != 3 for i in range(7))
    assert pow(-63 % scalar, (scalar - 1) // 2, scalar) == scalar - 1
    # The two mass-26 vectors norm to quadratics of this discriminant, so neither has a scalar root.
    assert _sylow_gcd_degree([16, -1, 1], scalar) == 0
    assert _sylow_gcd_degree([1, -1, 16], scalar) == 0
    # Controls: 1 and i lie in the Sylow, and 2 does not.
    assert _sylow_gcd_degree([-1, 1], scalar) == 1
    assert _sylow_gcd_degree([1, 0, 1], scalar) == 2
    assert _sylow_gcd_degree([-2, 1], scalar) == 0
    # The two mass-16 vectors.
    assert _sylow_gcd_degree([1, 2, 3, 1, 1], scalar) == 0
    assert _sylow_gcd_degree([1, 1, 3, 2, 1], scalar) == 0
    # Square-mass 12 is under the degree-128 gate and over the degree-256 gate.
    assert 3 ** 256 < scalar * scalar < 4 ** 256
    assert 12 < 15 and 12 > 4 and 26 > 16 and 26 < 249 and 258 > 250

    for m in (8, 16, 32, 64, 128, 256, 1024):
        heavy = {}
        for s in range(2 * m):
            even = _even_vector(s, m)
            odd = _odd_vector(s, m)
            even_mass = _square_mass(even)
            odd_mass = _square_mass(odd)
            assert even_mass <= 26 and odd_mass <= 12
            if even_mass > 12:
                heavy[s] = (even_mass, tuple(c for c in even if c))
            else:
                assert odd_mass <= 12
        assert heavy[m][0] == 26 and heavy[m + 1][0] == 26
        assert heavy[m - 1][0] == 16 and heavy[m + 2][0] == 16
        assert list(heavy) == [m - 1, m, m + 1, m + 2]
        assert _even_vector(m, m)[:3] == [4, 3, 1]
        assert _even_vector(m + 1, m)[:3] == [1, 3, 4]
        assert _even_vector(m + 2, m)[:5] == [1, 1, 3, 2, 1]
        # s = m - 1 is associate to 1 + 2w + 3w^2 + w^3 + w^4.
        cleared = [0] * m
        for exp, coef in ((0, 3), (1, 1), (2, 1), (m - 2, -1), (m - 1, -2)):
            _place(m, exp, coef, cleared)
        unit = [0] * m
        _place(m, 2, 1, unit)
        folded = _ring_mul(unit, cleared)
        assert folded[:5] == [1, 2, 3, 1, 1] and all(value == 0 for value in folded[5:])
    # The twelve even and eight odd reductions, at one degree large enough that the residues are distinct.
    m = 64
    expected_even = {
        0: {1: -1, 2: 1},
        1: {0: 1, 1: -1},
        2: {0: 1, 1: 1, 2: -1, 3: -2, 4: 1},
        m // 2: {1: 1, 2: 1, m // 2: -2, m // 2 + 1: -2},
        m // 2 + 1: {0: 1, 1: 1, m // 2 + 1: -2, m // 2 + 2: -2},
        m - 1: {0: 3, 1: 1, 2: 1, m - 2: -1, m - 1: -2},
        m: {0: 4, 1: 3, 2: 1},
        m + 1: {0: 1, 1: 3, 2: 4},
        m + 2: {0: 1, 1: 1, 2: 3, 3: 2, 4: 1},
        3 * m // 2: {1: 1, 2: 1, m // 2: 2, m // 2 + 1: 2},
        3 * m // 2 + 1: {0: 1, 1: 1, m // 2 + 1: 2, m // 2 + 2: 2},
        2 * m - 1: {0: -1, 1: 1, 2: 1, m - 2: -1, m - 1: 2},
    }
    for s, support in expected_even.items():
        vector = _even_vector(s, m)
        assert {i: c for i, c in enumerate(vector) if c} == support
    expected_odd = {
        0: {0: 1, 1: 2, 2: 1},
        1: {0: 1, 1: 1, 2: 3, 3: -1},
        m // 2: {0: 1, 1: 2, 2: 1, m // 2 + 1: 2},
        m - 1: {0: -1, 1: 1, 2: 1, m - 1: 1},
        m: {0: 1, 1: -2, 2: 1},
        m + 1: {0: 1, 1: 1, 2: -1, 3: -1},
        3 * m // 2: {0: 1, 1: 2, 2: 1, m // 2 + 1: -2},
        2 * m - 1: {0: 3, 1: 1, 2: 1, m - 1: 1},
    }
    for s, support in expected_odd.items():
        vector = _odd_vector(s, m)
        assert {i: c for i, c in enumerate(vector) if c} == support

    # The product (syn - b)(anti - sigma b) equals the closed form, through degree 32.
    for m in (8, 16, 32):
        for s in range(2 * m):
            degree = 2 * m
            left = [0] * degree
            right = [0] * degree
            for exp, coef in ((0, 1), (1, 1), (2, 1), (2 * s, -1)):
                _place(degree, exp, coef, left)
            # sigma(zeta^{2s}) = zeta^{2s}.
            for exp, coef in ((0, 1), (1, -1), (2, 1), (2 * s, -1)):
                _place(degree, exp, coef, right)
            product = _ring_mul(left, right)
            assert all(product[i] == 0 for i in range(1, degree, 2))
            assert [product[2 * j] for j in range(m)] == _even_vector(s, m)
            left = [0] * degree
            right = [0] * degree
            t = 2 * s + 1
            for exp, coef in ((0, 1), (1, 1), (2, 1), (t, -1)):
                _place(degree, exp, coef, left)
            # sigma(zeta^t) = -zeta^t, so the second factor adds +zeta^t.
            for exp, coef in ((0, 1), (1, -1), (2, 1), (t, 1)):
                _place(degree, exp, coef, right)
            product = _ring_mul(left, right)
            assert [product[2 * j] for j in range(m)] == _odd_vector(s, m)

    from collections import Counter
    for degree in (64, 128, 256):
        second = Counter()
        third = Counter()
        for t in range(2 * degree):
            vec = [0] * degree
            for exp, coef in ((0, 1), (1, 1), (2, 1), (t, -1)):
                _place(degree, exp, coef, vec)
            once = _relative_norm(vec)
            twice = _relative_norm(once)
            content, mass = _primitive_mass(twice)
            assert content == 1
            second[mass] += 1
            content, mass = _primitive_mass(_relative_norm(twice))
            assert content == 1
            third[mass] += 1
        assert max(second) == 258 and second[258] == 2
        assert all(mass == 258 or mass < 249 for mass in second)
        assert sum(count for mass, count in second.items() if mass < 16) == 4
        assert {mass for mass in third if mass < 249} == {2, 6, 20}
        assert sum(count for mass, count in third.items() if mass < 249) == 6
        assert max(third) == 66498

    # Laplacian of d(n-d) on the cycle, and the mean-zero potential at the origin.
    for n in (8, 16, 32, 128):
        phi = [d * (n - d) for d in range(n)]
        lap = []
        for d in range(n):
            lap.append(2 * phi[d] - phi[(d + 1) % n] - phi[(d - 1) % n])
        assert lap[0] == -2 * (n - 1)
        assert all(value == 2 for value in lap[1:])
        assert sum(phi) == n * (n * n - 1) // 6
    # G(0) = (n^2 - 1)/(12n) = 5461/512 at n = 128, under the sub-Planck gate.
    assert (128 * 128 - 1) * 512 == 5461 * 12 * 128
    assert 5461 < 15 * 512
    return 26


def main():
    a5, m5, b5 = scan_prime(5, 11)
    a6, m6, b6 = scan_prime(6, 7)
    a7, m7, b7 = scan_prime(7, 11)
    assert (a5, m5, b5) == (100, 150, 7), (a5, m5, b5)
    assert (a6, m6, b6) == (90, 0, 9), (a6, m6, b6)
    assert m7 == 0 and b7 == 11 and a7 > 0, (a7, m7, b7)
    att8, b8 = scan_gf8(5)
    assert b8 == 7 and att8 > 0

    assert eval_rank(3, 5) == (3, 3, 6)
    assert eval_rank(4, 5)[1] == 0
    assert eval_rank(5, 7)[1] == 0
    assert eval_rank(6, 7)[1] == 0

    sizes, bound, full = hankel_sizes(6, 2, 7)
    assert bound in sizes and full in sizes
    assert not any(bound < s < full for s in sizes), sizes
    witness = explicit_hankel(6, 7, (1, 2, 5, 5), (0, 1, 2, 5))
    assert len(witness) == bound
    assert two_star_pair(witness, 6) is not None
    proportional = explicit_hankel(6, 7, (1, 2, 5, 5), (1, 2, 5, 5))
    assert len(proportional) == full

    print("equality", (a5, m5, b5), (a6, m6, b6), (a7, m7, b7), "F8 attain", att8)
    print("radical kernels", eval_rank(3, 5), eval_rank(4, 5))
    print("hankel sizes", sorted(sizes), "witness pair", two_star_pair(witness, 6))
    print("meeting images", meeting_derivative())
    print("chord images", symmetry_and_coincidence()[0])
    print("smooth fibre", smooth_fibre())
    print("prime unbalance", prime_unbalance())
    print("mirror line", smooth_quotient_line())
    print("planck scale", planck_scale())
    print("faithful transport", faithful_transport())
    print("parametric shift", parametric_shift())
    print("butterfly cofactor", butterfly_cofactor())
    print("trace line", trace_line())
    print("odd shift", odd_shift_parametric())
    print("fold unit", fold_unit())
    print("syn anti", syn_anti_prime())
    print("trit fold", trit_fold())
    print("the prize is not proved")


if __name__ == "__main__":
    main()
