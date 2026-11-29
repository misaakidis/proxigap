"""Working note FOLD_KERNEL_HORIZON section 96 (aaaa); round note section 271.

The smooth domain and the prime read one matrix. Its rows are the locators of
disjoint d-subsets of mu_N, with coefficients in Z[zeta_N]. The 3x3 minors
vanish in that ring exactly for the integral pencils (cosets of a power, free
orbits of a reflection). They vanish at a prime ideal exactly when the same
exponent sets are fibres of a rational map over the residue field.

Claims checked exactly:
[P] For the binomial splitting (x+beta)^d = P + beta Q, beta^2 = alpha, the
    Wronskian P'Q - PQ' equals d (x^2 - alpha)^{d-1}, as a polynomial identity
    in Z[alpha][x], for every degree from 1 through 12.
[P] A fibre of X^M + X^{-M} has locator X^{2M} - t X^M + 1, in the Z-span of
    X^{2M}+1 and X^M. A coset of a subgroup of order d has locator X^d - zeta^{da}.
    In both cases every 3x3 minor is the zero element of Z[zeta_N]. Checked on
    the three order-4 cosets in mu_16, and on the three fibres of X^2 + X^{-2}
    through zeta, zeta^2 and zeta^3, whose locators equal X^4 - t X^2 + 1.
[P] Entrywise zeta |-> zeta^{-1} sends the locator of a set to the locator of
    the inverted set. Checked on the four standard degree-3 fibres in mu_16.
[T] Standard R_3 over F_17 places four fibres in mu_16. Every one of the 16
    minors is nonzero, the gcd of the absolute norms is 2^10 * 17^2, and each
    minor has 17-adic valuation 1 at the embeddings zeta |-> z and zeta |-> z^{-1}
    and valuation 0 at the other six embeddings, computed modulo 17^3.
    The same count with the normalized matrix (0, 1, 1, 7) is the maximum,
    n' = 5, above the uniqueness line 21/6. Twenty of the forty minors vanish
    because every fibre has exponent sum 11; the other twenty have gcd of norms
    2^6 * 17^2 and valuation exactly 1 at that same conjugate pair.
[T] The normalized matrix (0, 1, 1, 6) over F_41 places three fibres of R_3 in
    one image of mu_20, and three is the maximum. The four minors are nonzero,
    the gcd of the absolute norms is 41^2, and the minimum valuation at each of
    the two conjugate embeddings is 1 (one minor on each side reaches 2). No
    other embedding above 41 divides every minor. Here 3 lies under 25/6.
[T] The binomial map of degree 4 with alpha = 1 is conjugate over F_17 to X^4,
    since 1 is a square. Three of its fibres lie in mu_16. The gcd of the norms
    of the nonzero minors is 2^14 * 17^2, and every nonzero minor has valuation
    exactly 1 at the same conjugate pair and 0 at the other embeddings. The
    unconjugated cosets of X^4 have minors equal to 0.
Runtime about a second.
The prize is not proved.
"""

from math import gcd


def trim(a):
    a = a[:]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def poly_add(a, b):
    if len(a) < len(b):
        a, b = b, a
    out = a[:]
    for i, c in enumerate(b):
        out[i] += c
    return trim(out)


def poly_neg(a):
    return trim([-c for c in a])


def poly_mul(a, b):
    if not a or not b:
        return [0]
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def poly_mod(a, mod):
    a = trim(a[:])
    deg = len(mod) - 1
    while len(a) - 1 >= deg:
        coef = a[-1]
        shift = len(a) - 1 - deg
        if coef:
            for i, c in enumerate(mod):
                a[shift + i] -= coef * c
        a.pop()
        a = trim(a)
    return a


def poly_mul_mod(a, b, mod):
    return poly_mod(poly_mul(a, b), mod)


def poly_pow_mod(base, exp, mod):
    out = [1]
    b = trim(base[:])
    e = exp
    while e:
        if e & 1:
            out = poly_mul_mod(out, b, mod)
        b = poly_mul_mod(b, b, mod)
        e >>= 1
    return out


def eval_at(poly, tau, modulus):
    acc = 0
    for c in reversed(poly):
        acc = (acc * tau + c) % modulus
    return acc


def eval_poly_at_poly(poly, point, mod):
    acc = [0]
    for c in reversed(poly):
        acc = poly_mul_mod(acc, point, mod)
        acc = poly_add(acc, [c])
    return poly_mod(acc, mod)


def det_int(matrix):
    from fractions import Fraction
    A = [[Fraction(x) for x in row] for row in matrix]
    n = len(A)
    sign = 1
    for k in range(n):
        piv = None
        for i in range(k, n):
            if A[i][k] != 0:
                piv = i
                break
        if piv is None:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if factor == 0:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
    result = Fraction(sign)
    for i in range(n):
        result *= A[i][i]
    assert result.denominator == 1
    return int(result)


def resultant(f, g):
    f, g = trim(f), trim(g)
    if not f or not g:
        return 0
    n, m = len(f) - 1, len(g) - 1
    size = n + m
    M = [[0] * size for _ in range(size)]
    for i in range(m):
        for j in range(n + 1):
            M[i][i + j] = f[j]
    for i in range(n):
        for j in range(m + 1):
            M[m + i][i + j] = g[j]
    return det_int(M)


def det3(rows, cols, mod):
    A = [[rows[i][cols[j]] for j in range(3)] for i in range(3)]
    term = lambda p, q: poly_mul_mod(A[1][p], A[2][q], mod)
    c0 = poly_mul_mod(A[0][0], poly_add(term(1, 2), poly_neg(term(2, 1))), mod)
    c1 = poly_mul_mod(A[0][1], poly_add(term(0, 2), poly_neg(term(2, 0))), mod)
    c2 = poly_mul_mod(A[0][2], poly_add(term(0, 1), poly_neg(term(1, 0))), mod)
    return poly_mod(poly_add(c0, poly_add(poly_neg(c1), c2)), mod)


def minors(rows, mod):
    width = len(rows[0])
    out = []
    idx = range(len(rows))
    from itertools import combinations
    for trip in combinations(idx, 3):
        R = [rows[i] for i in trip]
        for cols in combinations(range(width), 3):
            out.append(det3(R, cols, mod))
    return out


def locator(exps, mod):
    acc = {0: [1]}
    for e in exps:
        ze = poly_pow_mod([0, 1], e, mod)
        nxt = {}
        for deg, coeff in acc.items():
            nxt[deg + 1] = poly_add(nxt.get(deg + 1, [0]), coeff)
            nxt[deg] = poly_add(nxt.get(deg, [0]), poly_neg(poly_mul_mod(coeff, ze, mod)))
        acc = {k: poly_mod(v, mod) for k, v in nxt.items()}
    top = max(acc)
    return [poly_mod(acc.get(i, [0]), mod) for i in range(top + 1)]


def is_zero(poly):
    return poly == [0] or poly == []


def vp(n, p):
    if n == 0:
        return 10 ** 9
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def teichmuller(omega, N, p, k):
    mod = p ** k
    tau = omega % p
    for _ in range(k + 2):
        f = (pow(tau, N, mod) - 1) % mod
        df = (N * pow(tau, N - 1, mod)) % mod
        tau = (tau - f * pow(df, -1, mod)) % mod
    assert pow(tau, N, mod) == 1 and tau % p == omega % p
    return tau


def primitive_root(p):
    n = p - 1
    fac, m, q = [], n, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    return next(c for c in range(1, p) if all(pow(c, (p - 1) // qq, p) != 1 for qq in fac))


def nth_root(p, N):
    return pow(primitive_root(p), (p - 1) // N, p)


def nonsquare(p):
    return next(a for a in range(1, p) if pow(a, (p - 1) // 2, p) == p - 1)


def binom(n, k):
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def redei_coeffs(d, alpha, p=None):
    P = [0] * (d + 1)
    Q = [0] * d
    for i in range(d // 2 + 1):
        P[d - 2 * i] = binom(d, 2 * i) * alpha ** i
    for i in range((d - 1) // 2 + 1):
        Q[d - 2 * i - 1] = binom(d, 2 * i + 1) * alpha ** i
    if p is not None:
        P = [c % p for c in P]
        Q = [c % p for c in Q]
    return P, Q


def wronskian_ok(d):
    """P, Q in Z[alpha][x], stored as dicts (i, j) -> coeff of x^i alpha^j."""
    P, Q = {}, {}
    for i in range(d // 2 + 1):
        P[(d - 2 * i, i)] = binom(d, 2 * i)
    for i in range((d - 1) // 2 + 1):
        Q[(d - 2 * i - 1, i)] = binom(d, 2 * i + 1)

    def deriv(A):
        out = {}
        for (i, j), c in A.items():
            if i:
                out[(i - 1, j)] = out.get((i - 1, j), 0) + c * i
        return out

    def mul(A, B):
        out = {}
        for (i, j), c in A.items():
            for (k, l), e in B.items():
                out[(i + k, j + l)] = out.get((i + k, j + l), 0) + c * e
        return out

    def sub(A, B):
        out = A.copy()
        for key, c in B.items():
            out[key] = out.get(key, 0) - c
        return {k: v for k, v in out.items() if v}

    W = sub(mul(deriv(P), Q), mul(P, deriv(Q)))
    # d (x^2 - alpha)^{d-1}
    acc = {(0, 0): d}
    for _ in range(d - 1):
        nxt = {}
        for (i, j), c in acc.items():
            nxt[(i + 2, j)] = nxt.get((i + 2, j), 0) + c
            nxt[(i, j + 1)] = nxt.get((i, j + 1), 0) - c
        acc = nxt
    return sub(W, acc) == {}


def ev(coeffs, x, p):
    s = 0
    for v in reversed(coeffs):
        s = (s * x + v) % p
    return s


def fibres(p, d, alpha):
    P, Q = redei_coeffs(d, alpha, p)
    buckets = {}
    INF = p
    for x in range(p):
        qx = ev(Q, x, p)
        t = INF if qx == 0 else ev(P, x, p) * pow(qx, -1, p) % p
        buckets.setdefault(t, []).append(x)
    buckets.setdefault(INF, []).append(INF)
    out = [tuple(xs) for xs in buckets.values() if len(xs) == d]
    assert sum(len(f) for f in out) <= p + 1
    return out


def preimage_sets(p, N, d, alpha, matrix):
    z = nth_root(p, N)
    fibs = fibres(p, d, alpha)
    a, b, c, d0 = matrix
    inv = [0] * p
    for x in range(1, p):
        inv[x] = pow(x, -1, p)
    INF = p
    pre = {}
    for e in range(N):
        x = pow(z, e, p)
        denx = (c * x + d0) % p
        y = INF if denx == 0 else (a * x + b) * inv[denx] % p
        pre[y] = e
    sets = []
    for f in fibs:
        if all(x in pre for x in f):
            sets.append(tuple(sorted(pre[x] for x in f)))
    return sets


def max_fibres(p, N, d, alpha):
    z = nth_root(p, N)
    fibs = fibres(p, d, alpha)
    inv = [0] * p
    for x in range(1, p):
        inv[x] = pow(x, -1, p)
    INF = p
    best_n, best_m = 0, None
    for a in range(p):
        for b in range(p):
            for c in range(p):
                for d0 in range(p):
                    if (a * d0 - b * c) % p == 0:
                        continue
                    if (a or b or c or d0) != 1:
                        continue
                    pre = {}
                    for e in range(N):
                        x = pow(z, e, p)
                        denx = (c * x + d0) % p
                        y = INF if denx == 0 else (a * x + b) * inv[denx] % p
                        pre[y] = e
                    nprime = sum(1 for f in fibs if all(x in pre for x in f))
                    if nprime > best_n:
                        best_n, best_m = nprime, (a, b, c, d0)
    return best_n, best_m


PHI16 = [1, 0, 0, 0, 0, 0, 0, 0, 1]
PHI20 = [1, 0, -1, 0, 1, 0, -1, 0, 1]


def profile(p, N, sets, Phi, precision=3):
    rows = [locator(exps, Phi) for exps in sets]
    width = len(rows[0])
    assert all(len(row) == width for row in rows)
    found = minors(rows, Phi)
    nonzero = [m for m in found if not is_zero(m)]
    z = nth_root(p, N)
    mod = p ** precision
    by_i = {}
    for i in range(1, N):
        if gcd(i, N) != 1:
            continue
        tau = teichmuller(pow(z, i, p), N, p, precision)
        vals = []
        for m in nonzero:
            a = eval_at(m, tau, mod)
            vals.append(vp(a, p) if a else precision)
        by_i[i] = vals
    norms = [abs(resultant(Phi, m)) for m in nonzero]
    g = 0
    for n in norms:
        g = n if g == 0 else gcd(g, n)
    return found, nonzero, by_i, g, norms


def rank_mod(p, N, sets):
    z = nth_root(p, N)
    mat = []
    for exps in sets:
        acc = {0: 1}
        for e in exps:
            root = pow(z, e, p)
            nxt = {}
            for deg, c in acc.items():
                nxt[deg + 1] = (nxt.get(deg + 1, 0) + c) % p
                nxt[deg] = (nxt.get(deg, 0) - c * root) % p
            acc = nxt
        mat.append([acc.get(i, 0) for i in range(max(acc) + 1)])
    # rank via minors: <= 2 iff every 3-minor vanishes, and > 1 if some 2-minor does not
    from itertools import combinations
    width = len(mat[0])
    for trip in combinations(range(len(mat)), 3):
        R = [mat[i] for i in trip]
        for cols in combinations(range(width), 3):
            M = [[R[i][cols[j]] for j in range(3)] for i in range(3)]
            # det mod p
            d = (
                M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
                - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
            ) % p
            if d != 0:
                return 3
    for pair in combinations(range(len(mat)), 2):
        R = [mat[i] for i in pair]
        for cols in combinations(range(width), 2):
            d = (R[0][cols[0]] * R[1][cols[1]] - R[0][cols[1]] * R[1][cols[0]]) % p
            if d != 0:
                return 2
    return 1


def main():
    for d in range(1, 13):
        assert wronskian_ok(d), d

    # Integral pencils: minors are the zero element.
    step = 16 // 4
    cosets = [tuple(a + j * step for j in range(4)) for a in range(3)]
    power_rows = [locator(s, PHI16) for s in cosets]
    assert all(is_zero(m) for m in minors(power_rows, PHI16))
    # X^2 + X^{-2} on mu_16. The fibre through zeta^e is
    # {e, -e, e+8, -e+8}, and its locator is X^4 - t X^2 + 1
    # with t = zeta^{2e} + zeta^{-2e}.
    refl = []
    for e in (1, 2, 3):
        orbit = tuple(sorted({e % 16, (-e) % 16, (e + 8) % 16, (-e + 8) % 16}))
        assert len(orbit) == 4
        t = poly_add(poly_pow_mod([0, 1], (2 * e) % 16, PHI16), poly_pow_mod([0, 1], (-2 * e) % 16, PHI16))
        expect = [poly_mod(c, PHI16) for c in ([1], [0], poly_neg(t), [0], [1])]
        assert locator(orbit, PHI16) == expect
        refl.append(expect)
    assert all(is_zero(m) for m in minors(refl, PHI16))

    # Inversion acts as zeta |-> zeta^{-1} on coefficients.
    alpha17 = nonsquare(17)
    assert alpha17 == 3
    standard = preimage_sets(17, 16, 3, alpha17, (1, 0, 0, 1))
    assert len(standard) == 4
    for exps in standard:
        direct = locator(tuple((-e) % 16 for e in exps), PHI16)
        flipped = [eval_poly_at_poly(coeff, poly_pow_mod([0, 1], 15, PHI16), PHI16) for coeff in locator(exps, PHI16)]
        assert direct == flipped

    found, nonzero, by_i, g, norms = profile(17, 16, standard, PHI16)
    assert len(found) == 16 and len(nonzero) == 16
    assert g == 2 ** 10 * 17 ** 2
    assert by_i[1] == [1] * 16 and by_i[15] == [1] * 16
    for i, vals in by_i.items():
        if i not in (1, 15):
            assert vals == [0] * 16
    assert all(n % (17 ** 2) == 0 for n in norms)
    assert rank_mod(17, 16, standard) == 2
    # 4 > (16 + 6 - 1)/6
    assert 2 * 3 * 4 > 16 + 2 * 3 - 1

    best_n, best_m = max_fibres(17, 16, 3, alpha17)
    assert (best_n, best_m) == (5, (0, 1, 1, 7))
    maximum = preimage_sets(17, 16, 3, alpha17, best_m)
    assert [sum(s) % 16 for s in maximum] == [11] * 5
    found, nonzero, by_i, g, norms = profile(17, 16, maximum, PHI16)
    assert len(found) == 40 and len(nonzero) == 20
    assert g == 2 ** 6 * 17 ** 2
    assert by_i[1] == [1] * 20 and by_i[15] == [1] * 20
    for i, vals in by_i.items():
        if i not in (1, 15):
            assert min(vals) == 0
    assert rank_mod(17, 16, maximum) == 2
    assert 2 * 3 * 5 > 16 + 2 * 3 - 1

    alpha41 = nonsquare(41)
    best_n, best_m = max_fibres(41, 20, 3, alpha41)
    assert (best_n, best_m) == (3, (0, 1, 1, 6))
    triple = preimage_sets(41, 20, 3, alpha41, best_m)
    found, nonzero, by_i, g, norms = profile(41, 20, triple, PHI20)
    assert len(found) == 4 and len(nonzero) == 4
    assert g == 41 ** 2
    assert min(by_i[1]) == 1 and max(by_i[1]) == 2
    assert min(by_i[19]) == 1 and max(by_i[19]) == 2
    assert sorted(by_i[1]) == [1, 1, 1, 2]
    assert sorted(by_i[19]) == [1, 1, 1, 2]
    for i, vals in by_i.items():
        if i not in (1, 19):
            assert vals == [0, 0, 0, 0]
    assert all(n % (41 ** 2) == 0 for n in norms)
    assert rank_mod(41, 20, triple) == 2
    assert 2 * 3 * 3 <= 20 + 2 * 3 - 1

    # Split control: alpha = 1 is a square, so the degree-4 binomial map is
    # conjugate over F_17 to X^4, and the transported fibres are a simple zero.
    split_sets = []
    z = nth_root(17, 16)
    log = {pow(z, e, 17): e for e in range(16)}
    for f in fibres(17, 4, 1):
        if all(x in log for x in f):
            split_sets.append(tuple(sorted(log[x] for x in f)))
    assert len(split_sets) == 3
    found, nonzero, by_i, g, norms = profile(17, 16, split_sets, PHI16)
    assert len(nonzero) == 4
    assert g == 2 ** 14 * 17 ** 2
    assert by_i[1] == [1] * 4 and by_i[15] == [1] * 4
    for i, vals in by_i.items():
        if i not in (1, 15):
            assert vals == [0] * 4
    assert rank_mod(17, 16, split_sets) == 2
    print("o026zzzp ok")


if __name__ == "__main__":
    main()
