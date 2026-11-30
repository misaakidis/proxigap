"""The Euler tail of a step of 1 fails the abc test through shift 127.

Y^q - 1 is the product of the local factors Y - eta over the q fibre
values. A step-1 second beta puts the target into that product, and the
quotient S is the tail. Mason-Stothers prices the tail whenever the
smaller shift s satisfies s(q + 2) <= 2M - 4. At the prize this is
64 <= s <= 126. The constant term of Y is the second beta, so the extra
root of x^M - Y is not 0.

[P] At N = 2^20 and M = 8192, a step-1 second beta with smaller shift
    s <= 126 is impossible in every characteristic larger than q s + 1,
    including the BLS12-381 scalar. The new range is 65 <= s <= 126.
[T] The bound is an equality at s = 126 and fails at s = 127. Over F_17,
    outside the bound, the two-ratio family at (16, 4) has 16 sources and
    no second beta, at shifts (1, 2) and at (2, 3). Over F_257 the same
    family at (128, 32) has no source at shifts 8, 9 and 10, which the
    bound covers, and none at shift 11, which it does not.

Runtime about forty seconds.
The prize is not proved.
"""

R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def poly_mod(a, b, p):
    a = trim([c % p for c in a])
    b = trim([c % p for c in b])
    if b == [0]:
        raise ZeroDivisionError
    inv = pow(b[-1], p - 2, p)
    while len(a) >= len(b):
        factor = a[-1] * inv % p
        if factor:
            shift = len(a) - len(b)
            for i, c in enumerate(b):
                a[shift + i] = (a[shift + i] - factor * c) % p
        a.pop()
        if not a:
            return [0]
        while len(a) > 1 and a[-1] == 0:
            a.pop()
    return a or [0]


def poly_gcd(a, b, p):
    a = trim([c % p for c in a])
    b = trim([c % p for c in b])
    while not (len(b) == 1 and b[0] == 0):
        a, b = b, poly_mod(a, b, p)
    inv = pow(a[-1], p - 2, p)
    return [c * inv % p for c in a]


def tail(q, m, s):
    """Degrees and the radical budget of A + B = C."""
    deg_s = q * s - m + 1
    deg_a = q * s + 1
    deg_b = deg_s + s
    # n0(A) <= 1+s, n0(B) <= deg B, n0(C) <= 1+deg S.
    budget = (1 + s) + deg_b + (1 + deg_s)
    return deg_s, deg_a, deg_b, budget


def covered(q, m, s):
    """deg(A/d) >= q s, and that exceeds the radical budget by Mason's -1."""
    _, _, _, budget = tail(q, m, s)
    return q * s >= budget


def prize_range():
    n, m = 1 << 20, 1 << 13
    q = n // m
    assert q == 128 and m == 8192
    # Closed form of the budget: s(2q+2) - 2M + 4.
    for s in range(64, 127):
        deg_s, deg_a, deg_b, budget = tail(q, m, s)
        assert budget == s * (2 * q + 2) - 2 * m + 4
        assert deg_b == (q + 1) * s - m + 1
        assert deg_b > 1
        assert deg_s >= 1
        assert covered(q, m, s)
        assert deg_a > budget - 1
        # After removing a common factor of degree at most 1.
        assert q * s >= budget
        assert R > deg_a
    # s = 126 meets the budget with nothing to spare; s = 127 does not.
    _, deg_a, _, budget = tail(q, m, 126)
    assert q * 126 == budget == 16128
    assert deg_a == 16129
    assert not covered(q, m, 127)
    # The boundary budget of section 280.
    assert tail(q, m, 64)[3] == 132
    assert R % n == 1
    assert R % q != 0


def model_bounds():
    # (N, M, q) = (128, 32, 4): shifts 8, 9, 10 lie under the budget, 11 does not.
    assert covered(4, 32, 8) and covered(4, 32, 9) and covered(4, 32, 10)
    assert not covered(4, 32, 11)
    # (16, 4, 4) is the field where sources exist, and it lies over the budget.
    assert not covered(4, 4, 1)
    assert not covered(4, 4, 2)


def gcd_degree():
    """A common prime of (x-rho) Y^q and S Y - (x-rho) is x-rho, once."""
    p = 101
    rho = 3
    for s, deg_s, trial in ((5, 4, 0), (6, 7, 1), (4, 3, 2)):
        for k in range(8):
            y = [(k * 3 + i * 5 + 1 + trial) % p for i in range(s)]
            y.append(1 + (k + trial) % (p - 1))
            if sum(c * pow(rho, i, p) for i, c in enumerate(y)) % p == 0:
                y[0] = (y[0] + 1) % p
            assert sum(c * pow(rho, i, p) for i, c in enumerate(y)) % p != 0
            yq = [1]
            base = y[:]
            exp = 4
            while exp:
                if exp & 1:
                    yq = mul(yq, base, p)
                base = mul(base, base, p)
                exp >>= 1
            a = mul([-rho % p, 1], yq, p)
            s_poly = [(k + 2 * i + deg_s + trial) % p for i in range(deg_s)]
            s_poly.append(1)
            # One trial in eight makes the tail vanish at rho.
            if k == 0:
                # Force S(rho) = 0 by subtracting S(rho) * (x/rho)^0 adjusted.
                val = sum(c * pow(rho, i, p) for i, c in enumerate(s_poly)) % p
                s_poly[0] = (s_poly[0] - val) % p
            sy = mul(s_poly, y, p)
            b = sy[:]
            b[0] = (b[0] + rho) % p
            b[1] = (b[1] - 1) % p
            g = poly_gcd(a, b, p)
            assert len(g) <= 2
            if k == 0:
                assert g == [(-rho) % p, 1]
            elif len(g) == 2:
                assert g == [(-rho) % p, 1]


def mul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if not x:
            continue
        for j, y in enumerate(b):
            if y:
                out[i + j] = (out[i + j] + x * y) % p
    return trim(out)


def domain(p, n):
    g = 2
    while not (pow(g, n, p) == 1 and pow(g, n // 2, p) != 1):
        g += 1
    if len({pow(g, i, p) for i in range(n)}) != n:
        gg = 2
        while True:
            elts = {pow(gg, i, p) for i in range(n)}
            if pow(gg, n, p) == 1 and pow(gg, n // 2, p) != 1 and len(elts) == n:
                g = gg
                break
            gg += 1
    return [pow(g, i, p) for i in range(n)]


def census(p, n, m, s):
    dom = domain(p, n)
    src = two = 0
    for kappa in range(1, p):
        invk = pow(kappa, p - 2, p)
        for mu in range(1, p):
            if mu == kappa:
                continue
            lam = [0] * m
            lam[m - 1] = 1
            acc = 1
            invm = pow(mu, p - 2, p)
            for j in range(1, s + 1):
                acc = acc * invm % p
                lam[m - 1 - j] = acc
            for k in range(1, m - s):
                acc = acc * invk % p
                lam[m - 1 - s - k] = acc
            roots = 0
            for z in dom:
                v = 0
                for coef in reversed(lam):
                    v = (v * z + coef) % p
                roots += v == 0
            if roots != m - 1:
                continue
            src += 1
            seen = {}
            for sft in (s, s + 1):
                if lam[m - 1 - sft] % p == 0 or lam[m - sft] % p == 0:
                    continue
                for beta in range(p):
                    cr = 0
                    for z in dom:
                        v = 0
                        pk = 1
                        for kk in range(m):
                            coef = (
                                beta * lam[kk + m - sft] % p
                                if kk < sft
                                else lam[kk - sft]
                            )
                            v = (v + coef * pk) % p
                            pk = pk * z % p
                        cr += v == 0
                    if cr != m - 1:
                        continue
                    coefs = [
                        beta * lam[kk + m - sft] % p if kk < sft else lam[kk - sft]
                        for kk in range(m)
                    ]
                    while len(coefs) > 1 and coefs[-1] == 0:
                        coefs.pop()
                    inv = pow(coefs[-1], p - 2, p)
                    key = tuple(c * inv % p for c in coefs)
                    seen.setdefault(key, set()).add(beta)
            if any(len(v) > 1 for v in seen.values()):
                two += 1
    return src, two


def main():
    prize_range()
    model_bounds()
    gcd_degree()
    assert census(17, 16, 4, 1) == (16, 0)
    assert census(17, 16, 4, 2) == (16, 0)
    assert census(257, 128, 32, 8) == (0, 0)
    assert census(257, 128, 32, 9) == (0, 0)
    assert census(257, 128, 32, 10) == (0, 0)
    assert census(257, 128, 32, 11) == (0, 0)
    print("o026zzzz ok")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
