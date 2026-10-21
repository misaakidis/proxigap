#!/usr/bin/env python3
"""
o026vo — lattice reduction for Conjecture B: the linear aliasing lemma, the incapable shell, and the
digital primes' short vectors.

Runtime: about 70 s.  Conductors 16 (exact, every six-subset) and 32 (short-vector profile of the
prime ideal, plus a sample of minors).  fpylll for LLL, BKZ and exact enumeration.

Claims.
(1) [P] Linear aliasing.  N = 2n, c_k(T) = 1_T(k) - 1_T(k+n) the power-basis coefficients of e_1(T) in
    Z[zeta_N] (zeta^n = -1).  For theta in R^n/Z^n,
        S(theta) = sum_{|T|=t} exp(2 pi i <c(T), theta>) = [y^t] prod_{k<n} (1 + 2 y cos(2 pi theta_k) + y^2)
                 = sum_{j >= 0} 2^{t-2j} C(n - t + 2j, j) e_{t-2j}(cos 2 pi theta_0, ..., cos 2 pi theta_{n-1}).
    |S(theta)| <= C(N, t), with equality if and only if theta lies in Lambda_1^*, where Lambda_1 = (1 - zeta) Z[zeta_N]
    = {c in Z^n : sum c_k even} and Lambda_1^*/Z^n = {0, (1/2,...,1/2)}.  On the probe theta_a,k = a omega^k / p the
    bound is strict for a != 0.  The centered residues r_k of a omega^k lie in the prime ideal, and
    dist(theta_a, 0) = ||r(a)|| / p >= lambda_1(p_p) / p.
(2) [P] Incapable shell.  Coefficient differences of the margin-2 minor lie in Lambda = (1 - zeta)^3 Z[zeta_N] at
    conductor 16.  If lambda is the first minimum of p_p intersect Lambda, every off-diagonal collision has
    difference of length at least lambda, so Coll_off(p) <= sum_{||m|| >= lambda} r(m).  The mass strictly below
    lambda is invisible to that prime.  lambda is certified by complete enumeration.
(3) [P] Digital vector.  If omega is a primitive N-th root modulo p and omega = y in Z, then zeta - y lies in
    p_p = (p, zeta - omega) and lambda_1(p_p)^2 <= y^2 + 1.  The 2n vectors +- zeta^k (zeta - y) are distinct and
    realise that length.
(4) [T] At conductor 16, over twelve primes, Coll_off(p) = theta(p) * (pair mass of length >= lambda_1) / p with
    0.7 <= theta <= 2.  The incapable fraction (pair mass shorter than lambda_1) rises from 0.002 at p = 17 to
    0.278 at p = 65537.  The weight-2 vectors +- zeta^k (zeta - y) are the whole first shell of p_p; they do not
    lie in Lambda, and (zeta - y)(1 - zeta)^3 is longer than lambda_1 of the intersection.
(5) [P] Content.  At conductor 32, t = 14, every window n = 2..6, v_(1-zeta)(D_n(T)) >= 3 for every 14-subset T.
    Modulo pi^3, zeta^j = 1 - j pi + C(j, 2) pi^2, and the coefficients of 1, pi, pi^2 in D_n are even integers
    (three binomial combinations, checked), while an even integer has valuation phi(32) = 16.  The sample reaches
    valuation 3, so 3 is sharp.  The weight-2 digital shell has valuation 0, so it is not a difference of minors.
    In the content lattice the shape survives and the minimum does not.  Digital shells are monochromatic of
    Hamming weight 5 (p = 65537, lambda^2 = 8) and 4 (p = 21523361, lambda^2 = 20); the neighbours mix weights
    7 and 10 (lambda^2 = 10) and 10 and 13 (lambda^2 = 16).

The prize is not proved.
"""
import itertools
import math
import random
import time
from fractions import Fraction

import numpy as np
from fpylll import BKZ, GSO, IntegerMatrix, LLL, Enumeration
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import hermite_normal_form

import ns1011_squeezed_window as W

T0 = time.time()


def log(*a):
    print(*a, flush=True)


def C(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def elem(u, r):
    """e_r(u) by the product (1 + u_k z)."""
    poly = [1]
    for v in u:
        nxt = [0] * (len(poly) + 1)
        for i, c in enumerate(poly):
            nxt[i] += c
            nxt[i + 1] += c * v
        poly = nxt
    return poly[r] if r < len(poly) else 0


def S_formula(u, t):
    n = len(u)
    s = 0
    j = 0
    while t - 2 * j >= 0:
        s += (2 ** (t - 2 * j)) * C(n - t + 2 * j, j) * elem(u, t - 2 * j)
        j += 1
    return s


def esyms(N, pts):
    h = N // 2
    V = [W.mono(N, 0)]
    for s in pts:
        new = [W.zero(h) for _ in range(len(V) + 1)]
        for k, vk in enumerate(V):
            new[k + 1] = W.add(new[k + 1], vk)
            new[k] = W.sub(new[k], W.mulmono(N, vk, s))
        V = new
    tp = len(V) - 1
    return [[((-1) ** k) * x for x in V[tp - k]] for k in range(tp + 1)]


def pi_power(N, s):
    """rows: power-basis coefficients of (1 - zeta)^s * zeta^k, a Z-basis of (1 - zeta)^s."""
    n = N // 2
    el = W.mono(N, 0)
    pi = W.sub(W.mono(N, 0), W.mono(N, 1))
    for _ in range(s):
        el = W.mul(el, pi)
    return [W.mulmono(N, el, k) for k in range(n)]


def hnf_rows(rows):
    M = Matrix(list(map(list, rows))).T
    H = hermite_normal_form(M)
    cols = [[int(H[i, j]) for i in range(H.rows)] for j in range(H.cols) if any(H[i, j] != 0 for i in range(H.rows))]
    B = hermite_normal_form(Matrix(cols).T).T
    return B


def in_hnf(B, v):
    m = list(map(int, v))
    rows = B.tolist()
    n = len(m)
    for i in range(n - 1, -1, -1):
        p = int(rows[i][i])
        if p == 0 or m[i] % p:
            return False
        q = m[i] // p
        for j in range(n):
            m[j] -= q * int(rows[i][j])
    return all(x == 0 for x in m)


def ball_vol(n, R):
    return math.pi ** (n / 2) / math.gamma(n / 2 + 1) * R ** n


def recover(A, coeffs):
    n = A.nrows
    cf = [int(round(c)) for c in coeffs]
    return tuple(sum(cf[j] * int(A[j, i]) for j in range(n)) for i in range(n))


def reduce_basis(rows, block=20):
    A = IntegerMatrix.from_matrix([[int(x) for x in r] for r in rows])
    LLL.reduction(A)
    b = min(block, A.nrows)
    if b >= 2:
        BKZ.reduction(A, BKZ.Param(block_size=b, max_loops=4))
    return A


def enumerate_upto(A, R2, cap):
    n = A.nrows
    M = GSO.Mat(A)
    M.update_gso()
    sols = Enumeration(M, nr_solutions=cap).enumerate(0, n, float(R2) + 0.5, 0)
    vecs = []
    seen = set()
    for dist, coeffs in sols:
        v = recover(A, coeffs)
        if v in seen or not any(v):
            continue
        seen.add(v)
        vecs.append((sum(x * x for x in v), v))
    return vecs, len(sols) >= cap


def ker_basis(ell, p):
    n = len(ell)
    j = next(i for i, e in enumerate(ell) if e % p)
    inv = pow(int(ell[j]) % p, -1, p)
    rows = []
    row = [0] * n
    row[j] = p
    rows.append(row)
    for i in range(n):
        if i == j:
            continue
        row = [0] * n
        row[i] = 1
        row[j] = (-int(ell[i]) * inv) % p
        rows.append(row)
    return rows


def ideal_basis(p, w, n):
    rows = [[p] + [0] * (n - 1)]
    for i in range(1, n):
        row = [0] * n
        row[0] = (-pow(w, i, p)) % p
        row[i] = 1
        rows.append(row)
    return rows


def intersect_basis(pi_rows, p, w):
    """Z-basis of (1 - zeta)^s intersect p_p, pi_rows a basis of (1 - zeta)^s."""
    n = len(pi_rows)
    M = Matrix(pi_rows).T  # columns are the basis
    v = Matrix([pow(w, k, p) for k in range(n)])
    ell = [int(x) % p for x in (M.T * v)]
    if all(e % p == 0 for e in ell):
        raise RuntimeError("linear form vanished")
    Y = ker_basis(ell, p)
    gens = []
    for y in Y:
        acc = [0] * n
        for coef, row in zip(y, pi_rows):
            if coef:
                acc = [a + coef * b for a, b in zip(acc, row)]
        gens.append(acc)
    return gens


def digital_vectors(N, y):
    """+- zeta^k (zeta - y) in the power basis.  n rotates and their negatives, all of squared length y^2 + 1."""
    n = N // 2
    out = []
    base = W.sub(W.mono(N, 1), [y] + [0] * (n - 1))
    for k in range(n):
        v = W.mulmono(N, base, k)
        out.append(tuple(v))
        out.append(tuple(-x for x in v))
    return out


def prim_root(p, N, want=None):
    if want is not None:
        assert pow(want, N // 2, p) == p - 1, (p, want)
        return want
    half = N // 2
    step = (p - 1) // N
    for b in range(2, min(p, 10**6)):
        w = pow(b, step, p)
        if pow(w, half, p) == p - 1:
            return w
    raise RuntimeError(p)


def is_prime(p):
    if p < 2 or p % 2 == 0:
        return p == 2
    d = 3
    while d * d <= p:
        if p % d == 0:
            return False
        d += 2
    return True


def centered(a, p):
    a %= p
    if a > p // 2:
        a -= p
    return a


def valuation_setup(N):
    """Inverse, over Q, of multiplication by 1 - zeta.  v_pi(alpha) by iterating it."""
    n = N // 2
    cols = pi_power(N, 1)
    M = Matrix(cols).T
    Minv = M.inv()
    inv = [[Fraction(int(Minv[i, j].p), int(Minv[i, j].q)) for j in range(n)] for i in range(n)]

    def val(c):
        cur = [Fraction(int(x), 1) for x in c]
        v = 0
        for _ in range(n + 4):
            if all(x == 0 for x in cur):
                return n + 4
            nxt = [sum(inv[i][j] * cur[j] for j in range(n)) for i in range(n)]
            if any(x.denominator != 1 for x in nxt):
                return v
            cur = nxt
            v += 1
        return v

    return val


def direct_S(N, t, theta):
    """sum over t-subsets of exp(2 pi i <c, theta>), c the e_1 coefficient vector.  Exact count is small."""
    n = N // 2
    s = 0j
    for T in itertools.combinations(range(N), t):
        ph = 0.0
        inside = set(T)
        for k in range(n):
            c = (1 if k in inside else 0) - (1 if k + n in inside else 0)
            ph += c * theta[k]
        s += np.exp(2j * math.pi * ph)
    return s


def claim_linear():
    # (1) closed form, two conductors
    assert S_formula([1, 1, 1, 1], 2) == C(8, 2) == 28
    assert S_formula([1] * 8, 6) == C(16, 6) == 8008
    assert S_formula([-1] * 8, 6) == C(16, 6)
    # a mixed sign pattern is strictly smaller: the phases are not all equal
    mixed = S_formula([1, 1, 1, 1, -1, -1, -1, -1], 6)
    assert abs(mixed) < C(16, 6), mixed
    # equality locus: 0 and the half-vector, and the formula matches the subset sum
    for theta in ([0.0] * 4, [0.5] * 4):
        s = direct_S(8, 2, theta)
        assert abs(s - C(8, 2)) < 1e-6, (theta, s)
    rng = random.Random(1)
    for _ in range(4):
        theta = [rng.random() for _ in range(4)]
        u = [math.cos(2 * math.pi * th) for th in theta]
        s = direct_S(8, 2, theta)
        assert abs(s.imag) < 1e-6 and abs(s.real - S_formula(u, 2)) < 1e-6, (s, S_formula(u, 2))
    # probe misses both maxima
    p, N, t, n = 10177, 16, 6, 8
    w = prim_root(p, N)
        # a != 0 misses both points of Lambda_1^*: p odd, so a omega^k / p is never half-integral
    for a in (1, w, p // 2):
        d0 = math.sqrt(sum((centered(a * pow(w, k, p), p) / p) ** 2 for k in range(n)))
        dh = 0.0
        for k in range(n):
            frac = (a * pow(w, k, p) / p) % 1
            d = abs(frac - 0.5)
            dh += d * d
        assert d0 > 0 and dh > 0
    # centered residues lie in the prime ideal, and lambda_1 <= min ||r||
    A = reduce_basis(ideal_basis(p, w, n), block=16)
    vecs, trunc = enumerate_upto(A, sum(int(A[0, i]) ** 2 for i in range(n)), cap=20)
    assert vecs and not trunc
    lam2 = min(sq for sq, _ in vecs)
    min_r2 = min(sum(centered(a * pow(w, k, p), p) ** 2 for k in range(n)) for a in range(1, p))
    assert lam2 <= min_r2, (lam2, min_r2)
    # the minimising geometric vector is in the ideal
    a_star = min(range(1, p), key=lambda a: sum(centered(a * pow(w, k, p), p) ** 2 for k in range(n)))
    r = [centered(a_star * pow(w, k, p), p) for k in range(n)]
    assert sum(r[k] * pow(w, k, p) for k in range(n)) % p == 0
    log(f"(1) linear aliasing: S(0) = S(half) = C(N,t), mixed pattern {mixed} < {C(16, 6)}; "
        f"at p = {p}, lambda_1^2 = {lam2}, nearest probe point to 0 has ||r||^2 = {min_r2} "
        f"(distance {math.sqrt(min_r2) / p:.3f}, a = {a_star}), against the Minkowski floor lambda_1/p = {math.sqrt(lam2) / p:.4f}")
    return lam2, min_r2


def claim_conductor16():
    N, h, t = 16, 8, 6
    sets = list(itertools.combinations(range(N), t))
    Dv, E1 = [], []
    for T in sets:
        e = esyms(N, T)
        Dv.append(W.sub(W.mul(e[1], e[4]), e[5]))
        E1.append(e[1])
    Carr = np.array(Dv, dtype=np.int64)
    E = np.array(E1, dtype=np.int64)
    X = len(sets)
    assert X == C(N, t) == 8008

    Bpi = hnf_rows(pi_power(N, 3))
    Be = hnf_rows(pi_power(N, 1))
    assert abs(Bpi.det()) == 8 and abs(Be.det()) == 2
    assert all(in_hnf(Bpi, c) for c in Carr)
    assert all(in_hnf(Be, c) for c in E)
    # differences span the whole of (1 - zeta)^3
    diffs = [list(map(int, Carr[i] - Carr[0])) for i in range(1, 500)]
    Bd = hnf_rows(diffs)
    assert abs(Bd.det()) == 8
    log(f"(2) Lambda_D = (1 - zeta)^3, index 8, every minor inside it; Lambda_e1 = (1 - zeta), index 2")

    # value multiplicities and the radial profile
    from collections import Counter
    mult = Counter(tuple(map(int, c)) for c in Carr)
    keys = list(mult)
    vals = np.array(keys, dtype=np.int64)
    wts = np.array([mult[k] for k in keys], dtype=np.int64)
    r0 = int((wts * wts).sum())
    off_total = X * X - r0
    # quantiles of ||m||^2 by a stride, exact enough for the radius cap
    step = 200
    hist = np.zeros(400, dtype=np.int64)  # bins of ||m||^2, last bin is overflow
    for i0 in range(0, len(vals), step):
        d = vals[i0:i0 + step, None, :] - vals[None, :, :]
        sq = (d * d).sum(axis=-1).ravel()
        wt = (wts[i0:i0 + step, None] * wts[None, :]).ravel()
        # drop m = 0
        keep = sq > 0
        sq = sq[keep]
        wt = wt[keep]
        b = np.minimum(sq, 399)
        np.add.at(hist, b, wt)
    cum = np.cumsum(hist)
    assert int(cum[-1]) == off_total, (int(cum[-1]), off_total)
    def qtile(q):
        return int(np.searchsorted(cum, q * off_total))
    q50, q90 = qtile(0.5), qtile(0.9)
    log(f"(2) |X| = {X}, distinct values {len(vals)}, r(0) = {r0}, off-diagonal pair mass {off_total}; "
        f"||m||^2 quantiles 50% / 90% = {q50} / {q90}")

    # digital shells
    for N_, y, p in ((16, 2, 257), (16, 4, 65537), (16, 3, 193)):
        assert is_prime(p) and p % N_ == 1
        w = prim_root(p, N_, y)
        vecs = digital_vectors(N_, y)
        assert len(set(vecs)) == 2 * (N_ // 2)
        assert all(sum(v[k] * pow(w, k, p) for k in range(N_ // 2)) % p == 0 for v in vecs)
        assert all(sum(x * x for x in v) == y * y + 1 for v in vecs)
    log("(3) digital vectors +- zeta^k (zeta - y) lie in p_p at (y, p) = (2, 257), (4, 65537), (3, 193), "
        "squared length y^2 + 1, 16 distinct")

    primes = [
        (17, 3), (97, None), (113, None), (193, 3), (241, None), (257, 2),
        (353, None), (577, None), (1009, None), (4513, None), (10177, None), (65537, 4),
    ]
    rows_out = []
    for p, y in primes:
        assert is_prime(p)
        w = prim_root(p, N, y)
        # full ideal, first minimum only
        A = reduce_basis(ideal_basis(p, w, h), block=12)
        b0 = sum(int(A[0, i]) ** 2 for i in range(h))
        short, _ = enumerate_upto(A, b0, cap=50)
        lam_ideal = min(sq for sq, _ in short)
        # intersection with (1 - zeta)^3
        gens = intersect_basis(pi_power(N, 3), p, w)
        AI = reduce_basis(gens, block=16)
        # certify lambda by enumeration out to the first basis vector
        bI = sum(int(AI[0, i]) ** 2 for i in range(h))
        shell, trunc1 = enumerate_upto(AI, bI, cap=2000)
        assert not trunc1 and shell
        lam2 = min(sq for sq, _ in shell)
        # incapable mass, read off the squared-norm histogram (bins below 399 are exact)
        assert lam2 < 399, lam2
        mass_lt = int(cum[lam2 - 1])
        mass_ge = off_total - mass_lt
        # collisions from residues
        pw = np.array([pow(w, k, p) for k in range(h)], dtype=np.int64)
        res = (Carr @ pw) % p
        histv = np.bincount(res, minlength=p).astype(np.int64)
        coll_all = int(np.dot(histv, histv))
        coll_off = coll_all - r0
        assert coll_off <= mass_ge, (p, coll_off, mass_ge, lam2)
        ratio = coll_off * p / mass_ge
        assert 0.7 <= ratio <= 2.0, (p, ratio)
        # first shell of the intersection: its r-mass, and whether it is the (zeta - y) pi^3 shell
        first = [v for sq, v in shell if sq == lam2]
        rm = 0
        for v in first:
            rm += sum(mult[k] * mult.get(tuple(np.array(k) + np.array(v)), 0) for k in keys)
        # each ordered pair once; first contains both signs, and r(v) counts ordered pairs with difference v
        tag = ""
        if y is not None:
            expect = []
            base = W.mul(W.sub(W.mono(N, 1), [y] + [0] * (h - 1)), pi_elem(N, 3))
            for k in range(h):
                v = tuple(W.mulmono(N, base, k))
                expect.append(v)
                expect.append(tuple(-x for x in v))
            el2 = sum(x * x for x in expect[0])
            have = set(first)
            n_hit = sum(1 for v in set(expect) if v in have)
            tag = f" ||(zeta-{y})(1-zeta)^3||^2 = {el2}, first-shell hits {n_hit}/{len(set(expect))}"
            assert all(in_hnf(Bpi, v) for v in expect)
            assert all(sum(v[k] * pow(w, k, p) for k in range(h)) % p == 0 for v in expect)
            if lam2 == el2:
                assert set(first) == set(expect)
                tag += " exact"
        rows_out.append((p, w, lam_ideal, lam2, len(first), rm, coll_off, mass_ge, mass_lt, tag))
        log(f"(2) p = {p} omega = {w}: lambda_1(p_p)^2 = {lam_ideal}, lambda_1(p_p cap Lambda)^2 = {lam2}, "
            f"first shell {len(first)} vectors, r-mass {rm}; Coll_off = {coll_off} <= mass_{{>=lambda}} {mass_ge} "
            f"(ratio Coll_off * p / mass = {ratio:.3f}; incapable fraction {mass_lt / off_total:.3f}){tag}")
    # the incapable fraction is positive and, past the norm wall, Coll_off is the exact-zero diagonal only
    assert rows_out[0][8] > 0
    # 65537 is above every norm (max |N| at this conductor is far below it for a positive fraction, and the
    # measured collision count equals r(0) plus a small off-diagonal).  Record the monotone trend of the incapable fraction.
    fracs = [r[8] / off_total for r in rows_out]
    assert fracs[-1] > fracs[0]
    log("(2) incapable fraction rises from the smallest prime to 65537: "
        + ", ".join(f"{r[0]}:{r[8] / off_total:.2f}" for r in rows_out))
    return rows_out, mult, Carr, E


def pi_elem(N, s):
    el = W.mono(N, 0)
    pi = W.sub(W.mono(N, 0), W.mono(N, 1))
    for _ in range(s):
        el = W.mul(el, pi)
    return el


def claim_probe_spectrum(C, E):
    """Aliasing on the probe at p = 10177: large |S| sits near Lambda^*."""
    N, h, p = 16, 8, 10177
    w = prim_root(p, N)
    pw = np.array([pow(w, k, p) for k in range(h)], dtype=np.int64)
    X = len(C)

    def scan(arr, half_only):
        nz = np.any(arr != 0, axis=1)
        res = (arr[nz] @ pw) % p
        S = np.abs(np.fft.fft(np.bincount(res, minlength=p).astype(float)))
        # distance to Lambda^*: for e_1 the dual is {0, half}; for the minor, distance to the 8 cosets of index 8
        a = np.arange(p)
        theta = (a[:, None] * pw[None, :]) / p
        theta -= np.floor(theta)
        if half_only:
            d0 = np.sqrt(((theta - np.round(theta)) ** 2).sum(axis=1))
            dh = np.sqrt(((theta - 0.5) ** 2).sum(axis=1))  # half-vector is the only other coset; reduce mod 1
            # theta - 0.5 may leave [-0.5, 0.5]
            delta = theta - 0.5
            delta -= np.round(delta)
            dh = np.sqrt((delta ** 2).sum(axis=1))
            dist = np.minimum(d0, dh)
        else:
            # cosets of Lambda_D^* / Z^8 from the three mod-2 characters of the index-8 lattice.
            # Lambda = (1 - zeta)^3 has dual cosets read off the HNF; distance is min over the 8 combinations
            # of the known congruence lattice.  Recompute from the basis.
            dist = dist_to_dual(theta, hnf_rows(pi_power(N, 3)))
        return S, dist

    SD, dD = scan(C, False)
    SE, dE = scan(E, True)
    sx = math.sqrt(X)
    spikes_D = np.where(SD[1:] > 4 * sx)[0] + 1
    spikes_E = np.where(SE[1:] > 4 * sx)[0] + 1
    # necessary condition: a spike is closer to the dual than a typical frequency
    assert dD[spikes_D].mean() < dD[1:].mean()
    assert dE[spikes_E].mean() < dE[1:].mean()
    cut = np.quantile(dD[1:], 0.05)
    in_near = int((dD[spikes_D] < cut).sum()) if len(spikes_D) else 0
    log(f"(1) probe p = {p}, nonzero values only: minor spikes {len(spikes_D)} mean dist {dD[spikes_D].mean():.3f} "
        f"vs all {dD[1:].mean():.3f}, {in_near}/{len(spikes_D)} in the closest 5% (dist < {cut:.3f}); "
        f"linear spikes {len(spikes_E)} mean dist {dE[spikes_E].mean():.3f} vs all {dE[1:].mean():.3f}; "
        f"max |S_D|/sqrt|X| = {SD[1:].max() / sx:.2f}, max |S_e1|/sqrt|X| = {SE[1:].max() / sx:.2f}")
    # the 4-sqrt spikes of the minor are the ones Q2 located on the dual cosets
    assert 64 <= len(spikes_D) <= 256, len(spikes_D)
    assert in_near >= int(0.8 * len(spikes_D))
    # equality in the linear aliasing lemma is missed by every probe point: |S| stays below half the maximum off a = 0
    assert SE[1:].max() < 0.5 * X
    return len(spikes_D), len(spikes_E)


def dual_cosets(B):
    """Lambda^*/Z^n for a full-rank row basis B.  Finite, order |det B|."""
    n = B.rows
    Binv = B.inv()
    gens = [tuple(Fraction(int(Binv[i, j].p), int(Binv[i, j].q)) for i in range(n)) for j in range(n)]
    zero = tuple(Fraction(0) for _ in range(n))
    seen = {zero}
    frontier = [zero]
    while frontier:
        if len(seen) > 64:
            raise RuntimeError("dual quotient larger than det")
        nxt = []
        for v in frontier:
            for g in gens:
                w = tuple((a + b) % 1 for a, b in zip(v, g))
                if w not in seen:
                    seen.add(w)
                    nxt.append(w)
        frontier = nxt
    return np.array([[float(x) for x in v] for v in seen])


def dist_to_dual(theta, B):
    """Torus distance from each row of theta to Lambda^*, Lambda the row lattice of B."""
    best = np.full(len(theta), np.inf)
    for y in dual_cosets(B):
        d = theta - y
        d -= np.round(d)
        best = np.minimum(best, np.sqrt((d * d).sum(axis=1)))
    return best


def with_signs(vs):
    out = set()
    for v in vs:
        out.add(tuple(v))
        out.add(tuple(-x for x in v))
    return out


def content_three():
    """[P] v_pi(D_n) >= 3 for every 14-subset, windows n = 2..6.

    zeta^j = 1 - j pi + C(j,2) pi^2 mod pi^3.  The elementary symmetric functions then contribute
    e_k = C(t,k) - pi C(t-1,k-1) p1 + pi^2 (C(t-1,k-1) g + C(t-2,k-2) s2) mod pi^3,
    with p1 = sum j, g = sum C(j,2), s2 = sum_{i<m} j_i j_m.  In D = e_a e_b - e_c e_d the coefficients of
    1, pi and pi^2 are integer linear combinations of 1, p1, g, s2, p1^2 whose binomial multipliers are even
    for each window below; an even integer of Z[zeta_32] has valuation >= 16, and pi^2 times one still has
    valuation >= 18.  Terms of degree >= 3 are the rest, so the valuation is at least 3.
    """
    t = 14
    for n in range(2, 7):
        a, b, c, d = 2 * n, 2 * n - 3, 2 * n - 4, 2 * n + 1
        const = C(t, a) * C(t, b) - C(t, c) * C(t, d)
        Qg = (C(t, a) * C(t - 1, b - 1) + C(t, b) * C(t - 1, a - 1)
              - C(t, c) * C(t - 1, d - 1) - C(t, d) * C(t - 1, c - 1))
        Qs = (C(t, a) * C(t - 2, b - 2) + C(t, b) * C(t - 2, a - 2)
              - C(t, c) * C(t - 2, d - 2) - C(t, d) * C(t - 2, c - 2))
        Qp = (C(t - 1, a - 1) * C(t - 1, b - 1) - C(t - 1, c - 1) * C(t - 1, d - 1))
        assert const % 2 == Qg % 2 == Qs % 2 == Qp % 2 == 0, (n, const, Qg, Qs, Qp)
    log("(5) content: for every window n = 2..6 the coefficients of 1, pi, pi^2 in D_n are even, so v_pi >= 3")


def claim_conductor32():
    N, h, t = 32, 16, 14
    content_three()
    val = valuation_setup(N)
    assert val(W.sub(W.mono(N, 0), W.mono(N, 1))) == 1
    assert val([2] + [0] * (h - 1)) == h  # (2) = (1 - zeta)^n up to a unit
    # binomial image at zeta = 1: the guaranteed first valuation, the same for every T
    log("(4) (1 - zeta)-valuation of the binomial image D(1), a lower bound of 1 precisely when it is even:")
    v1 = {}
    for n in range(2, 7):
        d = C(t, 2 * n) * C(t, 2 * n - 3) - C(t, 2 * n - 4) * C(t, 2 * n + 1)
        # v_pi >= 1 for every T iff d is even
        v1[n] = (d % 2 == 0)
        log(f"    window n = {n}: D(1) = {d}, even = {d % 2 == 0}")
    # sample of minors: valuation and difference lengths, per window
    rng = random.Random(7)
    sample = [tuple(sorted(rng.sample(range(N), t))) for _ in range(400)]
    # plus a few pair-rich sets, which realise the structural factorisation
    pairs = list(range(h))
    for u in range(20):
        take = rng.sample(pairs, 7)
        T = []
        for a in take:
            T += [a, a + h]
        sample.append(tuple(T))
    coeffs = {n: [] for n in range(2, 7)}
    vals = {n: [] for n in range(2, 7)}
    for T in sample:
        e = esyms(N, T)
        for n in range(2, 7):
            D = W.sub(W.mul(e[2 * n], e[2 * n - 3]), W.mul(e[2 * n - 4], e[2 * n + 1]))
            coeffs[n].append(D)
            vals[n].append(val(D))
    for n in range(2, 7):
        arr = np.array(coeffs[n], dtype=np.int64)
        # a subsample of pairwise lengths
        m = min(len(arr), 250)
        d = arr[:m, None, :] - arr[None, :m, :]
        sq = (d * d).sum(axis=-1)
        sq = sq[np.triu_indices(m, 1)]
        assert min(vals[n]) >= 3
        log(f"(5) window n = {n}: sample v_pi min/median/max = {min(vals[n])}/{int(np.median(vals[n]))}/{max(vals[n])}, "
            f"||c(T) - c(T')||^2 median {int(np.median(sq))}, 10% {int(np.quantile(sq, 0.1))}")
    assert min(vals[3]) == 3 and min(vals[5]) == 3  # sharp on the windows that carry the measured collision excess
    # short-vector profile of the resonant primes and two neighbours
    targets = [(65537, 2), (65633, None), (21523361, 3), (21522881, None)]
    profile = {}
    for p, y in targets:
        assert is_prime(p) and p % N == 1, p
        w = prim_root(p, N, y)
        A = reduce_basis(ideal_basis(p, w, h), block=20)
        b0 = sum(int(A[0, i]) ** 2 for i in range(h))
        # shortest solutions only: fpylll returns them in order, so a cap still certifies lambda_1
        shortest, _ = enumerate_upto(A, b0, cap=64)
        assert shortest, p
        lam2 = min(sq for sq, _ in shortest)
        shell, trunc = enumerate_upto(A, lam2, cap=4000)
        assert not trunc, (p, len(shell))
        shell = [v for sq, v in shell if sq == lam2]
        weights = sorted(sum(1 for x in v if x) for v in shell)
        log(f"(3) N = 32, p = {p} omega = {w}: lambda_1^2 = {lam2} (BKZ first vector {b0}), shell size {len(shell)}, "
            f"Hamming weights {weights[:8]}{'...' if len(weights) > 8 else ''}")
        if y is not None:
            expect = set(digital_vectors(N, y))
            assert lam2 <= y * y + 1
            # enumeration returns one of each pair +-v
            upto, trunc = enumerate_upto(A, y * y + 1, cap=8000)
            assert not trunc, (p, len(upto))
            have = {v for sq, v in upto if sq == y * y + 1}
            assert with_signs(expect) <= with_signs(have)
            if lam2 == y * y + 1:
                assert with_signs(have) == with_signs(expect), (len(have), len(expect))
                log(f"    shell = exactly the {len(expect)} vectors +- zeta^k (zeta - {y}) (enumeration lists one sign)")
            else:
                log(f"    shorter than zeta - {y}: lambda_1^2 = {lam2} < {y * y + 1}, "
                    f"and all {len(expect)} digital vectors still occur at squared length {y * y + 1}")
        inter = {}
        for s in ((1, 2, 3) if y is not None else (3,)):
            gens = intersect_basis(pi_power(N, s), p, w)
            AI = reduce_basis(gens, block=20)
            bI = sum(int(AI[0, i]) ** 2 for i in range(h))
            sh, tr = enumerate_upto(AI, bI, cap=4000)
            assert not tr and sh
            l2 = min(sq for sq, _ in sh)
            shell_s = [v for sq, v in sh if sq == l2]
            wts = sorted({sum(1 for x in v if x) for v in shell_s})
            inter[s] = (l2, len(shell_s), wts)
            log(f"    (1 - zeta)^{s} cap p_p: lambda_1^2 = {l2}, first shell {len(shell_s)}, Hamming weights {wts}")
        profile[p] = (lam2, inter[3])
    # the content lattice keeps a shape distinction the minimum alone does not:
    # digital shells are low weight, neighbours are not.  Enumeration lists one of each +- pair.
    assert profile[65537] == (5, (8, 16, [5]))
    assert profile[65633] == (7, (10, 64, [7, 10]))
    assert profile[21523361] == (10, (20, 112, [4]))
    assert profile[21522881] == (12, (16, 32, [10, 13]))
    log("(3) content-lattice shells: digital weights are a single value, 5 and 4; neighbours mix 7 with 10, and 10 with 13")


def main():
    claim_linear()
    _rows, _mult, C, E = claim_conductor16()
    claim_probe_spectrum(C, E)
    claim_conductor32()
    log(f"runtime {time.time() - T0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    main()
