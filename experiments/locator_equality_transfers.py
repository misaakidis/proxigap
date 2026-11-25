"""Equality case and transfers for the degree-d locator theorem.

Companion to notes/LOCATOR_EQUALITY_AND_TRANSFERS_20261125.md.
Runtime about 20 s.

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
    print("the prize is not proved")


if __name__ == "__main__":
    main()
