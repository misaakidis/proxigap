"""Degree-d locator theorem, notes/DEGREE2_LOCATOR_THEOREM_20261125.md.

The function P |-> f(e_0(P), ..., e_q(P)), for f of total degree at most d, vanishes on at most
C(n, q) - C(n - d, q) of the q-subsets of an n-element subset of a field, unless it vanishes on
all of them. The bound is attained by a product of d point evaluations when n >= q + d.
Runtime about 3 s.

Claims checked here:
[P] slice identity and absorption, every n <= 40, every q, every d <= n + 1.
[P] the product of d evaluations attains C(n, q) - C(n - d, q), including one run in characteristic 2.
[T] every nonzero polynomial of total degree <= 2 on the elementary symmetric coordinates, q = 2,
    stays at or under the bound: all of them for (n, p) = (5, 11) and (6, 7).
[T] random polynomials of degree <= 2 and <= 3 stay under the bound.
[T] at the answer point, against the BLS12-381 scalar prime r:
    3*C(129, 63) and 6*C(128, 63) satisfy sigma * 2^128 <= r;
    4*C(129, 63) and 7*C(128, 63) do not;
    the two-star C(256, 126) - C(254, 126) does not.
[T] the ordered count B = 2q n^{q-1}/q! exceeds C(129, 63) by more than 26 bits,
    and lies under C(129, q) for q = 18 and over it for q = 19.
The prize is not proved.
"""
import itertools
import math
from math import comb

R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
LN2 = math.log(2)


def C(n, k):
    if n < 0 or k < 0 or k > n:
        return 0
    return comb(n, k)


def check_identities():
    for n in range(0, 41):
        for q in range(1, n + 2):
            assert (n - q + 1) * C(n, q - 1) == q * C(n, q)
            for d in range(0, n + 2):
                lhs = d * C(n, q - 1) + (n - q + 1 - d) * (C(n, q - 1) - C(n - d, q - 1))
                rhs = q * (C(n, q) - C(n - d, q))
                assert lhs == rhs, (n, q, d, lhs, rhs)


def elem(points, add, mul, zero, one):
    poly = [one]
    for y in points:
        nxt = [zero] * (len(poly) + 1)
        for i, a in enumerate(poly):
            nxt[i] = add(nxt[i], a)
            nxt[i + 1] = add(nxt[i + 1], mul(a, y))
        poly = nxt
    return poly


def eval_linear(poly, alpha, q, add, mul, sub, zero, one):
    # sum_k (-1)^k e_k alpha^{q-k} = prod (alpha - y)
    acc = zero
    sign = one
    ap = one
    # poly[k] = e_k, and we need alpha^{q-k} with sign (-1)^k
    # compute from the high end: term k has alpha^{q-k}
    pow_a = [one]
    for _ in range(q):
        pow_a.append(mul(pow_a[-1], alpha))
    for k, ek in enumerate(poly):
        term = mul(ek, pow_a[q - k])
        acc = add(acc, mul(sign, term))
        sign = sub(zero, sign)
    return acc


def product_zeros(n, q, d, p):
    """Zeros of a product of d evaluations on {0,...,n-1} in F_p, p > n."""
    assert p > n
    Y = list(range(n))
    alphas = Y[:d]
    add = lambda a, b: (a + b) % p
    mul = lambda a, b: (a * b) % p
    sub = lambda a, b: (a - b) % p
    zeros = 0
    total = 0
    for P in itertools.combinations(Y, q):
        total += 1
        poly = elem(P, add, mul, 0, 1)
        val = 1
        for alpha in alphas:
            val = mul(val, eval_linear(poly, alpha, q, add, mul, sub, 0, 1))
            # cross-check the linear form against the product
        direct = 1
        for alpha in alphas:
            t = 1
            for y in P:
                t = mul(t, (alpha - y) % p)
            direct = mul(direct, t)
        assert val == direct
        if val == 0:
            zeros += 1
    bound = C(n, q) - C(n - d, q)
    assert zeros == bound, (n, q, d, zeros, bound, total)
    assert total == C(n, q)


def gf32_mul(a, b):
    p = 0
    while b:
        if b & 1:
            p ^= a
        b >>= 1
        a <<= 1
        if a & 32:
            a ^= 0b100101  # x^5 + x^2 + 1
    return p


def char2_extremal():
    # F_32, ground set eight field elements, q = 3, d = 2.
    Y = list(range(8))
    alphas = Y[:2]
    q = 3
    add = lambda a, b: a ^ b
    mul = gf32_mul
    zeros = 0
    for P in itertools.combinations(Y, q):
        poly = elem(P, add, mul, 0, 1)
        val = 1
        for alpha in alphas:
            lin = eval_linear(poly, alpha, q, add, mul, add, 0, 1)
            direct = 1
            for y in P:
                direct = mul(direct, alpha ^ y)
            assert lin == direct
            val = mul(val, lin)
        if val == 0:
            zeros += 1
    assert zeros == C(8, 3) - C(6, 3) == 36


def exhaustive_quadratic(n, p):
    """Every degree-<=2 polynomial in (e1, e2), q = 2, over F_p."""
    Y = list(range(n))
    subsets = []
    for y1, y2 in itertools.combinations(Y, 2):
        subsets.append(((y1 + y2) % p, (y1 * y2) % p))
    bound = C(n, 2) - C(n - 2, 2)
    worst = 0
    nonzero = 0
    for c in itertools.product(range(p), repeat=6):
        if all(x == 0 for x in c):
            continue
        nonzero += 1
        z = 0
        c0, c1, c2, c3, c4, c5 = c
        for e1, e2 in subsets:
            val = c0
            val = (val + c1 * e1) % p
            val = (val + c2 * e2) % p
            val = (val + c3 * e1 * e1) % p
            val = (val + c4 * e1 * e2) % p
            val = (val + c5 * e2 * e2) % p
            if val == 0:
                z += 1
        if z > worst:
            worst = z
        assert z <= bound, (n, p, c, z, bound)
    assert worst == bound, (n, p, worst, bound)
    return nonzero, worst, bound


def random_under(n, q, d, p, trials, seed):
    import random
    rng = random.Random(seed)
    Y = list(range(n))
    # monomials in the q free elementary symmetric values, total degree <= d; e0 = 1
    monoms = []
    for exps in itertools.product(range(d + 1), repeat=q):
        if sum(exps) <= d:
            monoms.append(exps)
    subsets = []
    for P in itertools.combinations(Y, q):
        poly = elem(P, lambda a, b: (a + b) % p, lambda a, b: (a * b) % p, 0, 1)
        subsets.append(poly[1:])  # e1..eq
    bound = C(n, q) - C(n - d, q)
    worst = 0
    for _ in range(trials):
        coeffs = [rng.randrange(p) for _ in monoms]
        if all(c == 0 for c in coeffs):
            continue
        z = 0
        for ek in subsets:
            val = 0
            for c, exps in zip(coeffs, monoms):
                t = c
                for e, exp in zip(ek, exps):
                    for _k in range(exp):
                        t = (t * e) % p
                val = (val + t) % p
            if val == 0:
                z += 1
        if z > worst:
            worst = z
        assert z <= bound, (n, q, d, z, bound)
    return worst, bound


def log2_fact_pow(n, q):
    # log2( 2 q n^{q-1} / q! ) - log2 C(n, q)
    logB = math.log(2 * q) / LN2 + (q - 1) * math.log(n) / LN2 - math.lgamma(q + 1) / LN2
    logC = (math.lgamma(n + 1) - math.lgamma(q + 1) - math.lgamma(n - q + 1)) / LN2
    return logB, logC, logB - logC


def check_prize():
    assert (3 * C(129, 63)) << 128 <= R
    assert (4 * C(129, 63)) << 128 > R
    assert (6 * C(128, 63)) << 128 <= R
    assert (7 * C(128, 63)) << 128 > R
    two129 = C(129, 63) - C(127, 63)
    two128 = C(128, 63) - C(126, 63)
    two256 = C(256, 126) - C(254, 126)
    assert two129 << 128 <= R
    assert two128 << 128 <= R
    assert two256 << 128 > R
    assert C(256, 126) << 128 > R

    def margin(sigma):
        return (math.log2(R) - 128) - math.log2(sigma)

    assert abs(margin(C(129, 63)) - 1.741189889837) < 1e-9
    assert abs(margin(3 * C(129, 63)) - 0.156227389116) < 1e-9
    assert abs(margin(C(128, 63)) - 2.708023025902) < 1e-9
    assert abs(margin(two129) - 2.175224379573) < 1e-9
    assert abs(margin(two128) - 3.134465288453) < 1e-9
    assert abs((math.log2(two256) - (math.log2(R) - 128)) - 124.342484384467) < 1e-9

    frac = 1 - 66 * 65 / (129 * 128)
    assert abs(frac - 0.7401889534883721) < 1e-15
    logB, logC, gap = log2_fact_pow(129, 63)
    assert abs(gap - 26.562326294808) < 1e-9
    assert abs(logC - 125.115899523210) < 1e-9
    # B under the binomial at q = 18, over it at q = 19, on 129 points
    assert log2_fact_pow(129, 18)[2] < 0
    assert log2_fact_pow(129, 19)[2] > 0
    for q in range(1, 19):
        assert log2_fact_pow(129, q)[2] < 0
    for q in range(19, 64):
        assert log2_fact_pow(129, q)[2] > 0


def main():
    check_identities()
    for n, q, d, p in (
        (6, 2, 2, 17),
        (7, 3, 2, 17),
        (8, 3, 2, 19),
        (8, 4, 2, 19),
        (9, 4, 2, 19),
        (9, 4, 1, 19),
        (9, 4, 3, 19),
        (10, 3, 4, 23),
    ):
        product_zeros(n, q, d, p)
    char2_extremal()
    e5 = exhaustive_quadratic(5, 11)
    e6 = exhaustive_quadratic(6, 7)
    r1 = random_under(8, 3, 2, 17, 40, 1)
    r2 = random_under(9, 4, 3, 19, 20, 2)
    check_prize()
    print("identities ok")
    print("extremal products attain the bound, including characteristic 2")
    print("exhaustive quadratics", e5, e6)
    print("random worst", r1, r2)
    print("prize inequalities ok")
    print("the prize is not proved")


if __name__ == "__main__":
    main()
