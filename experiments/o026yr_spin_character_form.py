"""o026yr -- the spin-1 character form of the field half (round note section 233).

Claims (tags as in AGENTS.md; numbers asserted below). Runtime: about 20 s CPU (about 1 min wall on a
loaded machine; claim 7 allocates arrays of p^2 = 1.7e7 entries), stdlib + numpy.

1. [P]+[T] Tripotent form. For p = 1 mod n (n = 2^m), a pair-free Q in mu_n(F_p) has p_j(Q) = 0 for every
   odd j < 2h iff the odd function c on mu_n (c = +1 on Q, -1 on -Q, 0 elsewhere) is the restriction of an
   odd polynomial F of degree <= n - 2h; equivalently F^3 = F on mu_n. Checked on every solution at n = 32,
   p = 353, h = 2 (224 solutions) and p = 1153, h = 2 (32 solutions).
2. [T] Exact counts (meet in the middle) of nonzero ternary c in {-1,0,1}^16 with
   sum_r c_r g^{(2i+1) r} = 0 mod p for i < h, at n = 32; every count is a multiple of 32 (free rotation
   orbits): see EXPECTED below.
3. [P]+[T] Spin-1 character. 1 + 2cos t = sin(3t/2)/sin(t/2) is the character of the spin-1 representation;
   E|1 + 2cos 2piU| = 1/3 + 2*sqrt(3)/pi = 1.43599; E log|1 + 2cos 2piU| = 0 (Mahler measure of Phi_3 is 1);
   E (1 + 2cos 2piU)^2 = 3.
4. [P]+[T] Fold factorization (the FRI fold as a Clebsch-Gordan step):
   (1 + e^{i(A+B)})(1 + e^{i(A-B)}) = (1 + e^{2iA})(1 + cos B / cos A), hence for T(x) = T_e(x^2) + x T_o(x^2),
   prod_{x in mu_N}(1 + e(T(x))) = prod_{y in mu_{N/2}}(1 + e(2 T_e(y))) * prod_{y}(1 + cos(2pi x_y T_o(y)/p)/cos(2pi T_e(y)/p)),
   e(z) = exp(2 pi i z / p). Checked on random T at N = 16 and 32.
5. [T] Ladder at n = 2^20, rate 1/2, BLS12-381 (log2 r = 254.857), D = n/2. With J = floor(a/2) odd conditions
   on the singles, constraint/freedom = J log2 r / (D log2 3). The ternary random model crosses 1 at rung 6522
   (ratio 1.000); the answer rung 8193 has ratio 1.256; the l2 Gaussian heuristic crosses 1 at rung 8376
   (ratio 1.284); the Liouville floor r^{2J/D} exceeds D - a from rung 38858 (ratio 5.959).
6. [D]+[T] Cancellation budget at rung 8193. The L1 (character-sum) error is 1.436^D = 2^{273703}; the
   square-root heuristic gives sqrt(3^D / r^J) = 2^{-106459}; safety needs 2^{126}. A closing proof needs
   71.96 % of square-root cancellation in E_{T != 0} prod_x chi_1(2 pi x T(x^2)/r).
7. [T] The dual code attains the L1 cap: over all p^2 dual elements (h = 2; n = 16, 32; five primes) the
   signed mean of P = prod chi_1 is N + 1 exactly, E|P| / 1.436^D lies in [0.999, 2.07], and
   E P^2 = 3^D + (9^D - 3^D)/p^2 within 20 % (spin-1 x spin-1 = 0 + 1 + 2).

The prize is not proved.
"""
import math
import random

import numpy as np

LOG2_R = 254.857
LN2 = math.log(2.0)


# ---------------------------------------------------------------- arithmetic helpers
def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def prime_1_mod(n, bits):
    p = ((1 << bits) // n + 1) * n + 1
    while not is_prime(p):
        p += n
    return p


def root_of_order(p, n):
    for x in range(2, p):
        y = pow(x, (p - 1) // n, p)
        if pow(y, n // 2, p) != 1:
            return y
    raise ValueError("no root")


# ---------------------------------------------------------------- claim 2: exact counts
def half(weights, p):
    h = len(weights[0])
    cols = [np.zeros(1, dtype=np.int64) for _ in range(h)]
    for w in weights:
        cols = [np.concatenate([(c - w[i]) % p, c, (c + w[i]) % p]) for i, c in enumerate(cols)]
    return cols


def solve(n, p, h):
    D = n // 2
    g = root_of_order(p, n)
    W = [[pow(g, (2 * i + 1) * r, p) for i in range(h)] for r in range(D)]
    m1 = D // 2
    L, R = half(W[:m1], p), half(W[m1:], p)
    key = lambda cols: sum(c * p ** i for i, c in enumerate(cols))
    kL = key(L)
    kR = key([(-c) % p for c in R])
    order = np.argsort(kL, kind="stable")
    kLs = kL[order]
    lo = np.searchsorted(kLs, kR, side="left")
    hi = np.searchsorted(kLs, kR, side="right")
    count = int((hi - lo).sum()) - 1
    sols = []
    for j in np.nonzero(hi > lo)[0]:
        for t in range(lo[j], hi[j]):
            li = int(order[t])
            left = [(li // 3 ** r) % 3 - 1 for r in range(m1)]
            right = [(int(j) // 3 ** r) % 3 - 1 for r in range(D - m1)]
            c = left + right
            if any(c):
                sols.append(c)
    return count, sols, g


EXPECTED = {  # (bits, h): exact count at n = 32
    (6, 1): 443776, (6, 2): 4832, (6, 3): 0,
    (8, 2): 224, (8, 3): 0,
    (10, 2): 32, (10, 3): 0,
    (12, 1): 10528, (12, 2): 0,
    (16, 1): 736, (16, 2): 0,
    (20, 1): 64,
}


def claim_counts_and_tripotent():
    n = 32
    for (bits, h), want in EXPECTED.items():
        p = prime_1_mod(n, bits)
        count, sols, g = solve(n, p, h)
        assert count == want, (bits, h, count, want)
        assert count % n == 0
        if (bits, h) in ((8, 2), (10, 2)):
            check_tripotent(n, p, g, h, sols)
    print("claims 1-2: exact counts at n = 32 match, all multiples of 32; tripotent form verified")


def check_tripotent(n, p, g, h, sols):
    D = n // 2
    inv_n = pow(n, p - 2, p)
    assert len(sols) > 0
    for c in sols:
        for i in range(h):  # the solution really satisfies the odd conditions
            assert sum(c[r] * pow(g, (2 * i + 1) * r, p) for r in range(D)) % p == 0
        vals = [c[r] if r < D else -c[r - D] for r in range(n)]
        coef = [inv_n * sum(vals[r] * pow(g, (-m * r) % n, p) for r in range(n)) % p for m in range(n)]
        nz = [m for m in range(n) if coef[m]]
        assert all(m % 2 == 1 for m in nz)          # F is odd
        assert max(nz) <= n - 2 * h                 # deg F <= n - 2h
        for r in range(n):                           # F^3 = F on mu_n (ternary values)
            v = sum(coef[m] * pow(g, m * r, p) for m in nz) % p
            assert v in (0, 1, p - 1)


# ---------------------------------------------------------------- claim 3: spin-1 character constants
def claim_character_constants():
    M = 2_000_000
    t = (np.arange(M) + 0.5) / M * 2 * math.pi
    chi = 1 + 2 * np.cos(t)
    mean_abs = float(np.abs(chi).mean())
    assert abs(mean_abs - (1 / 3 + 2 * math.sqrt(3) / math.pi)) < 1e-6
    assert abs(float(np.log(np.abs(chi)).mean())) < 1e-4
    assert abs(float((chi ** 2).mean()) - 3.0) < 1e-9
    tt = t[(np.abs(np.sin(t / 2)) > 1e-3)]
    assert np.allclose(1 + 2 * np.cos(tt), np.sin(1.5 * tt) / np.sin(tt / 2))
    print(f"claim 3: E|chi_1| = {mean_abs:.5f}, E log|chi_1| = 0, E chi_1^2 = 3")


# ---------------------------------------------------------------- claim 4: fold factorization
def claim_fold_factorization():
    rng = random.Random(233)
    for N in (16, 32):
        p = prime_1_mod(N, 20)
        g = root_of_order(p, N)
        for _ in range(20):
            T = [rng.randrange(p) for _ in range(N)]           # T(x) = sum T[m] x^m, any function on mu_N
            Te, To = T[0::2], T[1::2]                          # T(x) = Te(x^2) + x To(x^2)
            ev = lambda P, z: sum(cf * pow(z, k, p) for k, cf in enumerate(P)) % p
            e = lambda v: complex(math.cos(2 * math.pi * v / p), math.sin(2 * math.pi * v / p))
            lhs = 1 + 0j
            for r in range(N):
                lhs *= 1 + e(ev(T, pow(g, r, p)))
            rhs = 1 + 0j
            for r in range(N // 2):                            # one x per pair {x, -x}
                x = pow(g, r, p)
                y = x * x % p
                A = 2 * math.pi * ev(Te, y) / p
                B = 2 * math.pi * (x * ev(To, y) % p) / p
                rhs *= (1 + e(2 * ev(Te, y))) * (1 + math.cos(B) / math.cos(A))
            assert abs(lhs - rhs) <= 1e-7 * max(1.0, abs(lhs)), (N, lhs, rhs)
    print("claim 4: fold factorization verified on 40 random T (N = 16, 32)")


# ---------------------------------------------------------------- claims 5-6: ladder and budget
def log2_binom(n, k):
    return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / LN2


def log2_ball(dim, rsq):
    return (dim / 2 * math.log(math.pi) + dim / 2 * math.log(rsq) - math.lgamma(dim / 2 + 1)) / LN2


def log2_sum(vals):
    mx = max(vals)
    return mx + math.log2(sum(2.0 ** (v - mx) for v in vals))


def ladder_terms(a, D=2 ** 19, l2p=LOG2_R):
    J = a // 2
    wmax = D - a
    covol = J * l2p
    w0 = J + 1 if (J + 1) % 2 == a % 2 else J + 2               # |Q| = a mod 2 (k even)
    tern = log2_sum([log2_binom(D, w) + w for w in range(w0, wmax + 1, 2)]) - covol
    l2 = log2_ball(D, wmax) - covol
    lever = 2 * J * l2p / D - math.log2(wmax)
    return tern, l2, lever


def claim_ladder_and_budget():
    D, L3 = 2 ** 19, math.log2(3)
    tern_lo, _, _ = ladder_terms(6521)
    tern_hi, _, _ = ladder_terms(6522)
    assert tern_lo > 0 > tern_hi, (tern_lo, tern_hi)
    _, l2_lo, _ = ladder_terms(8375)
    _, l2_hi, _ = ladder_terms(8376)
    assert l2_lo > 0 > l2_hi, (l2_lo, l2_hi)
    _, _, lev_lo = ladder_terms(38857)
    _, _, lev_hi = ladder_terms(38858)
    assert lev_lo < 0 < lev_hi, (lev_lo, lev_hi)
    ratio = lambda a: (a // 2) * LOG2_R / (D * L3)
    got = [round(ratio(a), 3) for a in (6522, 8193, 8376, 38858)]
    assert got == [1.0, 1.256, 1.284, 5.959], got
    tern, l2, _ = ladder_terms(8193)
    assert round(l2) == 23406 and round(tern) == -212918, (l2, tern)
    # cancellation budget at rung 8193
    J = 8193 // 2
    l1 = D * math.log2(1 / 3 + 2 * math.sqrt(3) / math.pi)
    sqrt_heur = (D * L3 - J * LOG2_R) / 2
    frac = (l1 - 126) / (l1 - sqrt_heur)
    assert round(l1) == 273703 and round(sqrt_heur) == -106459, (l1, sqrt_heur)
    assert abs(frac - 0.7196) < 1e-4, frac
    print(f"claims 5-6: ladder ratios {got}; at 8193 l2-ball points 2^{l2:.0f}, ternary 2^{tern:.0f}; "
          f"L1 error 2^{l1:.0f}, sqrt-heuristic 2^{sqrt_heur:.0f}, needed fraction of sqrt cancellation {frac:.4f}")


def chaos_moments(n, p, h):
    """Exact moments of P(T) = prod_r chi_1(2 pi <t, w_r>/p) over all t in F_p^h (the dual code)."""
    D = n // 2
    g = root_of_order(p, n)
    grids = np.meshgrid(*[np.arange(p, dtype=np.int64) for _ in range(h)], indexing="ij")
    ts = [x.ravel() for x in grids]
    logabs = np.zeros(ts[0].shape[0])
    sign = np.ones(ts[0].shape[0])
    for r in range(D):
        val = np.zeros_like(ts[0])
        for i in range(h):
            val = (val + ts[i] * pow(g, (2 * i + 1) * r, p)) % p
        chi = 1 + 2 * np.cos(2 * np.pi * val / p)
        logabs += np.log(np.abs(chi))
        sign *= np.sign(chi)
    P = sign * np.exp(logabs)
    return float(P.mean()), float(np.abs(P).mean()), float((P ** 2).mean()), float(np.median(logabs[1:]))


CHAOS = {  # (n, bits): N at h = 2, and the measured E|P| / 1.436^D
    (32, 8): (224, 2.069), (32, 10): (32, 1.093), (32, 12): (0, 1.031), (16, 8): (0, 1.003), (16, 10): (0, 0.999),
}


def claim_chaos_at_small_scale():
    """7. [T] Over all p^2 dual elements (h = 2) the signed mean of P is N + 1 exactly; the L1 mean is at least
    the independent value 1.436^D (ratio 0.999 to 2.07, so the code does not lower the cap); the second
    moment is 3^D + (9^D - 3^D)/p^2 within 20 % (spin-1 x spin-1 = 0 + 1 + 2: the pair weights
    3 - |v| on {-2..2} sum to 9); the median of log|P| is within 1 of 0 (geometric mean 1)."""
    for (n, bits), (N, ratio) in CHAOS.items():
        D, p = n // 2, prime_1_mod(n, bits)
        mean, l1, l2, med = chaos_moments(n, p, 2)
        assert abs(mean - (N + 1)) < 1e-6 * max(1, N), (n, p, mean)
        assert abs(l1 / 1.4359911 ** D - ratio) < 2e-3, (n, p, l1 / 1.4359911 ** D)
        pred2 = 3 ** D + (9 ** D - 3 ** D) / p ** 2
        assert 0.8 < l2 / pred2 < 1.2, (n, p, l2 / pred2)
        assert abs(med) < 1.0, med
    print("claim 7: dual-code chaos: signed mean = N+1, L1 at or above 1.436^D, second moment = 3^D + 9^D/p^h")


if __name__ == "__main__":
    claim_character_constants()
    claim_fold_factorization()
    claim_counts_and_tripotent()
    claim_ladder_and_budget()
    claim_chaos_at_small_scale()
    print("o026yr: all claims hold. The prize is not proved.")
