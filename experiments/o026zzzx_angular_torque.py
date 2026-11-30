"""A second beta is a torque on the sectors of x |-> x^M.

Angular momentum on mu_N is rotation by mu_M. The sectors are the fibres
of x |-> x^M. Two twisted shifts of one locator that meet in the same
target at different betas produce a torque polynomial. Each sector meets
that polynomial in at most s' - 1 points.

[P] If the larger shift is s', a second beta meets each fibre of x^M in
    at most s' - 1 points, in every characteristic that does not divide N.
    At N = 2^20 and M = 8192 this forbids every larger shift s' <= 64:
    128 * 63 = 8064 < 8191, while 128 * 64 = 8192 = 8191 + 1.
[P] A hole, a fibre of x^M minus one point, has constant-to-leading ratio
    beta/sigma at every shift, so a second beta is impossible at every
    shift.
[P] Over C, a step-1 ratio break has no equal-modulus root set when M is
    a power of 2. The exponent 2s - M + 1 is odd and nonzero. This does
    not descend to the prize prime.
[T] Over F_257 every (M-1)-subset of mu_16, at M = 4 and at M = 8, has no
    target realised at two betas. Hole ratios agree over F_257 and F_65537.
    On the source {0, 1, 8} the shifts 1 and 3 share {0, 7, 8} at beta = 1,
    and the torque vanishes there but not at beta' = 2.

Runtime about ten seconds.
The prize is not proved.
"""

import itertools


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def poly_add(a, b, p):
    n = max(len(a), len(b))
    out = [0] * n
    for i, c in enumerate(a):
        out[i] = (out[i] + c) % p
    for i, c in enumerate(b):
        out[i] = (out[i] + c) % p
    return trim(out)


def poly_mul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            out[i + j] = (out[i + j] + ca * cb) % p
    return trim(out)


def poly_scale(a, s, p):
    return trim([(c * s) % p for c in a])


def eval_poly(a, x, p):
    v = 0
    for c in reversed(a):
        v = (v * x + c) % p
    return v


def domain(p, N):
    w = pow(3, (p - 1) // N, p)
    return [pow(w, i, p) for i in range(N)]


def locator(exps, dom, p):
    c = [1]
    for i in exps:
        a = dom[i]
        nc = [0] * (len(c) + 1)
        for t, co in enumerate(c):
            nc[t + 1] = (nc[t + 1] + co) % p
            nc[t] = (nc[t] - a * co) % p
        c = nc
    inv = pow(c[-1], p - 2, p)
    return [x * inv % p for x in c]


def prize_arithmetic():
    assert (1 << 20) // (1 << 13) == 128
    assert 128 * 63 == 8064
    assert 8064 < 8191
    assert 128 * 64 == 8192
    assert 8192 == 8191 + 1
    # step-1 archimedean exponent: odd and nonzero for every break
    M = 1 << 13
    for s in (1, 2, 64, 65, M // 2, M - 2):
        e = 2 * s - M + 1
        assert e % 2 == 1
        assert e != 0


def torque_on_witness():
    p, N, M = 257, 16, 4
    dom = domain(p, N)
    lam = locator((0, 1, 8), dom, p)
    assert lam == [249, 256, 8, 1]
    s, sp = 1, 3
    delta = sp - s
    Mlen = M
    # Q_u coefficients
    def Qu(u):
        return [lam[Mlen - u + j] for j in range(u)]

    W = [lam[Mlen - sp + t] for t in range(delta)]
    # Q_sp == W + x^delta Q_s
    qs = Qu(s)
    qsp = Qu(sp)
    shifted = [0] * delta + qs
    total = poly_add(W, shifted, p)
    assert total == qsp
    assert qsp == [256, 8, 1]

    beta = 1
    # Phi = (x^M - beta') W + (beta - beta') x^delta Q_s
    # at beta' = beta the second term drops
    xM = [0] * M + [1]
    phi_eq = poly_add(poly_mul(poly_add(xM, [-beta], p), W, p), [], p)
    target = (0, 7, 8)
    for i in target:
        assert eval_poly(phi_eq, dom[i], p) == 0
    # a different beta does not vanish on the whole target
    beta_p = 2
    second = poly_scale([0] * delta + qs, (beta - beta_p) % p, p)
    phi_ne = poly_add(poly_mul(poly_add(xM, [(-beta_p) % p], p), W, p), second, p)
    vals = [eval_poly(phi_ne, dom[i], p) for i in target]
    assert vals == [249, 4, 8]
    assert any(v != 0 for v in vals)

    # fibre occupancy of the target under x |-> x^M, against s' - 1
    fibres = {}
    for i in target:
        eta = pow(dom[i], M, p)
        fibres[eta] = fibres.get(eta, 0) + 1
    assert max(fibres.values()) == sp - 1 == 2
    assert sorted(fibres.values()) == [1, 2]


def hole_ratios(p, N, M):
    dom = domain(p, N)
    # fibres of x^M: group exponents by (i * M) mod N, i.e. i mod (N/M)? 
    # point dom[i]^M = w^{i M} = w_base^{i mod (N/M)} wait.
    # fibre of value w^{M r} consists of exponents r, r+N/M, r+2N/M, ... 
    step = N // M
    holes = 0
    for omitted_base in range(step):
        fibre = [omitted_base + t * step for t in range(M)]
        for omit in fibre:
            exps = [e for e in fibre if e != omit]
            lam = locator(exps, dom, p)
            sigma = dom[omit]
            # const/lead of every genuine remainder is beta/sigma
            seen = {}
            for s in range(1, M):
                lead = lam[M - 1 - s]
                const_coeff = lam[M - s]  # coefficient of the beta term at degree 0
                assert lead != 0 and const_coeff != 0
                ratio_unit = const_coeff * pow(lead, p - 2, p) % p
                assert ratio_unit == pow(sigma, p - 2, p)
                # every splitting beta
                betas = set()
                for i, a in enumerate(dom):
                    pk = 1
                    A = B = 0
                    for k in range(s):
                        B = (B + lam[k + M - s] * pk) % p
                        pk = pk * a % p
                    for k in range(s, M):
                        A = (A + lam[k - s] * pk) % p
                        pk = pk * a % p
                    if B:
                        betas.add((-A * pow(B, p - 2, p)) % p)
                for beta in betas:
                    roots = []
                    for i, z in enumerate(dom):
                        pk = 1
                        val = 0
                        for k in range(M):
                            coef = lam[k - s] if k >= s else beta * lam[k + M - s] % p
                            val = (val + coef * pk) % p
                            pk = pk * z % p
                        if val == 0:
                            roots.append(i)
                    if len(roots) == M - 1:
                        key = tuple(roots)
                        seen.setdefault(key, set()).add(beta)
            for bs in seen.values():
                assert len(bs) == 1
            holes += 1
    assert holes == N


def two_beta_census(p, N, M):
    dom = domain(p, N)
    pows = [[1] * M for _ in range(N)]
    for i, a in enumerate(dom):
        for k in range(1, M):
            pows[i][k] = pows[i][k - 1] * a % p
    collisions = 0
    hits = 0
    for S in itertools.combinations(range(N), M - 1):
        lam = locator(S, dom, p)
        seen = {}
        for s in range(1, M):
            if lam[M - 1 - s] % p == 0 or lam[M - s] % p == 0:
                continue
            betas = set()
            for i in range(N):
                pw = pows[i]
                A = B = 0
                for k in range(s):
                    B += lam[k + M - s] * pw[k]
                for k in range(s, M):
                    A += lam[k - s] * pw[k]
                B %= p
                A %= p
                if B:
                    betas.add((-A * pow(B, p - 2, p)) % p)
            for beta in betas:
                roots = []
                for i in range(N):
                    pw = pows[i]
                    val = 0
                    for k in range(s):
                        val += (beta * lam[k + M - s] % p) * pw[k]
                    for k in range(s, M):
                        val += lam[k - s] * pw[k]
                    if val % p == 0:
                        roots.append(i)
                if len(roots) == M - 1:
                    seen.setdefault(tuple(roots), set()).add(beta)
                    hits += 1
        for bs in seen.values():
            if len(bs) > 1:
                collisions += 1
    return collisions, hits


def step_one_shape():
    """A synthetic step-1 ratio break is a scalar times Q(kappa x)."""
    p = 257
    M, s = 8, 3
    kappa, mu = 3, 5
    assert mu != kappa
    b = M - s - 1
    # lambda_j = lambda_0 * kappa^j for j <= b, then * mu afterwards, monic at the end
    lam = [0] * M
    lam[M - 1] = 1
    for i in range(M - 2, -1, -1):
        ratio = mu if (i + 1) >= (M - s) else kappa
        lam[i] = lam[i + 1] * pow(ratio, p - 2, p) % p
    rho = mu * pow(kappa, p - 2, p) % p
    # Q(t) = sum_{j=0}^b t^j + sum_{k=1}^s rho^k t^{b+k}
    # Lambda(x) should equal mu^{-s} kappa^{-b} Q(kappa x)
    scale = pow(mu, (-s) % (p - 1), p) * pow(kappa, (-b) % (p - 1), p) % p
    got = [0] * M
    for j in range(b + 1):
        got[j] = scale * pow(kappa, j, p) % p
    for k in range(1, s + 1):
        got[b + k] = scale * pow(rho, k, p) * pow(kappa, b + k, p) % p
    assert got == lam


def moduli_leave_the_circle():
    # numerical witness of the archimedean step, not the proof
    import numpy as np

    def coeffs(M, s, rho):
        b = M - s - 1
        a = [1] * (b + 1)
        for k in range(1, s + 1):
            a.append(rho ** k)
        return a

    c = coeffs(8, 3, 2.0)
    mags = np.abs(np.roots(c[::-1]))
    assert float(np.max(mags) - np.min(mags)) > 0.02
    c2 = coeffs(8, 3, 0.5)
    mags2 = np.abs(np.roots(c2[::-1]))
    assert float(np.max(mags2) - np.min(mags2)) > 0.5
    c1 = coeffs(8, 3, 1.0)
    rts1 = np.roots(c1[::-1])
    assert float(np.max(np.abs(np.abs(rts1) - 1.0))) < 1e-8


def main():
    prize_arithmetic()
    torque_on_witness()
    step_one_shape()
    hole_ratios(257, 16, 4)
    hole_ratios(257, 16, 8)
    hole_ratios(65537, 32, 16)
    c4, h4 = two_beta_census(257, 16, 4)
    c8, h8 = two_beta_census(257, 16, 8)
    assert c4 == 0 and h4 == 1072
    assert c8 == 0 and h8 == 2480
    moduli_leave_the_circle()
    print("o026zzzx ok", h4, h8)
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
