"""Fibre count for a one-class syndrome, and the totient partition of those fibres.

Scroll-note parameters: window length w = 2m, error weight t = m, excess c = m.
The syndrome is supported on one residue class modulo m, at the two powers in that
class. Exact arithmetic in a prime field. Runtime under a second.

[T] For every class modulo m, at N = 8 (m = 2) and N = 16 (m = 2 and m = 4),
    every m-subset that is not a fibre of x |-> x^m fails the key equation.
    A generic pencil (both columns nonzero and not parallel, pole off the image)
    has exactly N/m distinct finite challenges, one per fibre.
[T] A pole on the image drops the count by one and still admits no non-fibre.
    At N = 16, m = 4, columns (1, 2) and (1, 1), the pole is beta = 1 and the
    three finite challenges are 36, 58, 47.
[T] The orders of the image points partition the fibres into blocks of size
    phi(d) for d dividing N/m.
[T] The sum over a fibre x^m = beta of x^j equals m * beta^{j/m} when m divides
    j, and equals 0 otherwise. The full-kernel sum eta_m(j) equals the sum of
    the Ramanujan sums c_d(j) for d dividing m, and c_{2^k} matches von Sterneck.
[T] In F_17, omega = 2 of order 8, the product over binary digits reproduces
    omega^{xk}. The Walsh product at x = k = 1 equals -1, and the cyclic value is 2.
"""

import itertools
from math import gcd


def phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)


def mu(n):
    if n == 1:
        return 1
    f = n
    out = 1
    p = 2
    while p * p <= f:
        if f % p == 0:
            out = -out
            f //= p
            if f % p == 0:
                return 0
            while f % p == 0:
                f //= p
        p += 1
    if f > 1:
        out = -out
    return out


def ramanujan(q, n):
    g = gcd(q, n)
    return sum(mu(q // d) * d for d in range(1, g + 1) if g % d == 0)


def primitive_root_pow(N, p):
    g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1)
    om = pow(g, (p - 1) // N, p)
    return [pow(om, i, p) for i in range(N)]


def locator(T, X, p):
    lam = [1]
    for i in T:
        xi = X[i]
        nxt = [0] * (len(lam) + 1)
        for k, c0 in enumerate(lam):
            nxt[k] = (nxt[k] - c0 * xi) % p
            nxt[k + 1] = (nxt[k + 1] + c0) % p
        lam = nxt
    return lam


def rows(lam, a, b, c, p):
    t = len(lam) - 1
    out = []
    for j in range(c):
        aa = bb = 0
        for i in range(t + 1):
            if j + i < len(a):
                aa = (aa + lam[i] * a[j + i]) % p
                bb = (bb + lam[i] * b[j + i]) % p
        out.append((aa, bb))
    return out


def finite_challenge(active, p):
    z = None
    for aa, bb in active:
        if bb == 0:
            return None
        zz = (-aa * pow(bb, -1, p)) % p
        if z is None:
            z = zz
        elif zz != z:
            return None
    return z


def fibres_of(X, m, p):
    fibres = {}
    for i, x in enumerate(X):
        fibres.setdefault(pow(x, m, p), []).append(i)
    return fibres


def order_of(beta, p, cap):
    x, o = beta % p, 1
    while x != 1:
        x = x * beta % p
        o += 1
        if o > cap:
            raise RuntimeError("order")
    return o


def survey(N, m, p, a_pair, b_pair, cls):
    X = primitive_root_pow(N, p)
    w, t, c = 2 * m, m, m
    idx = [j for j in range(w) if (j + 1) % m == cls]
    assert idx == [cls - 1 if cls else m - 1, (cls - 1 if cls else m - 1) + m]
    a = [0] * w
    b = [0] * w
    a[idx[0]], a[idx[1]] = a_pair
    b[idx[0]], b[idx[1]] = b_pair
    col_l = (a[idx[0]], b[idx[0]])
    col_h = (a[idx[1]], b[idx[1]])
    assert col_l != (0, 0) and col_h != (0, 0)
    assert (col_l[0] * col_h[1] - col_l[1] * col_h[0]) % p != 0
    fibres = fibres_of(X, m, p)
    fibre_sets = {tuple(sorted(v)) for v in fibres.values()}
    assert len(fibre_sets) == N // m
    finite = []
    for beta, T in fibres.items():
        lam = locator(T, X, p)
        assert lam[m] % p == 1 and lam[1:m] == [0] * (m - 1)
        assert lam[0] % p == (-beta) % p
        active = [r for r in rows(lam, a, b, c, p) if r != (0, 0)]
        assert len(active) == 1
        z = finite_challenge(active, p)
        if z is not None:
            finite.append(z)
    extra = 0
    for T in itertools.combinations(range(N), t):
        if tuple(T) in fibre_sets:
            continue
        lam = locator(T, X, p)
        assert lam[0] % p != 0
        active = [r for r in rows(lam, a, b, c, p) if r != (0, 0)]
        if finite_challenge(active, p) is not None:
            extra += 1
    assert extra == 0
    assert len(finite) == len(set(finite))
    return finite, fibres, X


def main():
    # Generic pencils: pole off the image, exactly N/m challenges, no non-fibre.
    cases = [
        (8, 2, 17, (2, 5), (3, 7)),
        (16, 2, 97, (2, 5), (3, 7)),
        (16, 4, 97, (2, 5), (3, 7)),
    ]
    for N, m, p, ap, bp in cases:
        for cls in range(m):
            finite, fibres, _ = survey(N, m, p, ap, bp, cls)
            assert len(finite) == N // m, (N, m, cls, finite)
        blocks = {}
        for beta in fibres:
            blocks.setdefault(order_of(beta, p, N // m), []).append(beta)
        for d, group in blocks.items():
            assert (N // m) % d == 0
            assert len(group) == phi(d)
        assert sum(phi(d) for d in range(1, N // m + 1) if (N // m) % d == 0) == N // m

    # A pole on the image: three finite challenges, still no non-fibre.
    finite, _, _ = survey(16, 4, 97, (1, 2), (1, 1), 1)
    assert sorted(finite) == [36, 47, 58]

    # Fibre power sum, and Ramanujan inversion of the kernel sum.
    p, N, m = 97, 16, 4
    X = primitive_root_pow(N, p)
    fibres = fibres_of(X, m, p)
    for beta, T in fibres.items():
        for j in range(2 * m):
            s = sum(pow(X[i], j + 1, p) for i in T) % p
            if (j + 1) % m == 0:
                expect = (m * pow(beta, (j + 1) // m, p)) % p
            else:
                expect = 0
            assert s == expect

    for q in (1, 2, 4, 8, 16, 32):
        for n in range(1, 2 * q + 1):
            eta = q if n % q == 0 else 0
            # eta_q(n) = q if q divides n, else 0; it is the sum of c_d(n).
            assert sum(ramanujan(d, n) for d in range(1, q + 1) if q % d == 0) == eta
            if q >= 2 and q & (q - 1) == 0:
                k = q.bit_length() - 1
                half = 1 << (k - 1)
                if n % q == 0:
                    expect = phi(q)
                elif n % half == 0:
                    expect = -half
                else:
                    expect = 0
                assert ramanujan(q, n) == expect
            assert ramanujan(q, q) == phi(q)

    # Binary factorization of a character: the QFT product formula, without the qubit swap.
    # omega^{x k} = prod_j (omega^{2^j})^{bit_j(k) * (x mod 2^{n-j})}.
    # 2 is a primitive 8th root mod 17.
    n, p, om = 3, 17, 2
    N = 1 << n
    assert pow(om, N, p) == 1 and pow(om, N // 2, p) == p - 1
    for x in range(N):
        for k in range(N):
            prod = 1
            for j in range(n):
                if (k >> j) & 1:
                    mask = (1 << (n - j)) - 1
                    prod = prod * pow(om, (1 << j) * (x & mask), p) % p
            assert prod == pow(om, x * k, p)
            walsh = 1
            for j in range(n):
                if ((x >> j) & 1) and ((k >> j) & 1):
                    walsh = -walsh
            # The twiddle-free product differs from the cyclic character.
            if x == 1 and k == 1:
                assert walsh == -1 and prod == om

    print("PASS")


if __name__ == "__main__":
    main()
