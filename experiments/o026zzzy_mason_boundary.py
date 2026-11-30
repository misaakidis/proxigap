"""The step-1 boundary fails the polynomial abc test.

A second beta at shifts s and s+1 makes every target root gamma satisfy
gamma^M = Y(gamma) for one polynomial Y of degree s. At the prize,
q = N/M = 128 and the boundary degree is s = 64, so q*s = M. Then
Y^q - 1 and x^M - Y are two degree-M polynomials sharing the M-1 target
roots, and Mason-Stothers applies in every characteristic larger than
the degree. The BLS12-381 scalar is such a characteristic. The radical
of the sum has degree at most 2*s+4 = 132, and M+1 = 8193 does not fit.

[P] At N = 2^20 and M = 8192, a step-1 second beta at shifts 64 and 65
    is impossible in every characteristic larger than M, including the
    BLS12-381 scalar. The sector count had left this one shift open.
[T] Over F_29, where the discriminant of the subleading form is a square
    and the characteristic exceeds the degree, the resulting identity
    has no solution. Over F_97 the two-ratio family at the model boundary
    (N, M, s) = (32, 8, 2) has no source on mu_32. Over F_17 the same
    family at (16, 4, 1) has 16 sources on mu_16 and no second beta.

Runtime under a second.
The prize is not proved.
"""

R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001


def mul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if not x:
            continue
        for j, y in enumerate(b):
            if y:
                out[i + j] = (out[i + j] + x * y) % p
    return out


def ident(a, b, d, rho, rho2, p):
    """(Y^4 - 1)(x - rho) - a^4 (x - rho2)(x^8 - Y), Y = a x^2 + b x + d."""
    y = [d % p, b % p, a % p]
    y2 = mul(y, y, p)
    y4 = mul(y2, y2, p)
    left = mul([(y4[0] - 1) % p] + y4[1:], [(-rho) % p, 1], p)
    xm = [0] * 9
    xm[0], xm[1], xm[2], xm[8] = (-d) % p, (-b) % p, (-a) % p, 1
    right = mul([(-rho2) % p, 1], xm, p)
    aq = pow(a, 4, p)
    n = max(len(left), len(right))
    diff = [0] * n
    for i, c in enumerate(left):
        diff[i] = c % p
    for i, c in enumerate(right):
        diff[i] = (diff[i] - aq * c) % p
    return diff


def coeff(diff, k):
    return diff[k] if k < len(diff) else 0


def prize_arithmetic():
    n, m = 1 << 20, 1 << 13
    q, s = n // m, m * m // n
    assert q == 128 and s == 64
    assert q * s == m
    assert s < q
    assert s * (q - 2) > 2
    # Mason: max degree M+1 against a radical of degree at most 2s+4.
    assert m + 1 > (2 * s + 4) - 1
    assert R > m + 1
    assert R % n == 1
    assert R % q != 0


def identity_has_no_solution():
    """Model (q, s, M) = (4, 2, 8) over a prime that splits the subleading form."""
    p = 29
    assert p > 8
    inv4 = pow(4, p - 2, p)
    quad_zeros = 0
    for a in range(1, p):
        for rho in range(p):
            for rho2 in range(p):
                b = a * (rho - rho2) % p * inv4 % p
                c0 = coeff(ident(a, b, 0, rho, rho2, p), 7)
                c1 = coeff(ident(a, b, 1, rho, rho2, p), 7)
                slope = (c1 - c0) % p
                assert slope != 0
                d = (-c0 * pow(slope, p - 2, p)) % p
                diff = ident(a, b, d, rho, rho2, p)
                assert any(v % p != 0 for v in diff)
                quad = (15 * rho * rho + 10 * rho * rho2 + 7 * rho2 * rho2) % p
                if rho != rho2 and quad == 0:
                    quad_zeros += 1
    assert quad_zeros > 0


def nroots(lam, dom, p):
    cnt = 0
    for z in dom:
        v = 0
        for c in reversed(lam):
            v = (v * z + c) % p
        cnt += v == 0
    return cnt


def monic_rem(lam, sft, beta, m, p):
    coef = []
    for k in range(m):
        if k < sft:
            coef.append(beta * lam[k + m - sft] % p)
        else:
            coef.append(lam[k - sft] % p)
    while len(coef) > 1 and coef[-1] == 0:
        coef.pop()
    inv = pow(coef[-1], p - 2, p)
    return tuple(c * inv % p for c in coef)


def family(p, n, m, s):
    g = 2
    while not (pow(g, n, p) == 1 and pow(g, n // 2, p) != 1):
        g += 1
    dom = [pow(g, i, p) for i in range(n)]
    src = two = 0
    sp = s + 1
    for kappa in range(1, p):
        for mu in range(1, p):
            if mu == kappa:
                continue
            lam = [0] * m
            lam[m - 1] = 1
            for i in range(m - 2, -1, -1):
                ratio = mu if (i + 1) >= (m - s) else kappa
                lam[i] = lam[i + 1] * pow(ratio, p - 2, p) % p
            if nroots(lam, dom, p) != m - 1:
                continue
            src += 1
            seen = {}
            for sft in (s, sp):
                if lam[m - 1 - sft] % p == 0 or lam[m - sft] % p == 0:
                    continue
                for beta in range(p):
                    coef_roots = 0
                    for z in dom:
                        v = 0
                        pk = 1
                        for k in range(m):
                            c = beta * lam[k + m - sft] % p if k < sft else lam[k - sft]
                            v = (v + c * pk) % p
                            pk = pk * z % p
                        coef_roots += v == 0
                    if coef_roots == m - 1:
                        seen.setdefault(monic_rem(lam, sft, beta, m, p), set()).add(beta)
            if any(len(v) > 1 for v in seen.values()):
                two += 1
    return src, two


def main():
    prize_arithmetic()
    identity_has_no_solution()
    assert family(97, 32, 8, 2) == (0, 0)
    assert family(17, 16, 4, 1) == (16, 0)
    print("o026zzzy ok")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
