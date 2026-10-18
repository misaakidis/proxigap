"""o026tq -- the Kummer cover, the inert-fibre Frobenius and the shift dichotomy (framework section 390).
RS[F_p, mu_n, k], p = 1 mod n, n a power of 2.  The group mu_n is the Galois group of the Kummer cover X -> X^n = T of the line over F_p.
The domain is the fibre over T = 1, where Frobenius is trivial; over an inert place it is a shift of the domain.

Claims.
  (1) [P] inert fibre.  For omega of exact order n' | n and c with c^((p-1)/n') = omega, X^(n') - c is irreducible (the Frobenius orbit
          of X is X, omega X, omega^2 X, ..., of size n'), and f(X)^p = f(omega X) mod (X^(n') - c) for every f in F_p[X]; on the split
          fibre X^n - 1 the same computation gives f^p = f.  [T] at (p, n') = (97, 32), (257, 256), (7681, 512), (12289, 1024), random f of
          degree < 2n'; a square c gives an orbit of size n'/2 (reducible).
  (2) [P] shift dichotomy.  For omega of order m and L(f) = sum_(i=1..s) A_i(X) f(omega^(i-1) X) with B(T) = sum A_i(0) T^(i-1) != 0, the
          kernel on F[X]_(<k) has dimension at most #{j < k : B(omega^j) = 0} <= (s-1) ceil(k/m) (triangular in the monomial basis,
          diagonal B(omega^j)); attained by constant coefficients.  [T] n = 64, k = 32, s = 3, m = 64 .. 4, B with both roots in <omega>:
          constant operators give exactly 2 ceil(32/m) (2 at m >= k, 16 at m = 4); random operators with the same B never exceed it.
          So the dimension s - 1 of the capacity mechanism needs m >= k; residue determinacy is available at every m from places of
          degree d with dm >= k, so the dimension count is what separates the two kinds of shift.
  (3) [P] for m < k the shift-invariant structure is interleaving: f = sum_(r<m) X^r f_r(X^m), deg f_r < k/m, and
          f(c zeta_m^i) = sum_r zeta_m^(ri) c^r f_r(c^m), so agreement on a full coset of mu_m is agreement of (f_r(t))_r at t = c^m:
          on unions of cosets RS[mu_n, k] is RS[mu_(n/m), k/m] interleaved m times.  [T] n = 64, k = 32, m = 8 and 4, random f.
  (4) [P] window theorem.  The shift-window interpolation (A_0 of degree < D + k, A_1..A_s of degree <= D, one constraint per x in mu_n)
          has a solution once (s+1)(D+1) + k - 1 > n and certifies an agreement set E only through its complete windows
          {x, omega x, ..., omega^(s-1) x} in E, needing k + floor((n-k+1)/(s+1)) of them.  Along a generator omega = zeta^u (u odd) E is a
          union of arcs of the u-order and has sum (l - s + 1)^+ windows, so a certified E has |E_short| + (s-1)#long <= a - floor((n-k+1)/(s+1))
          at rung a = |E| - k.  At the answer rung (n = 2^20, k = 2^19, a = 8193) this forces s >= 63 and at most 32 long arcs, so a union of
          cosets of mu_m with m >= 64 (the attack families: m = 4096 and 8192) is never certified, with or without one extra point.
          On position-localised coset unions (one arc of classes) the same count certifies from 21 extra cosets of mu_4096 or 14 of
          mu_8192 (rungs 2^16.39, 2^16.81), closer to the answer point than Johnson's 2^17.73.
          [T] the arc formula against direct window counts at n = 64; at n = 64, k = 16 the interpolation recovers f from a single arc at
          the threshold and the recovery identity fails on a coset union of at least the same size.
  (5) [P arithmetic, D model] a characteristic-free count.  Under section 367's random model (monomial pencil, |S| = C(256,126) level-256
          configurations, census C(128,63) = 2^124.15, accidents |S|/p with uniform ratios) the expected number of distinct bad ratios at p is
          census + p(1 - exp(-|S|/p^2)), whose maximum over p is 2^125.75, at p = 2^125.65.  A bound on distinct bad ratios proved for
          every prime at once must exceed it: BLS12-381's budget eps*|F| = 2^126.86 does, BN254's 2^125.60 does not, so at BN254 such a
          proof needs a field-size hypothesis of order |S|/(eps*|F| - census) = 2^126.68.
Runtime: about 3 s.
"""
import math
import random

import numpy as np

random.seed(390)
np.random.seed(390)


def is_prime(q):
    if q < 2:
        return False
    i = 2
    while i * i <= q:
        if q % i == 0:
            return False
        i += 1
    return True


def prime_factors(q):
    out, d = [], 2
    while d * d <= q:
        if q % d == 0:
            out.append(d)
            while q % d == 0:
                q //= d
        d += 1
    if q > 1:
        out.append(q)
    return out


def primitive_root(p):
    qs = prime_factors(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in qs):
            return g


def order(x, p):
    o, y = 1, x % p
    while y != 1:
        y = y * x % p
        o += 1
    return o


# ---------------------------------------------------------------- (1) the inert fibre
def mulmod(a, b, N, c, p):
    full = np.convolve(a, b) % p
    res = full[:N].copy()
    res[:N - 1] = (res[:N - 1] + c * full[N:]) % p
    return res


def reduce_poly(f, N, c, p):
    """f of any length, reduced mod X^N - c."""
    res = np.zeros(N, dtype=np.int64)
    cpow = 1
    for start in range(0, len(f), N):
        chunk = f[start:start + N]
        res[:len(chunk)] = (res[:len(chunk)] + cpow * chunk) % p
        cpow = cpow * c % p
    return res


def powmod(a, e, N, c, p):
    result = np.zeros(N, dtype=np.int64)
    result[0] = 1
    base = a.copy()
    while e:
        if e & 1:
            result = mulmod(result, base, N, c, p)
        base = mulmod(base, base, N, c, p)
        e >>= 1
    return result


def check_inert_fibre():
    for p, N in [(97, 32), (257, 256), (7681, 512), (12289, 1024)]:
        assert is_prime(p) and (p - 1) % N == 0
        g = primitive_root(p)
        c = g                                    # c^((p-1)/N) has order N
        omega = pow(c, (p - 1) // N, p)
        assert order(omega, p) == N
        X = np.zeros(N, dtype=np.int64)
        X[1] = 1
        Xp = powmod(X, p, N, c, p)
        target = np.zeros(N, dtype=np.int64)
        target[1] = omega
        assert np.array_equal(Xp, target), (p, N)  # Frobenius = the shift X -> omega X
        # orbit of X under Frobenius: X^(p^j) = omega^j X, size N, so X^N - c is irreducible
        assert all(pow(omega, j, p) != 1 for j in range(1, N))
        for _ in range(3):
            deg = random.randrange(1, 2 * N)
            f = np.array([random.randrange(p) for _ in range(deg + 1)], dtype=np.int64)
            lhs = powmod(reduce_poly(f, N, c, p), p, N, c, p)
            fw = np.array([f[j] * pow(omega, j, p) % p for j in range(len(f))], dtype=np.int64)
            assert np.array_equal(lhs, reduce_poly(fw, N, c, p)), (p, N)
            # split fibre X^N - 1: Frobenius trivial
            assert np.array_equal(powmod(reduce_poly(f, N, 1, p), p, N, 1, p), reduce_poly(f, N, 1, p))
        # a square c: omega_c has order N/2, the orbit of X halves (X^N - c reducible)
        c2 = g * g % p
        assert order(pow(c2, (p - 1) // N, p), p) == N // 2
    print("(1) inert fibre: f^p = f(omega X) mod X^N - c at 4 (p, N); split fibre f^p = f; square c halves the orbit")


# ---------------------------------------------------------------- linear algebra mod p
def rank_mod_p(rows, p):
    M = [list(r) for r in rows]
    rank, ncols = 0, (len(M[0]) if M else 0)
    for col in range(ncols):
        piv = next((i for i in range(rank, len(M)) if M[i][col] % p), None)
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][col], -1, p)
        M[rank] = [x * inv % p for x in M[rank]]
        for i in range(len(M)):
            if i != rank and M[i][col] % p:
                fct = M[i][col]
                M[i] = [(x - fct * y) % p for x, y in zip(M[i], M[rank])]
        rank += 1
    return rank


def nullspace_vector(rows, ncols, p):
    """a random nonzero vector of the right kernel of rows (mod p)."""
    M = [list(r) for r in rows]
    pivots, rank = [], 0
    for col in range(ncols):
        piv = next((i for i in range(rank, len(M)) if M[i][col] % p), None)
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][col], -1, p)
        M[rank] = [x * inv % p for x in M[rank]]
        for i in range(len(M)):
            if i != rank and M[i][col] % p:
                fct = M[i][col]
                M[i] = [(x - fct * y) % p for x, y in zip(M[i], M[rank])]
        pivots.append(col)
        rank += 1
    free = [c for c in range(ncols) if c not in pivots]
    assert free, "no kernel"
    v = [0] * ncols
    for fc in free:
        v[fc] = random.randrange(1, p)
    for r, pc in enumerate(pivots):
        v[pc] = -sum(M[r][fc] * v[fc] for fc in free) % p
    return v


def polymul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x * y) % p
    return out


def polyeval(f, x, p):
    acc = 0
    for coef in reversed(f):
        acc = (acc * x + coef) % p
    return acc


# ---------------------------------------------------------------- (2) the shift dichotomy
def check_dichotomy():
    p, n, k, s, D = 7681, 64, 32, 3, 4
    zeta = pow(primitive_root(p), (p - 1) // n, p)
    for m in [64, 32, 16, 8, 4]:
        omega = pow(zeta, n // m, p)
        r1, r2 = omega, pow(omega, 2, p)                      # two distinct roots in <omega>
        b = [r1 * r2 % p, (-(r1 + r2)) % p, 1]                 # B(T) = (T - r1)(T - r2)
        roots_hit = sum(1 for j in range(k) if (b[0] + b[1] * pow(omega, j, p) + b[2] * pow(omega, 2 * j, p)) % p == 0)
        bound = (s - 1) * math.ceil(k / m)
        assert roots_hit <= bound

        def kernel_dim(A):
            cols = []
            for j in range(k):
                col = [0] * (k + D)
                for i in range(s):
                    w = pow(omega, i * j, p)
                    for l, a in enumerate(A[i]):
                        col[j + l] = (col[j + l] + a * w) % p
                cols.append(col)
            rows = [[cols[j][r] for j in range(k)] for r in range(k + D)]
            return k - rank_mod_p(rows, p)

        const = [[b[i]] for i in range(s)]
        assert kernel_dim(const) == roots_hit == bound
        worst = 0
        for _ in range(200 if m >= 16 else 40):
            A = [[b[i]] + [random.randrange(p) for _ in range(D)] for i in range(s)]
            worst = max(worst, kernel_dim(A))
        assert worst <= roots_hit <= bound
        if m >= k:
            assert roots_hit == s - 1
        print(f"(2) m = {m:2d}: constant operator kernel {roots_hit} (bound (s-1)ceil(k/m) = {bound}), random operators <= {worst}")


# ---------------------------------------------------------------- (3) interleaving
def check_interleaving():
    p, n, k = 7681, 64, 32
    zeta = pow(primitive_root(p), (p - 1) // n, p)
    for m in [8, 4]:
        zm = pow(zeta, n // m, p)
        f = [random.randrange(p) for _ in range(k)]
        fr = [[f[r + j * m] for j in range(k // m)] for r in range(m)]
        assert all(len(x) == k // m for x in fr)
        for r0 in range(n // m):
            cc = pow(zeta, r0, p)
            t = pow(cc, m, p)
            vec = [pow(cc, r, p) * polyeval(fr[r], t, p) % p for r in range(m)]
            for i in range(m):
                direct = polyeval(f, cc * pow(zm, i, p) % p, p)
                via = sum(pow(zm, r * i, p) * vec[r] for r in range(m)) % p
                assert direct == via
    print("(3) interleaving: f on a coset of mu_m = DFT_m of (c^r f_r(c^m)); RS[mu_64, 32] = RS[mu_(64/m), 32/m] x m on coset unions")


# ---------------------------------------------------------------- (4) the window theorem
def windows_direct(E, n, u, s):
    return sum(1 for e in range(n) if all(((e + i * u) % n) in E for i in range(s)))


def windows_arcs(E, n, u, s):
    if len(E) == n:
        return n
    order_ = [(i * u) % n for i in range(n)]
    start = next(i for i in range(n) if order_[i] not in E)
    total, run = 0, 0
    for i in range(1, n + 1):
        e = order_[(start + i) % n]
        if e in E:
            run += 1
        else:
            total += max(0, run - s + 1)
            run = 0
    return total


def needed_windows(n, k, s):
    return k + (n - k + 1) // (s + 1)


def gw_recovers(n, k, s, E, p, zeta, u):
    """interpolate Q = A_0 + sum A_i Y_i through w on all windows of omega = zeta^u; return whether R(X) = Q(X, f, f(omega X), ..) == 0."""
    omega = pow(zeta, u, p)
    D = (n - k + 1) // (s + 1)                      # smallest D with (s+1)(D+1) + k - 1 > n
    assert (s + 1) * (D + 1) + k - 1 > n
    f = [random.randrange(p) for _ in range(k)]
    pts = [pow(zeta, e, p) for e in range(n)]
    w = [polyeval(f, pts[e], p) if e in E else random.randrange(p) for e in range(n)]
    ncols = (D + k) + s * (D + 1)
    rows = []
    for e in range(n):
        x = pts[e]
        row = [pow(x, l, p) for l in range(D + k)]
        for i in range(s):
            wv = w[(e + i * u) % n]                   # w at omega^i x = zeta^(e + i u)
            row += [pow(x, l, p) * wv % p for l in range(D + 1)]
        rows.append(row)
    v = nullspace_vector(rows, ncols, p)
    A0 = v[:D + k]
    R = A0 + [0] * (k + D)
    for i in range(s):
        Ai = v[D + k + i * (D + 1): D + k + (i + 1) * (D + 1)]
        fsh = [f[j] * pow(omega, i * j, p) % p for j in range(k)]
        prod = polymul(Ai, fsh, p)
        for l, x in enumerate(prod):
            R[l] = (R[l] + x) % p
    return all(x == 0 for x in R)


def check_windows():
    n = 64
    for _ in range(300):
        E = set(random.sample(range(n), random.randrange(1, n)))
        u = random.choice(range(1, n, 2))
        s = random.randrange(1, 9)
        assert windows_direct(E, n, u, s) == windows_arcs(E, n, u, s)
    # toy interpolation: n = 64, k = 16, s = 3, generator omega = zeta^u
    p, k, s, u = 7681, 16, 3, 5
    zeta = pow(primitive_root(p), (p - 1) // n, p)
    need = needed_windows(n, k, s)
    arc_size = need + s - 1                           # a single u-arc with exactly `need` windows
    arc = {(7 + i * u) % n for i in range(arc_size)}
    assert windows_arcs(arc, n, u, s) == need
    ok_arc = sum(gw_recovers(n, k, s, arc, p, zeta, u) for _ in range(5))
    assert ok_arc == 5
    # coset union of mu_4 (residue classes mod 16) of at least the same size: few windows, recovery fails
    I = random.sample(range(16), math.ceil(arc_size / 4))
    cos = {e for e in range(n) if e % 16 in I}
    assert len(cos) >= arc_size and windows_arcs(cos, n, u, s) < need
    ok_cos = sum(gw_recovers(n, k, s, cos, p, zeta, u) for _ in range(5))
    assert ok_cos == 0
    print(f"(4) arc formula = direct count (300 sets); toy n=64 k=16 s=3: single arc of {arc_size} recovered 5/5, "
          f"coset union of {len(cos)} (windows {windows_arcs(cos, n, u, s)} < {need}) 0/5")

    # the answer rung
    n, k, a = 2 ** 20, 2 ** 19, 8193
    s_min = next(s for s in range(1, 10 ** 6) if (n - k + 1) // (s + 1) <= a)
    assert s_min == 63
    best = max(((a - (n - k + 1) // (s + 1)) // (s - 1), s) for s in range(s_min, 5000))
    assert best[0] == 32, best
    print(f"(4) answer rung: window length s >= {s_min}, at most {best[0]} long arcs (at s = {best[1]}); "
          f"a union of cosets of mu_m has >= m long arcs or none, so m >= 64 is never certified (attack families: m = 4096, 8192)")
    # one arc of classes: certified iff m (t - (s - 1)) >= floor((n - k + 1)/(s + 1)) for some s
    for m, t_expect in [(4096, 21), (8192, 14)]:
        t_min = min(s - 1 + -(-((n - k + 1) // (s + 1)) // m) for s in range(2, 2000))
        assert t_min == t_expect, (m, t_min)
        print(f"(4) one arc of cosets of mu_{m}: certified from {t_min} extra cosets, rung 2^{math.log2(t_min * m):.2f} "
              f"(Johnson rung 2^{math.log2(n * (1 - 0.5 - (1 - math.sqrt(0.5)))):.2f})")


# ---------------------------------------------------------------- (5) the characteristic-free count
def check_numerology():
    lg = lambda x: math.log2(x)
    S = math.comb(256, 126)
    census = math.comb(128, 63)
    lS, lc = lg(S), lg(census)
    assert abs(lS - 251.63) < 0.01 and abs(lc - 124.15) < 0.01

    def distinct_bad(lp):                  # log2 of census + p(1 - exp(-|S|/p^2)), p = 2^lp
        x = 2.0 ** (lS - 2 * lp)
        return lg(2.0 ** lc + 2.0 ** lp * (-math.expm1(-x)))

    grid = [100 + i / 1000 for i in range(60000)]
    vals = [distinct_bad(t) for t in grid]
    i_max = max(range(len(grid)), key=lambda i: vals[i])
    lmax, lp_star = vals[i_max], grid[i_max]
    assert abs(lmax - 125.75) < 0.01 and abs(lp_star - 125.65) < 0.05, (lmax, lp_star)
    for name, lpf in [("BLS12-381", 254.86), ("BN254", 253.60)]:
        lB = lpf - 128
        threshold = lS - lg(2.0 ** lB - 2.0 ** lc)
        print(f"(5) {name}: budget 2^{lB:.2f}, max over primes of the random-model count 2^{lmax:.2f} at p = 2^{lp_star:.2f}; "
              f"{'consistent at every prime' if lB > lmax else f'needs |F| >= 2^{threshold:.2f}'}")
        if name == "BLS12-381":
            assert lB > lmax
        else:
            assert lB < lmax and abs(threshold - 126.68) < 0.01


if __name__ == "__main__":
    check_inert_fibre()
    check_dichotomy()
    check_interleaving()
    check_windows()
    check_numerology()
    print("all claims hold")
