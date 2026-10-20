#!/usr/bin/env python3
"""o026ug -- the list challenge redone at a* = 8193, and interleaving is free in the prize range.

Round note: notes/PRIZE_PROOF_O026_20260902.md section 174.  Runtime: about 20 s, stdlib only.

Claims and what this harness asserts:

(a) [P] Projection lemma.  For any F-linear code C, word U in (F^m)^n and L0 distinct interleaved codewords in the
    delta-list of U, a uniformly random r in F^m sends them to pairwise distinct codewords of C in the delta-list of
    pi_r(U) = sum_j r_j U_j, except with probability <= C(L0, 2)/|F|.  Hence if eps*^2 |F| < 1 (true for eps* = 2^-128
    and |F| < 2^256), |Lambda(C^{=m}, delta)| <= eps*|F|  <=>  |Lambda(C, delta)| <= eps*|F|, for every m.
    Checked: containment and the collision bound for every r over F_17, n = 8, k = 2, agreement >= 3, two-row words.

(b) [P] Monomial identity.  For RS[k+1] and any word u:  |Lambda(RS[k+1], u, agreement >= s)| =
    sum over gamma of |Lambda(RS[k], u + gamma x^k, agreement >= s)|, and for s > k every gamma on the right is MCA-bad
    for the line (u, x^k) (x^k agrees with no polynomial of degree < k on more than k points).  Checked exhaustively in
    gamma over F_17, n = 8.

(c) [P] Counting attack.  The average list over all words equals |F|^k * P[Bin(n, 1/|F|) >= k + a] exactly (checked
    over all 625 words at F_5, n = 4, k = 2), so some word's list exceeds eps*|F| whenever
    C(n, k+a) |F|^{-a} (1 - 1/|F|)^{n-k-a} > eps*|F|.  Prize thresholds a_cnt (first rung where the average is within
    budget), n = 2^20: BLS12-381 4114 / 3359 / 2261 / 1409 and BN254 4135 / 3375 / 2273 / 1416 at rates 1/2, 1/4, 1/8,
    1/16.  These replace R536's 4096 / 3323 / 2226 (which used log2|F| = 256 and the first-order entropy term).

(d) [P]+[T] The two-term mechanism transfers to lists only on its certificate fibre.  For u = x^{k+M} + eps x^{n-j},
    j = a - M, and T a union of mu_M-cosets with |T| = n - k - a: the line (u, x^k) is pierced iff the sign condition
    zeta^{Sigma T} = -eps(-1)^t holds (section 115), but u itself is in the list (u|_S in RS[k]) iff additionally
    e_M(T) = 0, i.e. the base set Yhat = {y^M} has vanishing sum.  Checked over every coset union at n = 64, k = 32,
    M = 4, a = 8 modulo p = 998244353, both signs.  At the prize (n = 2^20, M = 4096, a = 8192) the char-0 count of
    such T is at most the number of antipodal unions C(128, 63) = 2^124.149 < 2^126.857 (BLS12-381 budget).

(e) [P]+[T] At odd dimension the two-term line reaches only the rung a' = M + 1 (coset unions need
    t = n - k' - a' = 0 mod M), so through (b) the 8192-attack gives a list attack on RS[n/2] only at rung M = 4096,
    which lies below the counting threshold.  Checked at n = 64, k' = 31, M = 4: the line is pierced at a' = 5 by
    exactly the sign-condition coset unions, and the word's RS[32]-list at rung 4 is exactly those sets.

Conclusion [D]: R536's "the list follows MCA one rung later" held at 4097 because the counting threshold (about 4096
at 256-bit fields) coincided with the old staircase answer; at 8193 it is [X] for the attack direction.  The list is
attacked at every rung <= a_cnt - 1 (counting), safe at rung 8192 if CA of RS[n/2 - 1] is safe at 8193 ([CS25] Thm 2
with (b)), and [C] its answer is the counting threshold.  The prize is not proved.

[X] (section 175, o026uh): the conclusion paragraph above is withdrawn.  Product words attack the list through rung
8191, so R536 stands; the asserts of this harness (a)-(e) are unaffected.
"""
import itertools
import random
from fractions import Fraction
from math import comb, lgamma, log, log2


# ---------------------------------------------------------------- small RS helpers
def rs_code(p, L, k):
    out = []
    for coeffs in itertools.product(range(p), repeat=k):
        out.append(tuple(sum(c * pow(x, i, p) for i, c in enumerate(coeffs)) % p for x in L))
    return out


def agree(u, c):
    return sum(a == b for a, b in zip(u, c))


# ---------------------------------------------------------------- (a) projection lemma
def check_projection():
    p, n, k, s = 17, 8, 2, 3
    L = [pow(2, i, p) for i in range(n)]          # 2 has order 8 mod 17
    code = rs_code(p, L, k)
    rnd = random.Random(3)

    def piecewise():
        c1, c2, c3 = rnd.sample(code, 3)
        cut = sorted(rnd.sample(range(n), 2))
        return tuple(c1[i] if i < cut[0] else c2[i] if i < cut[1] else c3[i] for i in range(n))

    words = checks = 0
    for _ in range(1500):
        U = (piecewise(), piecewise())
        A = [(c, {i for i in range(n) if U[0][i] == c[i]}) for c in code]
        B = [(c, {i for i in range(n) if U[1][i] == c[i]}) for c in code]
        A = [x for x in A if len(x[1]) >= s]
        B = [x for x in B if len(x[1]) >= s]
        IL = [(a[0], b[0]) for a in A for b in B if len(a[1] & b[1]) >= s]
        if len(IL) < 2:
            continue
        words += 1
        L0 = len(IL)
        collided = 0
        any_free = False
        for r1 in range(p):
            for r2 in range(p):
                if r1 == r2 == 0:
                    continue
                w = tuple((r1 * a + r2 * b) % p for a, b in zip(*U))
                proj = {tuple((r1 * a + r2 * b) % p for a, b in zip(c1, c2)) for c1, c2 in IL}
                assert all(agree(w, c) >= s for c in proj)          # containment
                checks += 1
                if len(proj) < L0:
                    collided += 1
                else:
                    any_free = True
        # each colliding pair kills at most p - 1 nonzero r (a hyperplane minus 0)
        assert collided <= comb(L0, 2) * (p - 1)
        assert any_free or comb(L0, 2) >= p
    assert words >= 500 and checks >= 140000
    # the field condition at the prize
    for logF in (254.857, 253.597, 255.999):
        assert 2 * (-128) + logF < 0                                  # eps*^2 |F| < 1
    return words, checks


# ---------------------------------------------------------------- (b) monomial identity
def check_monomial_identity():
    p, n = 17, 8
    L = [pow(2, i, p) for i in range(n)]
    rnd = random.Random(5)
    total = 0
    for k, s in [(2, 3), (2, 4), (3, 4), (3, 5)]:
        small = rs_code(p, L, k)
        big = rs_code(p, L, k + 1)
        xk = tuple(pow(x, k, p) for x in L)
        for _ in range(40):
            base = rnd.choice(big)
            u = list(base)
            for i in rnd.sample(range(n), rnd.randrange(0, n - s + 2)):
                u[i] = rnd.randrange(p)
            u = tuple(u)
            lhs = sum(agree(u, c) >= s for c in big)
            rhs = 0
            for g in range(p):
                w = tuple((a + g * b) % p for a, b in zip(u, xk))
                m = sum(agree(w, c) >= s for c in small)
                rhs += m
                if m:   # bad: x^k agrees with no degree < k polynomial on s > k points
                    assert all(agree(xk, c) <= k for c in small)
            assert lhs == rhs, (k, s, lhs, rhs)
            total += 1
    return total


# ---------------------------------------------------------------- (c) counting attack: exact average
def check_average_list():
    p, n, k = 5, 4, 2
    L = [1, 2, 4, 3]                                   # mu_4 in F_5
    code = rs_code(p, L, k)
    for s in (3, 4):
        tot = sum(sum(agree(u, c) >= s for c in code) for u in itertools.product(range(p), repeat=n))
        avg = Fraction(tot, p ** n)
        q = Fraction(1, p)
        formula = p ** k * sum(comb(n, j) * q ** j * (1 - q) ** (n - j) for j in range(s, n + 1))
        assert avg == formula, (s, avg, formula)
    return True


BLS = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
BN = 21888242871839275222246405745257275088548364400416034343698204186575808495617


def l2C(n, k):
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) / log(2)


def counting_threshold(n, k, logF, A):
    """first rung a where C(n,k+a)|F|^{-a} <= 2^A (log of the dominant term; the (1-1/|F|) factor is < 2^-200)."""
    lo, hi = 1, n - k
    while lo < hi:
        mid = (lo + hi) // 2
        if l2C(n, k + mid) - mid * logF > A:
            lo = mid + 1
        else:
            hi = mid
    return lo


def check_prize_thresholds():
    n = 2 ** 20
    want = {"BLS": (4114, 3359, 2261, 1409), "BN": (4135, 3375, 2273, 1416)}
    got = {}
    for name, prime in (("BLS", BLS), ("BN", BN)):
        logF = log2(prime)
        A = logF - 128
        row = []
        for den in (2, 4, 8, 16):
            k = n // den
            a = counting_threshold(n, k, logF, A)
            # the threshold is sharp by a wide margin on both sides (each rung costs log2|F| bits)
            assert l2C(n, k + a - 1) - (a - 1) * logF > A + 5
            assert l2C(n, k + a) - a * logF < A - 5
            row.append(a)
        got[name] = tuple(row)
        assert got[name] == want[name], (name, got[name])
    # every rate: the counting threshold is a bracket below the MCA answer rung (8193; 4097 at 1/16)
    for a_cnt, a_mca in zip(got["BLS"], (8193, 8193, 8193, 4097)):
        assert a_cnt < a_mca
    # (d) at the prize: the two-term word's coset-union list at rung 8192 is within the antipodal-union count
    assert abs(log2(comb(128, 63)) - 124.149) < 1e-3 and log2(comb(128, 63)) < log2(BLS) - 128
    return got


# ---------------------------------------------------------------- (d), (e) two-term words over a large prime
P = 998244353                                          # 2^23 * 119 + 1


def mu(n):
    w = pow(3, (P - 1) // n, P)
    return [pow(w, i, P) for i in range(n)]


def in_rs_on(S, vals, k):
    """u|_S agrees with a polynomial of degree < k  <=>  the GRS dual syndromes vanish."""
    m = len(S)
    wts = []
    for i, x in enumerate(S):
        d = 1
        for j, y in enumerate(S):
            if j != i:
                d = d * (x - y) % P
        wts.append(pow(d, P - 2, P))
    for e in range(m - k):
        if sum(w * v * pow(x, e, P) for w, v, x in zip(wts, vals, S)) % P:
            return False
    return True


def coset_unions(n, M, t):
    pts = mu(n)
    reps = list(range(n // M))                          # coset i = {zeta^(i + (n/M) l)}
    for Y in itertools.combinations(reps, t // M):
        T = {pts[(i + (n // M) * l) % n] for i in Y for l in range(M)}
        yield Y, T


def check_two_term_list():
    n, k, M = 64, 32, 4
    a = 2 * M
    j = a - M
    t = n - k - a
    pts = mu(n)
    zeta = pts[1]
    stats = {}
    for eps in (1, -1):
        u = [(pow(x, k + M, P) + eps * pow(x, n - j, P)) % P for x in pts]
        line_pierced = list_members = 0
        for Y, T in coset_unions(n, M, t):
            S = [x for x in pts if x not in T]
            vals = [u[pts.index(x)] for x in S]
            sigma = sum((i + (n // M) * l) for i in Y for l in range(M)) % n
            sign_ok = pow(zeta, sigma, P) == (-eps * (-1) ** t) % P
            # e_M(T) = -(sum of y^M over the base set)
            eM_zero = sum(pow(pts[i], M, P) for i in Y) % P == 0
            is_member = in_rs_on(S, vals, k)
            assert is_member == (sign_ok and eM_zero), (eps, Y)
            list_members += is_member
            line_pierced += sign_ok
        stats[eps] = (line_pierced, list_members)
        assert list_members < line_pierced
    return stats


def check_odd_dimension():
    n, M = 64, 4
    kp = 31                                             # odd dimension k' = n/2 - 1
    pts = mu(n)
    zeta = pts[1]
    a1 = M + 1                                          # t = n - k' - a' = 0 mod M forces a' = M + 1
    t = n - kp - a1
    assert t % M == 0 and (n - kp - 2 * M) % M != 0
    j = a1 - M
    out = {}
    for eps in (1, -1):
        u = [(pow(x, kp + M, P) + eps * pow(x, n - j, P)) % P for x in pts]
        xk = [pow(x, kp, P) for x in pts]
        listed = 0
        sign_count = 0
        for Y, T in coset_unions(n, M, t):
            S = [x for x in pts if x not in T]
            idx = [pts.index(x) for x in S]
            sigma = sum((i + (n // M) * l) for i in Y for l in range(M)) % n
            sign_ok = pow(zeta, sigma, P) == (-eps * (-1) ** t) % P
            sign_count += sign_ok
            # u agrees on S with a polynomial of degree <= k' (an RS[k'+1] = RS[32] codeword):
            # the list of the prize-shaped code at rung a' - 1 = M
            member = in_rs_on(S, [u[i] for i in idx], kp + 1)
            if sign_ok:
                assert member
            listed += member
        assert listed == sign_count
        out[eps] = listed
    return out


if __name__ == "__main__":
    w, c = check_projection()
    print(f"(a) projection lemma: {w} words, {c} projections, containment and collision bound hold")
    print(f"(b) monomial identity: {check_monomial_identity()} words, list(RS[k+1]) = sum over gamma, all gamma bad")
    check_average_list()
    print("(c) average list = |F|^k P[Bin >= k+a] exactly at F_5, n = 4")
    print(f"    counting thresholds (rates 1/2,1/4,1/8,1/16): {check_prize_thresholds()}")
    print(f"(d) two-term word, n = 64, M = 4, rung 8: (line pierced, list members) = {check_two_term_list()}")
    print(f"(e) odd dimension k' = 31: line reaches rung M+1 = 5; RS[32]-list at rung 4 = {check_odd_dimension()}")
    print("all assertions passed; the prize is not proved")
