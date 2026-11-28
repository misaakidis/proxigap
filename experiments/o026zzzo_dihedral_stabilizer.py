"""Working note FOLD_KERNEL_HORIZON section 96 (zzz); round note section 270.

Let N >= 3 and let F be a field whose characteristic is larger than N, containing
a cyclic subgroup mu_N of order N. The only elements of PGL_2(F) that preserve
mu_N are x |-> zeta x and x |-> zeta / x, with zeta^N = 1. There are 2N of them.

The proof is the binomial expansion of (aX + b)^N - (cX + d)^N. Every middle
binomial coefficient is nonzero when the characteristic exceeds N, so the
coefficients match those of a scalar multiple of X^N - 1 only for a monomial or
an inversion. A matrix with both constant terms nonzero and with those middle
relations is singular.

A source-Mobius image of mu_N, pulled back to the nonsplit circle by
nu(x) = (x + beta)/(x - beta), is the zero set of f = P^N - Q^N with P, Q
linear over F_{q^2}. For even N the coefficients of f are Hermitian:
the coefficient of z^{N-k} is the conjugate of the coefficient of z^k.

The inequality 2 d n' <= N is false for a Redei map of index greater than 1.
Over F_17 the image of mu_4 contains one fibre of R_3, and 2 * 3 * 1 = 6 > 4.
The same row satisfies 2 * 3 * 1 <= 4 + 6 - 1, so it stays on the uniqueness
line of section 266. The index-1 maximum on mu_16 is 5, and 5 > 16/6.

Runtime under a second. The prize is not proved.
"""

import importlib.util
from pathlib import Path


def primitive_root(p):
    fac = []
    m = p - 1
    q = 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    return next(x for x in range(1, p) if all(pow(x, (p - 1) // qq, p) != 1 for qq in fac))


def nonsquare(p):
    return next(a for a in range(1, p) if pow(a, (p - 1) // 2, p) == p - 1)


def mu_subgroup(p, N):
    g = primitive_root(p)
    z = pow(g, (p - 1) // N, p)
    return [pow(z, i, p) for i in range(N)]


def normalized_pgl(p):
    for a in range(p):
        for b in range(p):
            for c in range(p):
                for d in range(p):
                    if (a * d - b * c) % p == 0:
                        continue
                    if (a or b or c or d) != 1:
                        continue
                    yield a, b, c, d


def preserves(p, matrix, mu):
    a, b, c, d = matrix
    image = set()
    for x in mu:
        den = (c * x + d) % p
        if den == 0:
            return False
        image.add((a * x + b) * pow(den, -1, p) % p)
    return image == set(mu)


def stabilizer_count(p, N):
    """Return (number of preservers, number that are not dihedral)."""
    assert 3 <= N < p and (p - 1) % N == 0
    mu = mu_subgroup(p, N)
    dihedral = 0
    extras = 0
    seen = 0
    for a, b, c, d in normalized_pgl(p):
        seen += 1
        if not preserves(p, (a, b, c, d), mu):
            continue
        if (b == 0 and c == 0) or (a == 0 and d == 0):
            dihedral += 1
        else:
            extras += 1
    assert seen == p * (p - 1) * (p + 1)
    return dihedral, extras


def middle_relations(p, N, a, b, c, d):
    """a^k b^{N-k} == c^k d^{N-k} for every 0 < k < N."""
    for k in range(1, N):
        left = pow(a, k, p) * pow(b, N - k, p) % p
        right = pow(c, k, p) * pow(d, N - k, p) % p
        if left != right:
            return False
    return True


def relations_force_monomial_inversion_or_singular(p, N):
    """The binomial step, checked on every matrix over F_p."""
    assert 3 <= N < p
    bad = 0
    for a in range(p):
        for b in range(p):
            for c in range(p):
                for d in range(p):
                    if not middle_relations(p, N, a, b, c, d):
                        continue
                    det = (a * d - b * c) % p
                    monomial = b == 0 and c == 0
                    inversion = a == 0 and d == 0
                    if det != 0 and not monomial and not inversion:
                        bad += 1
    return bad


class F2:
    """a + b beta with beta^2 = alpha."""

    def __init__(self, a, b, p, alpha):
        self.a = a % p
        self.b = b % p
        self.p = p
        self.alpha = alpha % p

    def __eq__(self, other):
        return self.a == other.a and self.b == other.b

    def conj(self):
        return F2(self.a, -self.b, self.p, self.alpha)

    def __mul__(self, other):
        p, alpha = self.p, self.alpha
        return F2(
            self.a * other.a + self.b * other.b * alpha,
            self.a * other.b + self.b * other.a,
            p,
            alpha,
        )

    def __add__(self, other):
        return F2(self.a + other.a, self.b + other.b, self.p, self.alpha)

    def __sub__(self, other):
        return F2(self.a - other.a, self.b - other.b, self.p, self.alpha)

    def __pow__(self, n):
        out = F2(1, 0, self.p, self.alpha)
        base = self
        while n:
            if n & 1:
                out = out * base
            base = base * base
            n >>= 1
        return out


def poly_pow(coeffs, n):
    # coeffs are low to high; repeated squaring
    base = coeffs
    acc = None
    while n:
        if n & 1:
            acc = base if acc is None else poly_mul(acc, base)
        base = poly_mul(base, base)
        n >>= 1
    return acc


def poly_mul(u, v):
    out = [F2(0, 0, u[0].p, u[0].alpha) for _ in range(len(u) + len(v) - 1)]
    for i, ui in enumerate(u):
        for j, vj in enumerate(v):
            out[i + j] = out[i + j] + ui * vj
    return out


def poly_sub(u, v):
    m = max(len(u), len(v))
    out = []
    for i in range(m):
        ui = u[i] if i < len(u) else F2(0, 0, v[0].p, v[0].alpha)
        vi = v[i] if i < len(v) else F2(0, 0, u[0].p, u[0].alpha)
        out.append(ui - vi)
    return out


def hermitian_binomial(p, N, matrix):
    """f = P^N - Q^N for x = sigma^{-1}(beta (z+1)/(z-1)).

    Returns coefficients low to high. For even N they satisfy
    coeff[N - k] = conjugate(coeff[k]).
    """
    A, B, C, E = matrix
    alpha = nonsquare(p)
    z = F2
    # P = (E beta - B) z + (E beta + B)
    # Q = (A - C beta) z + (-A - C beta)
    P = [z(B, E, p, alpha), z(-B, E, p, alpha)]
    Q = [z(-A, -C, p, alpha), z(A, -C, p, alpha)]
    return poly_sub(poly_pow(P, N), poly_pow(Q, N))


def is_hermitian(coeffs, sign):
    """coeff[n - k] == sign * conjugate(coeff[k]), sign = (-1)^N."""
    n = len(coeffs) - 1
    while n > 0 and coeffs[n] == F2(0, 0, coeffs[0].p, coeffs[0].alpha):
        n -= 1
    zero = F2(0, 0, coeffs[0].p, coeffs[0].alpha)
    for k in range(n + 1):
        target = coeffs[k].conj()
        if sign == -1:
            target = zero - target
        if coeffs[n - k] != target:
            return False, n
    return True, n


def load_survey():
    path = Path(__file__).with_name("o026zzzl_redei_index.py")
    spec = importlib.util.spec_from_file_location("redei_index_survey", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.survey


def main():
    rows = [
        (13, [3, 4, 6, 12]),
        (17, [4, 8, 16]),
        (19, [3, 6, 9, 18]),
    ]
    for p, groups in rows:
        for N in groups:
            dihedral, extras = stabilizer_count(p, N)
            assert dihedral == 2 * N
            assert extras == 0
            assert relations_force_monomial_inversion_or_singular(p, N) == 0

    # Even N: reverse coefficients are conjugates. Odd N: they pick up a minus.
    checks = [
        (113, 16, (1, 0, 0, 1), 1),
        (113, 16, (0, 1, 1, 13), 1),
        (41, 20, (0, 1, 1, 6), 1),
        (17, 4, (1, 0, 0, 1), 1),
        (17, 4, (0, 1, 1, 3), 1),
        (13, 3, (1, 0, 0, 1), -1),
        (13, 6, (0, 1, 1, 2), 1),
    ]
    for p, N, matrix, sign in checks:
        coeffs = hermitian_binomial(p, N, matrix)
        good, degree = is_hermitian(coeffs, sign)
        assert good
        assert degree == N

    survey = load_survey()
    best = survey(17, [(4, 3), (16, 3)])
    # Index (17 - 1)/4 = 4. One fibre, and 6 > 4, so the half-count fails.
    assert best[(4, 3)] == 1
    assert 2 * 3 * best[(4, 3)] > 4
    assert 2 * 3 * best[(4, 3)] <= 4 + 2 * 3 - 1
    # Index 1. The closed form is (17 + 1)/3 - 1 = 5, and 5 > 16/6.
    assert best[(16, 3)] == (17 + 1) // 3 - 1
    assert best[(16, 3)] == 5
    assert 2 * 3 * 5 > 16
    assert 2 * 3 * 5 > 16 + 2 * 3 - 1


if __name__ == "__main__":
    main()
