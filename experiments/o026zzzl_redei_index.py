"""Working note FOLD_KERNEL_HORIZON section 96 (www); round note section 267.

A Rédei function of degree d | (p + 1) partitions P^1(F_p) into (p + 1)/d fibres
of size d, one of them the poles (the value at infinity is infinity, since the
numerator degree exceeds the denominator degree). The count n' is the number of
those fibres contained in a source Möbius image of mu_N.

[P] At index (p - 1)/N = 1 the image omits exactly two points of P^1, and the
    omitted pair runs through every pair. The maximum of n' is (p + 1)/d - 1,
    by omitting two points of a single fibre. This lies strictly above the
    uniqueness line (p + 2d - 2)/(2d) exactly when d < (p + 4)/4.
[T] Exhaustive over PGL_2, pole fibre included. Every row with index greater
    than 1 has 2 d n' <= N + 2d - 1, so it does not cross the uniqueness line.
    The bound n' <= 1 on a 2-power subgroup is false: over F_113 the image of
    mu_16 contains two degree-3 fibres (index 7), and 2 <= 21/6. One fibre does
    occur (p = 97, N = 32, d = 7). An odd factor of N also allows more than one
    fibre (3 at p = 41, N = 20, d = 3; 2 at p = 97, N = 48, d = 7).
Runtime about four minutes.
The prize is not proved.
"""

def survey(p, pairs):
    """pairs: (N, d) with N | (p - 1), d | (p + 1), d >= 2, p does not divide d.
    Returns (best dict, |PGL_2|)."""
    inv = [0] * p
    for a in range(1, p):
        inv[a] = pow(a, -1, p)
    alpha = next(a for a in range(1, p) if pow(a, (p - 1) // 2, p) == p - 1)
    n = p - 1
    fac = []
    m = n
    q = 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    g = next(c for c in range(1, p) if all(pow(c, (p - 1) // qq, p) != 1 for qq in fac))

    def binom(nn, k):
        r = 1
        for i in range(k):
            r = r * (nn - i) // (i + 1)
        return r

    INF = p

    def fibres(d):
        num = [0] * (d + 1)
        den = [0] * d
        for i in range(d // 2 + 1):
            num[d - 2 * i] = binom(d, 2 * i) * pow(alpha, i, p) % p
        for i in range((d - 1) // 2 + 1):
            den[d - 2 * i - 1] = binom(d, 2 * i + 1) * pow(alpha, i, p) % p
        dn = d
        while dn > 0 and num[dn] == 0:
            dn -= 1
        dd = d - 1
        while dd > 0 and den[dd] == 0:
            dd -= 1

        def ev(coeffs, x, deg):
            s = 0
            for i in range(deg, -1, -1):
                s = (s * x + coeffs[i]) % p
            return s

        buckets = {}
        for x in range(p):
            qx = ev(den, x, dd)
            t = INF if qx == 0 else ev(num, x, dn) * inv[qx] % p
            buckets.setdefault(t, []).append(x)
        if dn > dd:
            tinf = INF
        elif dn < dd:
            tinf = 0
        else:
            tinf = num[dn] * inv[den[dd]] % p
        buckets.setdefault(tinf, []).append(INF)
        out = []
        covered = 0
        for xs in buckets.values():
            covered += len(xs)
            if len(xs) == d:
                out.append(tuple(xs))
        assert covered == p + 1
        assert len(out) == (p + 1) // d
        assert sum(len(f) for f in out) == p + 1
        return out

    by_d = {}
    for d in {d for _, d in pairs}:
        assert (p + 1) % d == 0 and p % d != 0
        by_d[d] = fibres(d)
    mus = {}
    for N in {N for N, _ in pairs}:
        assert (p - 1) % N == 0
        z = pow(g, (p - 1) // N, p)
        mus[N] = [pow(z, i, p) for i in range(N)]
    best = {(N, d): 0 for N, d in pairs}
    seen = 0
    for a in range(p):
        for b in range(p):
            for c in range(p):
                for d0 in range(p):
                    if (a * d0 - b * c) % p == 0:
                        continue
                    first = a or b or c or d0
                    if first != 1:
                        continue
                    seen += 1
                    images = {}
                    for N in mus:
                        im = [0] * (p + 1)
                        aa, bb, cc, dd = a, b, c, d0
                        for x in mus[N]:
                            denx = (cc * x + dd) % p
                            if denx == 0:
                                im[INF] = 1
                            else:
                                im[(aa * x + bb) * inv[denx] % p] = 1
                        images[N] = im
                    for N, d in pairs:
                        if d > N:
                            continue
                        im = images[N]
                        nprime = 0
                        for f in by_d[d]:
                            if all(im[x] for x in f):
                                nprime += 1
                        if nprime > best[(N, d)]:
                            best[(N, d)] = nprime
    assert seen == p * (p - 1) * (p + 1)
    return best


def witness_two_fibres(p, N, d, matrix):
    """Number of degree-d Rédei fibres, least nonsquare, inside the image of mu_N under one matrix."""
    a, b, c, d0 = matrix
    assert (a * d0 - b * c) % p != 0
    inv = [0] * p
    for x in range(1, p):
        inv[x] = pow(x, -1, p)
    alpha = next(x for x in range(1, p) if pow(x, (p - 1) // 2, p) == p - 1)
    n = p - 1
    fac = []
    m = n
    q = 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    g = next(x for x in range(1, p) if all(pow(x, (p - 1) // qq, p) != 1 for qq in fac))
    z = pow(g, (p - 1) // N, p)
    mu = [pow(z, i, p) for i in range(N)]

    def binom(nn, k):
        r = 1
        for i in range(k):
            r = r * (nn - i) // (i + 1)
        return r

    INF = p
    num = [0] * (d + 1)
    den = [0] * d
    for i in range(d // 2 + 1):
        num[d - 2 * i] = binom(d, 2 * i) * pow(alpha, i, p) % p
    for i in range((d - 1) // 2 + 1):
        den[d - 2 * i - 1] = binom(d, 2 * i + 1) * pow(alpha, i, p) % p
    dn, dd = d, d - 1
    while dn > 0 and num[dn] == 0:
        dn -= 1
    while dd > 0 and den[dd] == 0:
        dd -= 1

    def ev(coeffs, x, deg):
        s = 0
        for i in range(deg, -1, -1):
            s = (s * x + coeffs[i]) % p
        return s

    buckets = {}
    for x in range(p):
        qx = ev(den, x, dd)
        t = INF if qx == 0 else ev(num, x, dn) * inv[qx] % p
        buckets.setdefault(t, []).append(x)
    buckets.setdefault(INF, []).append(INF)
    fibs = [tuple(xs) for xs in buckets.values() if len(xs) == d]
    im = [0] * (p + 1)
    for x in mu:
        denx = (c * x + d0) % p
        if denx == 0:
            im[INF] = 1
        else:
            im[(a * x + b) * inv[denx] % p] = 1
    return sum(1 for f in fibs if all(im[x] for x in f))


def above_line(p, d):
    """(p + 1)/d - 1 > (p + 2d - 2)/(2d) iff d < (p + 4)/4."""
    return 4 * d < p + 4


def main():
    # index 1: maximum (p + 1)/d - 1, crossing the uniqueness line exactly
    # when d < (p + 4)/4. Includes the boundary d = 38 at p = 113, which
    # meets the count and stays on the safe side of the line.
    index1 = {
        17: [(16, 3), (16, 6), (16, 9)],
        41: [(40, 3), (40, 6), (40, 7)],
        97: [(96, 7), (96, 14)],
        113: [(112, 3), (112, 6), (112, 19), (112, 38)],
    }
    # index > 1. None of these cross the uniqueness line. The 2-power rows
    # are not bounded by 1: (113, 16, 3) has two fibres.
    proper = {
        17: [(4, 3), (8, 3), (8, 6)],
        41: [(8, 3), (8, 6), (8, 7), (10, 3), (10, 6), (10, 7),
             (20, 3), (20, 6), (20, 7)],
        97: [(8, 7), (16, 7), (16, 14), (32, 7), (32, 14), (48, 7), (48, 14)],
        113: [(8, 3), (8, 6), (16, 3), (16, 6)],
    }
    # Locked values. (113, 16, 3) = 2 is the counterexample to "at most one
    # fibre in a Möbius image of a proper 2-power subgroup".
    sharp = {
        (17, 8, 3): 1,
        (41, 8, 3): 1,
        (41, 20, 3): 3,
        (97, 32, 7): 1,
        (97, 48, 7): 2,
        (113, 16, 3): 2,
    }

    for p in index1:
        pairs = index1[p] + proper[p]
        best = survey(p, pairs)
        for N, d in pairs:
            nprime = best[(N, d)]
            idx = (p - 1) // N
            if idx == 1:
                assert nprime == (p + 1) // d - 1
                crosses = 2 * d * nprime > (p - 1) + 2 * d - 1
                assert crosses == above_line(p, d)
            else:
                assert 2 * d * nprime <= N + 2 * d - 1
            if (p, N, d) in sharp:
                assert nprime == sharp[(p, N, d)]
    # Two degree-3 fibres inside one image of mu_16 over F_113.
    # Index (113 - 1)/16 = 7, and 2 does not exceed (16 + 6 - 1)/6.
    # The witness is the normalized matrix (0, 1, 1, 13).
    assert sharp[(113, 16, 3)] == 2
    assert (16 & (16 - 1)) == 0 and (113 - 1) // 16 == 7
    assert 2 * 3 * 2 <= 16 + 2 * 3 - 1
    assert witness_two_fibres(113, 16, 3, (0, 1, 1, 13)) == 2
    print("o026zzzl ok")


if __name__ == "__main__":
    main()
