"""Round note §361: the cheap block is the domain's group law; one block economy predicts every answer point
(about twenty seconds).

Claims.
 (a) [P] Additive orbit pencil.  For RS on an F_2-subspace D with a subspace W (|W| = M) and pi = subspace polynomial
     of W, take a core of M - 1 points of W (locator R) and N = k/M + 2 nonzero labels in pi(D) with EQUAL SUM.  With
     f2 = R/(pi + alpha), f1 = R V_U0(pi)/(pi + alpha), gamma(U) = V_U0(alpha) + V_U(alpha), the sums make
     deg(V_U0 - V_U) <= N - 2 and gamma kills the root alpha, so f1 + gamma f2 = R Q(pi) with deg Q <= N - 3 on
     core + fibres(U): rung 3M - 1.  The product of labels (multiplicative domains, §349) and the sum of labels
     (additive domains) are the same block: the group law of the domain, costing log2 L bits.
 (b) [T] Exact check in GF(2^20) = GF(2)[x]/(x^20 + x^3 + 1), D = first 2^8 bit patterns: M = 4 (rung 11) and M = 8
     (rung 23), all sampled members agree, f2 fails to fit on k + M points, all challenges distinct.
 (c) [D] Block economy: rung = M (blocks) - 1, blocks = core + pole + group law + paid coefficients, each paid
     coefficient costing log2 of the field its coefficients live in; maximise subject to
     log2 C(L-1, N) - log2 L - (paid) * cost >= log2(eps |F|).  It gives BLS12-381 rung 12287 (§349),
     better.codes koalaIRS12 rung 8703 (their record), and predicts for better.codes' binary profile (n = 2^21,
     |F| = 2^192, BF64 coefficients) rung 49151 at M = 16384: delta* = 999425/2^21 = 0.4765625, spot-check score
     119.54 bits, against the current binary record 128.00.
"""
import math, random

MOD = (1 << 20) | (1 << 3) | 1; DEG = 20


def mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> DEG: a ^= MOD
    return r


def inv(a):
    r, e = 1, (1 << DEG) - 2
    while e:
        if e & 1: r = mul(r, a)
        a = mul(a, a); e >>= 1
    return r


def additive_check(d, j, rng):
    n = 1 << d; M = 1 << j; k = n // 2; N = k // M + 2
    D = list(range(n)); W = list(range(M))
    def pi(t):
        r = 1
        for w in W: r = mul(r, t ^ w)
        return r
    z = [pi(t) for t in D]
    fib = {}
    for t, zz in zip(D, z): fib.setdefault(zz, []).append(t)
    core = fib[0][1:]; labels = [y for y in fib if y != 0]
    def R(t):
        r = 1
        for c in core: r = mul(r, t ^ c)
        return r
    def V(U, x):
        r = 1
        for y in U: r = mul(r, x ^ y)
        return r
    buckets = {}
    for _ in range(3000):
        U = tuple(sorted(rng.sample(labels, N))); s = 0
        for y in U: s ^= y
        buckets.setdefault(s, set()).add(U)
    fam = list(max(buckets.values(), key=len)); U0 = fam[0]
    while True:
        alpha = rng.randrange(1, 1 << DEG)
        if alpha not in fib: break
    f2 = [mul(R(t), inv(zz ^ alpha)) for t, zz in zip(D, z)]
    f1 = [mul(mul(R(t), V(U0, zz)), inv(zz ^ alpha)) for t, zz in zip(D, z)]
    def fits(pts, vals, deg):
        xs, ys = pts[:deg], vals[:deg]; ws = []
        for i, xi in enumerate(xs):
            den = 1
            for m_, xm in enumerate(xs):
                if m_ != i: den = mul(den, xi ^ xm)
            ws.append(mul(ys[i], inv(den)))
        for x, v in zip(pts[deg:], vals[deg:]):
            full = 1
            for xm in xs: full = mul(full, x ^ xm)
            s = 0
            for wi, xi in zip(ws, xs): s ^= mul(mul(wi, full), inv(x ^ xi))
            if s != v: return False
        return True
    smp = fam[:6]; ok = 0
    for U in smp:
        g = V(U0, alpha) ^ V(U, alpha)
        T = core + [t for y in U for t in fib[y]]
        ok += fits(T, [f1[t] ^ mul(g, f2[t]) for t in T], k)
    T0 = core + [t for y in U0 for t in fib[y]]
    f2fit = fits(T0[:k + M], [f2[t] for t in T0[:k + M]], k)
    gam = {V(U0, alpha) ^ V(U, alpha) for U in fam}
    return len(core) + N * M - k, ok, len(smp), f2fit, len(gam), len(fam)


def lc(n, k):
    if k < 0 or k > n: return -1e9
    return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / math.log(2)


def economy(n, k, budget, coef_bits):
    best = (0,)
    for s in range(1, 22):
        M = 2 ** s
        if k % M or n % M: continue
        L = n // M
        for kt in range(0, 400):
            N = k // M + kt + 2
            fam = lc(L - 1, N) - math.log2(L) - kt * coef_bits
            if fam < budget + 0.5: break
            best = max(best, (M * (kt + 3) - 1, M, kt))
    return best


if __name__ == "__main__":
    rng = random.Random(361)
    for d, j in ((8, 2), (8, 3)):
        rung, ok, smp, f2fit, g, fam = additive_check(d, j, rng)
        print(f"(b) n=2^{d}, M=2^{j}: rung {rung}, agreement {ok}/{smp}, f2 fits k+M: {f2fit}, distinct {g}/{fam}")
        assert rung == 3 * (1 << j) - 1 and ok == smp and not f2fit and g == fam
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
    bls = economy(2 ** 20, 2 ** 19, math.log2(r) - 128, math.log2(r))
    koala = economy(2 ** 18, 2 ** 17, 186 - 128, 31)
    binary = economy(2 ** 21, 2 ** 20, 192 - 128, 64)
    print("(c) BLS12-381:", bls, " koalaIRS12:", koala, " binary:", binary)
    assert bls == (12287, 4096, 0) and koala == (8703, 512, 14) and binary == (49151, 16384, 0)
    n = 2 ** 21; a = binary[0]; delta = 1 - (n // 2 + a) / n
    assert n - n // 2 - a == 999425 and abs(-128 * math.log2(1 - delta) - 119.54) < 0.01
    # distinctness at the binary instance: NN = 2^64 + 1 challenges, union bound NN^2 * N < 2^192
    assert (2 ** 64 + 1) ** 2 * 66 < 2 ** 192
    print(f"(c) binary prediction: delta* = 999425/2^21 = {delta:.7f}, score {-128 * math.log2(1 - delta):.2f} bits")
    print("ok")
