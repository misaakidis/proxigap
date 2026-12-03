"""Round note §349: the orbit pencil attacks rung 3M - 1, and at BLS12-381 rung 12287 (about a minute).

Construction (better.codes `OrbitPencil.lean`, leaderboard record for koalaIRS12, transplanted to a prime field).
C = RS[F, mu_n, k], M | k, L = n/M, z = x^M (fibre label in mu_L).  Core: M - 1 points of the fibre z = 1, locator R.
Family: N-subsets U of the other L - 1 labels, N = k/M + k_top + 2, with equal product of labels and equal top k_top
coefficients of V_U(Y) = prod_{y in U}(Y - y).  For alpha not in mu_L or {0}:
    f2 = -R/(z - alpha),   f1 = R V_{U0}(z)/(z (z - alpha)),   gamma(U) = (V_{U0}(alpha) - V_U(alpha))/alpha.

Claims.
 (a) [P] On T(U) = core + fibres(U), |T| = k + M(k_top + 3) - 1, f1 + gamma(U) f2 = R(x) Q_U(x^M) with
     V_{U0} - V_U - gamma Y = Y (Y - alpha) Q_U and deg Q_U <= k/M - 1, so the line value is a codeword there.
 (b) [P] f2 agrees with every codeword on at most k + M - 1 points, so s_v is outside every span at this rung.
 (c) [P] gamma(U) = gamma(W) iff V_U(alpha) = V_W(alpha); for a sub-family of size s and alpha uniform outside
     mu_L + {0}, the expected number of colliding pairs is at most C(s,2) (N - 1)/(|F| - L - 1).
 (d) [T] Exact check in a prime field: n = 256, M = 16 (rung 47) and n = 512, M = 32 (rung 95); every sampled member
     agrees on T(U), f2 fails to fit on k + M points, all challenges in the family are distinct.
 (e) [P] arithmetic, BLS12-381 (n = 2^20, k = 2^19, |F| = r): M = 4096, k_top = 0, N = 130 of 255 labels; a product
     class holds >= C(255,130)/256 = 2^242.6 subsets; with s = 2^127.36 the expected colliding pairs are < 59, so some
     alpha gives more than r 2^-128 distinct bad challenges on one line at rung 12287 (delta = 0.488282).
     Rung monotonicity then makes rung 8193 unsafe: the answer point a* = 8193 is retracted [X].
 (f) [P] arithmetic, the other prize rates at BLS12-381: rate 1/4 and 1/8 also reach rung 12287; rate 1/16 reaches
     6143 (M = 2048).
"""
import itertools, math, random
from collections import defaultdict


def isprime(q):
    if q < 2: return False
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if q % a == 0: return q == a
    d, s = q - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, q)
        if x in (1, q - 1): continue
        for _ in range(s - 1):
            x = x * x % q
            if x == q - 1: break
        else: return False
    return True


def check_horizon(n, M, members, rng):
    p = (1 << 61) // n * n + 1
    while not isprime(p): p += n
    k = n // 2; N = k // M + 2
    g = next(g for g in range(2, 1000) if pow(pow(g, (p - 1) // n, p), n // 2, p) != 1)
    w = pow(g, (p - 1) // n, p)
    X = [pow(w, i, p) for i in range(n)]
    z = [pow(x, M, p) for x in X]
    fib = defaultdict(list)
    for i, zz in enumerate(z): fib[zz].append(i)
    core = fib[1][1:]
    outer = [y for y in fib if y != 1]
    inv = lambda a: pow(a, p - 2, p)
    def polmul(a, b):
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
        return r
    def peval(c, x):
        v = 0
        for co in reversed(c): v = (v * x + co) % p
        return v
    def V(U):
        c = [1]
        for y in U: c = polmul(c, [(-y) % p, 1])
        return c
    Rc = [1]
    for i in core: Rc = polmul(Rc, [(-X[i]) % p, 1])
    classes = defaultdict(list)
    for U in itertools.combinations(sorted(outer), N):
        prod = 1
        for y in U: prod = prod * y % p
        classes[prod].append(U)
    Fam = max(classes.values(), key=len)
    U0 = Fam[0]; V0 = V(U0)
    while True:
        alpha = rng.randrange(2, p)
        if alpha not in fib: break
    f2 = [(-peval(Rc, X[i]) * inv(z[i] - alpha)) % p for i in range(n)]
    f1 = [peval(Rc, X[i]) * peval(V0, z[i]) % p * inv(z[i] * (z[i] - alpha) % p) % p for i in range(n)]
    def fits(pts, vals, deg):
        xs, ys = pts[:deg], vals[:deg]
        ws = []
        for j, xj in enumerate(xs):
            den = 1
            for m, xm in enumerate(xs):
                if m != j: den = den * (xj - xm) % p
            ws.append(ys[j] * inv(den) % p)
        for x, v in zip(pts[deg:], vals[deg:]):
            full = 1
            for xm in xs: full = full * (x - xm) % p
            s = sum(wj * full % p * inv(x - xj) % p for wj, xj in zip(ws, xs)) % p
            if s != v: return False
        return True
    sample = Fam if len(Fam) <= members else rng.sample(Fam, members)
    agree = 0
    for U in sample:
        gU = (peval(V0, alpha) - peval(V(U), alpha)) * inv(alpha) % p
        T = core + [i for y in U for i in fib[y]]
        agree += fits([X[i] for i in T], [(f1[i] + gU * f2[i]) % p for i in T], k)
    T0 = core + [i for y in U0 for i in fib[y]]
    f2_fits = fits([X[i] for i in T0[:k + M]], [f2[i] for i in T0[:k + M]], k)
    gammas = {(peval(V0, alpha) - peval(V(U), alpha)) * inv(alpha) % p for U in Fam}
    rung = len(core) + N * M - k
    return rung, len(sample), agree, f2_fits, len(Fam), len(gammas)


def lc(n, k):
    return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / math.log(2)


R_BLS = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001


def best_rung(n, k, lr, budget):
    best = (0, None)
    for s in range(3, 20):
        M = 2 ** s
        if k % M: continue
        L = n // M - 1
        for kt in range(0, 64):
            N = k // M + kt + 2
            if N > L: break
            fam = lc(L, N) - math.log2(n // M) - kt * lr
            if fam < budget + 0.5: break
            a = M * (kt + 3) - 1
            if a > best[0]: best = (a, (M, kt, N, fam))
    return best


if __name__ == "__main__":
    rng = random.Random(349)
    for n, M, exp_rung in ((256, 16, 47), (512, 32, 95)):
        rung, smp, agree, f2_fits, fam, dist = check_horizon(n, M, 25, rng)
        print(f"(d) n={n} M={M}: rung {rung}, agreement on {agree}/{smp}, f2 fits k+M points: {f2_fits}, "
              f"family {fam}, distinct challenges {dist}")
        assert rung == exp_rung == 3 * M - 1 and agree == smp and not f2_fits and dist == fam
    # (e) BLS12-381
    lr = math.log2(R_BLS); budget = lr - 128; n, k = 2 ** 20, 2 ** 19
    assert 254.85 < lr < 254.86
    M, N, L = 4096, 130, 255
    fam = lc(L, N) - math.log2(256)
    assert M * (N - 2) == k and fam > 242.5
    s = 2 ** (budget + 0.5)
    expected_pairs = s * s / 2 * (N - 1) / (R_BLS - L - 1)
    assert expected_pairs < 59 and s - 2 * 59 > 2 ** budget
    rung = (M - 1) + N * M - k
    assert rung == 12287
    print(f"(e) BLS12-381: rung {rung}, delta {0.5 - rung / n:.6f}; family 2^{fam:.1f}; sub-family 2^{budget + 0.5:.2f}; "
          f"expected colliding pairs {expected_pairs:.1f}; distinct bad challenges > r 2^-128 = 2^{budget:.2f}")
    a, info = best_rung(n, k, lr, budget)
    assert a == 12287 and info[:2] == (4096, 0)
    # (f) the other prize rates
    rates = {}
    for den in (2, 4, 8, 16):
        a, info = best_rung(n, n // den, lr, budget); rates[den] = (a, info[0])
    print("(f) best rung by rate 1/2, 1/4, 1/8, 1/16:", {f"1/{d}": v for d, v in rates.items()})
    assert rates == {2: (12287, 4096), 4: (12287, 4096), 8: (12287, 4096), 16: (6143, 2048)}
    print("ok")
