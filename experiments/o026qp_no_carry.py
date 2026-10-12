"""o026qp -- link (C) of framework section 178 in Newton form: the committee sum S1 meets no carry at its leading digit
(Kummer note section 27.9; framework sections 115, 154, 165, 178).

Conventions of o026gi.  Level n, x = zeta_2n, pi = x - 1 (one tick), v(2) = n ticks (one turn).  Chiral points k = 1 mod 4 with the lifted
integer exponents, eta_k = x^k + x^-k, S1 = sum_{|B|=5} Vand(eta_B) (index order), floor = 20 + E_min.  The characteristic-2 model is the
reduction of the same integer Laurent polynomial S1(x) modulo 2, read at x = 1: its order is floor + 4 (ord_T sigma5 - e_min).
The integer polynomial is built with numpy modulo 2^20 (enough for every 2-adic valuation used here); S1(zeta) exactly with o026gi's Cyc.
Taylor coefficients at x = 1: c_j, with f(1 + pi) = sum_j c_j pi^j.  Newton function N(j) = n v2(c_j) + j.  m2 = min{j : c_j odd}.

Claims.
  (1) [P] Theorem A (Newton criterion).  For f in Z[x, 1/x]: if N(j) > m2 for every j < m2, then v(f(zeta_2n)) = m2; if min_j N(j) < m2
          and the minimum is attained once, then v(f(zeta_2n)) is that minimum (a carry sets the leading digit).  Proof: the series
          sum c_j pi^j converges to f(zeta) and v(c_j pi^j) = N(j); ultrametric inequality.  The hypothesis is invariant under f -> x^M f
          (x^M has c_0 = 1 and N(i) >= i), so any representatives of the exponents may be used.  Checked: f = pi^(n+5) + 2 pi^3 has
          v = n + 3 < m2 = n + 5 (the carry wins), and every row below.
  (2) [P] Proposition B (the carries of one committee).  For a committee B with l_B = 20 + E(B) and v_B = max v2(k_a - k_b) <= log2 n - 1:
          c_{l_B}(V_B) is odd, and for every j < l_B:   N(j) >= l_B + (l_B - j)(n / 2^(v_B - 1) - 1).
          At j = l_B - 2^(v_B - 1) this is the single carry l_B + n - 2^(v_B - 1) of the deepest chord's middle binomial (the carry lemma of
          framework section 154).  Proof: per chord x^d - 1 (v2(d) = v), Kummer gives v2 C(d, i) >= v - v2(i), hence
          N(i) >= 2^v + (2^v - i)(n/2^(v-1) - 1) for 0 < i < 2^v, with C(d, 2^v) odd (Lucas); units x^-k have N(i) >= i; the bound is
          preserved by products (term by term).  Checked on 80 random committees at 64 and 128; the single-carry value is attained on most.
  (3) [P] Corollary T (framework section 154 (T), re-derived in Newton form).  For j < floor, Proposition B (v_B <= log2 n - 1, so the
          slope is >= 3 and the deficit >= 3n/4) gives N(j) >= floor + max(3n/4, 3(floor - j)); for floor <= j < m2, c_j is even, so
          N(j) >= n + j.  Hence min_{j<m2} N(j) >= floor + 3n/4,
          and by Theorem A v(S1) = m2 whenever the skeleton m2 - floor is below 3n/4.  Beyond 3n/4, by Theorem A and Proposition B,
          (C) follows from the congruences
              (C_t)  c_j(S1) = 0 mod 2^(t+1)  for  floor - sk/3 <= j <= m2 - t n,   t = 1, 2, ...
          (outside that window Proposition B already gives N(j) > m2).  A carry from a tie at position j lands at j + n: one turn deeper
          than the tie (framework section 165 claim 1), so it reaches the leading digit only if the tie sits at least a turn below it.
  (4) [T] (C) holds on every configuration tested: v(S1(zeta)) = m2 (lifted exponents, index order) = m2 of the unlifted sorted class set
          (the characteristic-2 model), and v(S1) does not depend on the order of the points.  Scratch census (jetM, ncensus.py / census.py):
          level 64, every odd tree shape N = 5..15, 388 configurations (72 beyond 3n/4, 36 beyond a turn) plus 582 with two orders;
          level 128, every nine- and eleven-point shape and the 232 shapes with B >= 212 with skeleton >= 3n/4: 738 configurations,
          376 beyond a turn, skeletons up to 208 = 13n/8.  Harness: a seeded sample and four named rows at 64 (skeletons up to 80), twelve
          named rows at 128 (skeletons 104..208) with three point orders each.
  (5) [T] The carry margin  mu := min_{j < m2} N(j) - m2  is positive everywhere.  In class order (points sorted by j): mu >= 20 on the
          level-64 census (20 = n - 44 at the seven-point maximum, where the binding carry is the floor collision r1 = 0 and
          mu = n - skeleton); beyond 3n/4 the binding coefficient is a single carry (v2 = 1) at r1 = j - floor > 0 and mu >= n/4 + 8
          (24 at 64, 40 at 128, attained), so the floor count is = 0 mod 4 there and the first surviving carry sits at least n/4 + 8 ticks
          above (skeleton - n).  The margin depends on the order of the points (the signs); in shuffled orders it stays positive
          (minimum 16 in scratch shuffles at 64, 24 on the harness sample), while m2 and v(S1) do not move.
  (6) [C] (C_lin): in class order and beyond 3n/4, the first single carry of S1 sits at r1 >= skeleton - n + n/4 + 8 and no double carry
          lies below floor - 8 (data: r2 >= -8 at 128).  Carries with v2 >= 3 are harmless in the window of (3) as soon as the skeleton is
          below 9n/4, which the uniform law gives for the model (<= 2n - 36).  So (C_lin) with Theorem A gives (C),
          v(S1) = floor + 4 (ord_T sigma5 - e_min) for every configuration, and then the true skeleton is <= 2n - 36: the skeleton half
          of CORE2's linear birth bound.

Claims added for (C_lin) (Kummer note section 27.9, continued).
  (7) [P] The Witt split.  With T = x + 1/x - 2 (v(T) = 2), Box_k = sum_{|i| <= (k-1)/2} x^i (a unit, Box_k(1) = k) and z_k = Box_k^2:
          eta_k = 2 + T Box_k^2 exactly in Z[zeta_2n], so Vand(eta_B) = T^10 Vand(z_B) = T^10 A_B P_B with A_B = Vand(Box_B) and
          P_B = prod_{a<b in B}(Box_a + Box_b).  Since P_B = A_B + 2 D_B (each chord: Box_a + Box_b = (Box_a - Box_b) + 2 Box_b),
              S1 = T^10 (sigma^2 + 2 W),   sigma = sum_B A_B,   W = W_sign - e2(A),   W_sign = sum_B A_B D_B,   e2(A) = sum_{B<B'} A_B A_B'.
          sigma^2 is the characteristic-2 model (Frobenius); 2W is the whole carry layer.  Hence (C) holds as soon as v(sigma^2) is carry-free
          and  v(W) > v(sigma^2) - n.  Checked exactly on three rows.
  (8) [P] The two carry sources.  (a) Collisions: e2(A) = (sigma^2 - sum_B A_B^2)/2 and, by Cauchy-Binet, sum_B A_B^2 = det H with
          H_cd = sum_b Box_b^(c+d) (a Hankel determinant of power sums; sigma is the de Bruijn Pfaffian).  These are the equal-sign tied
          pairs.  (b) Sign carries inside chords: W_sign = sum_{a<b} Box_b Q_ab / (Box_a - Box_b) + 2 (...), Q_ab = sum_{B > {a,b}} A_B^2,
          i.e. modulo 2 a sum over point pairs of the pair-restricted committee squares divided by the pair's chord.  Checked exactly.
  (9) [T] Census (scratch wcensus.py: all 320 configurations with N >= 7 of the level-64 census of claim (4)):
          v(S1/T^10) = 2 v(sigma) on all 320 (the model leads);  v(e2) >= v(sigma^2) on all 320 (the collision carries, the Klein-paired
          equal-sign pairs, lie a full turn below the window, so they never bind);  the Witt margin n + v(W) - v(sigma^2) is >= 20 on all
          320, and v(W) = v(W_sign) < v(e2) on 294.  So the binding carry of (C) is the sign carry (b), not a collision.
 (10) [C] (C_sign): v(W_sign) > v(sigma^2) - n for every configuration, with margin n/4 + 8 beyond 3n/4 in class order.  Together with
          (9)'s v(e2) >= v(sigma^2) (also [C] in general) and a carry-free sigma, this is (C_lin) and gives (C).
 (11) [P] The square lever does not transfer as "unit squares are 1 mod 8": Z[zeta_2n] is ramified and (1 + pi)^2 - 1 has valuation 2.
          What survives is (8a): the square part sum_B A_B^2 = det H differs from sigma^2 only by the collisions 2 e2, which (9) finds deep;
          the non-square part of S1 is W_sign.
Runtime: about 20 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time
from math import comb

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1
K = 20
MOD = 1 << K
_C = {}


def cyc(n):
    if n not in _C:
        _C[n] = Cyc(n)
    return _C[n]


def emin(n, ks):
    return min(sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(T, 2)) for T in itertools.combinations(ks, 5))


# ---- S1 at zeta (exact, Z[zeta_2n]) by the column DP: sum over 5-subsets of det[eta_b^c], c = 0..4 ----
def rot(n, a, e):
    e %= 2 * n
    s = 1
    if e >= n:
        e, s = e - n, -1
    return [-s * a[i - e + n] for i in range(e)] + [s * a[i - e] for i in range(e, n)]


def S1_zeta(n, ks):
    F = {0: cyc(n).mono(0)}
    for k in ks:
        G = dict(F)
        for S, val in F.items():
            for c in range(5):
                if S >> c & 1:
                    continue
                sign = -1 if bin(S >> (c + 1)).count("1") % 2 else 1
                p = [0] * n
                for m in range(c + 1):
                    p = [a + sign * comb(c, m) * b for a, b in zip(p, rot(n, val, k * (c - 2 * m)))]
                T = S | 1 << c
                G[T] = [a + b for a, b in zip(G[T], p)] if T in G else p
        F = G
    return F[31]


# ---- S1 as an integer Laurent polynomial (mod 2^K), its Taylor coefficients at x = 1, and the Newton data ----
def S1_poly(ks):
    O = 10 * max(abs(k) for k in ks)
    Ln = 2 * O + 1
    F = {0: np.zeros(Ln, dtype=np.int64)}
    F[0][O] = 1
    for k in ks:
        G = {S: a.copy() for S, a in F.items()}
        for S, a in F.items():
            for c in range(5):
                if S >> c & 1:
                    continue
                sign = -1 if bin(S >> (c + 1)).count("1") % 2 else 1
                T = S | 1 << c
                acc = G.get(T)
                if acc is None:
                    acc = np.zeros(Ln, dtype=np.int64)
                for m in range(c + 1):
                    e, coef = k * (c - 2 * m), sign * comb(c, m)
                    if e >= 0:
                        acc[e:] += coef * a[:Ln - e]
                    else:
                        acc[:Ln + e] += coef * a[-e:]
                G[T] = acc % MOD
        F = G
    return F[31]


def taylor(p, jmax=None):
    """c_0, c_1, ... (mod 2^K) of p(x) at x = 1, up to the first odd one"""
    nz = np.nonzero(p % MOD)[0]
    arr = p[nz[0]:nz[-1] + 1] % MOD
    cs = []
    while len(arr):
        cs.append(int(arr.sum() % MOD))
        if cs[-1] % 2 or (jmax is not None and len(cs) > jmax):
            break
        arr = (np.cumsum(arr[::-1]) % MOD)[::-1][1:]
    return cs


def v2m(c):
    c %= MOD
    return K if c == 0 else v2(c)


def newton(n, cs):
    m2 = len(cs) - 1
    assert cs[m2] % 2 == 1
    Ns = [(n * v2m(c) + j, j, v2m(c)) for j, c in enumerate(cs[:m2])]
    return m2, Ns


def analyse(n, ks):
    fl = 20 + emin(n, ks)
    m2, Ns = newton(n, taylor(S1_poly(ks)))
    mu = min(Ns)[0] - m2
    single = [j - fl for N_, j, v in Ns if v == 1]
    return fl, m2, mu, (min(single) if single else None), min(Ns)


ROWS128 = [  # (class set j, lifted ks) at level 128, skeletons 104..208 (scratch census: the six smallest margins and six of the largest skeletons)
    ((0, 1, 5, 8, 13, 16, 21, 24, 29), [1, 5, 21, 33, 53, 65, 85, 97, 117]),
    ((0, 1, 4, 5, 12, 13, 17, 20, 21, 28, 29), [1, 5, 17, 21, 49, 53, 69, 81, 85, 113, 117]),
    ((0, 1, 3, 4, 7, 12, 15, 20, 23, 28, 31), [1, 5, 13, 17, 29, 49, 61, 81, 93, 113, 125]),
    ((0, 1, 4, 5, 9, 12, 13, 20, 21, 28, 29), [1, 5, 17, 21, 37, 49, 53, 81, 85, 113, 117]),
    ((0, 1, 3, 5, 7, 13, 15, 21, 23, 29, 31), [1, 5, 13, 21, 29, 53, 61, 85, 93, 117, 125]),
    ((0, 2, 6, 8, 14, 16, 22, 24, 30), [1, 9, 25, 33, 57, 65, 89, 97, 121]),
    (None, [1 + 4 * j for j in (0, 1, 2, 3, 5, 6, 7, 9, 10, 11, 13, 14, 15, 17, 18, 19, 21, 22, 23, 25, 26, 27, 29, 30, 31)]),
    (None, [1 + 4 * j for j in (0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 29, 30, 31)]),
    (None, [1 + 4 * j for j in range(32) if j not in (8, 16, 24)]),
    (None, [1 + 4 * j for j in range(32) if j != 16]),
    (None, [1 + 4 * j for j in (0, 1, 3, 4, 5, 7, 9, 11, 12, 13, 15, 17, 19, 20, 21, 23, 25, 27, 28, 29, 31)]),
    (None, [129, 5, 9, 13, 145, 25, 29, 33, 165, 41, 173, 49, 185, 61, 193, 69, 201, 205, 81, 89, 225, 229, 105, 237, 241, 249, 253]),
]

# ---- claims (7)-(11): the Witt split ----
def box(C, k):
    r = [0] * C.n
    h = (k - 1) // 2
    for i in range(-h, h + 1):
        r = C.add(r, C.mono(i))
    return r


def vand_sum(C, pts):
    pw = [[C.mono(0)] for _ in pts]
    for i, q in enumerate(pts):
        for c in range(4):
            pw[i].append(C.mul(pw[i][-1], q))
    F = {0: C.mono(0)}
    for i in range(len(pts)):
        G = dict(F)
        for S, val in F.items():
            for c in range(5):
                if S >> c & 1:
                    continue
                sign = -1 if bin(S >> (c + 1)).count("1") % 2 else 1
                T = S | 1 << c
                q = C.scal(sign, C.mul(val, pw[i][c]))
                G[T] = C.add(G[T], q) if T in G else q
        F = G
    return F[31]


def half(a):
    assert all(c % 2 == 0 for c in a)
    return [c // 2 for c in a]


def witt(n, ks, pair_form):
    C = cyc(n)
    Bx = [box(C, k) for k in ks]
    T = C.add(C.add(C.mono(1), C.mono(-1)), C.scal(-2, C.mono(0)))
    for k, b in zip(ks, Bx):
        assert C.add(C.mono(k), C.mono(-k)) == C.add(C.scal(2, C.mono(0)), C.mul(T, C.mul(b, b)))
    sig = vand_sum(C, Bx)
    Z = vand_sum(C, [C.mul(b, b) for b in Bx])
    T10 = C.mono(0)
    for _ in range(10):
        T10 = C.mul(T10, T)
    assert C.mul(T10, Z) == S1_zeta(n, ks)
    W = half(C.sub(Z, C.mul(sig, sig)))
    sA, sA2, sAD = [0] * n, [0] * n, [0] * n
    for Bs in itertools.combinations(range(len(ks)), 5):
        a, q = C.mono(0), C.mono(0)
        for i, j in itertools.combinations(Bs, 2):
            a, q = C.mul(a, C.sub(Bx[i], Bx[j])), C.mul(q, C.add(Bx[i], Bx[j]))
        sA, sA2, sAD = C.add(sA, a), C.add(sA2, C.mul(a, a)), C.add(sAD, C.mul(a, half(C.sub(q, a))))
    assert sA == sig
    # Cauchy-Binet: sum_B A_B^2 = det of the Hankel matrix of power sums
    p = [[0] * n for _ in range(9)]
    for b in Bx:
        t = C.mono(0)
        for e in range(9):
            p[e] = C.add(p[e], t)
            t = C.mul(t, b)
    H = [0] * n
    for perm in itertools.permutations(range(5)):
        sg = (-1) ** sum(1 for x in range(5) for y in range(x + 1, 5) if perm[x] > perm[y])
        t = C.mono(0)
        for c in range(5):
            t = C.mul(t, p[c + perm[c]])
        H = C.add(H, C.scal(sg, t))
    assert H == sA2
    e2 = half(C.sub(C.mul(sig, sig), sA2))
    assert C.sub(sAD, e2) == W
    if pair_form:
        N = len(ks)
        tot = [0] * n
        for a_, b_ in itertools.combinations(range(N), 2):
            rest = [c for c in range(N) if c not in (a_, b_)]
            R = [0] * n
            for Cs in itertools.combinations(rest, 3):
                t = C.mono(0)
                for i, j in itertools.combinations(Cs, 2):
                    t = C.mul(t, C.sub(Bx[i], Bx[j]))
                for c in Cs:
                    t = C.mul(t, C.mul(C.sub(Bx[a_], Bx[c]), C.sub(Bx[b_], Bx[c])))
                R = C.add(R, C.mul(t, t))
            tot = C.add(tot, C.mul(C.mul(Bx[b_], C.sub(Bx[a_], Bx[b_])), R))
        assert all(c % 2 == 0 for c in C.sub(sAD, tot))
    v = lambda a: C.val(a) if any(a) else 10 ** 6
    return dict(vZ=v(Z), vsig=v(sig), vW=v(W), ve2=v(e2), vAD=v(sAD))


def witt_claims(t0):
    C = cyc(64)
    assert C.val(C.sub(C.mono(2), C.mono(0))) == 2  # (1 + pi)^2 - 1 = x^2 - 1: a unit square need not be 1 mod 8 here (claim 11)
    for ks, pf, wm in (([1, 9, 17, 49, 69, 97, 101], True, 20), ([1, 5, 17, 21, 25, 33, 37, 49, 53], True, 24),
                       ([65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57], False, 20)):
        ks = sorted(ks, key=lambda k: k % 64)
        d = witt(64, ks, pf)
        assert d["vZ"] == 2 * d["vsig"] and d["ve2"] >= 2 * d["vsig"] and d["vW"] == d["vAD"] < d["ve2"]
        assert 64 + d["vW"] - 2 * d["vsig"] == wm, (ks, d)
    print(f"(7)-(11) Witt split S1 = T^10 (sigma^2 + 2W) exact; Cauchy-Binet; pair form mod 2; sigma^2 leads, collisions deep, "
          f"sign carries bind with Witt margins 20 / 24 / 20 [{time.time() - t0:.0f} s]")


if __name__ == "__main__":
    t0 = time.time()

    # (1) Theorem A: a toy where the carry wins, and the criterion on a named row
    for n in (64, 128):
        C = cyc(n)
        P = C.add(C.mono(1), C.scal(-1, C.mono(0)))  # pi = x - 1
        pw = [C.mono(0)]
        for _ in range(n + 5):
            pw.append(C.mul(pw[-1], P))
        f = C.add(pw[n + 5], C.scal(2, pw[3]))
        assert C.val(f) == n + 3 and C.val(pw[n + 5]) == n + 5
    fl, m2, mu, r1, _ = analyse(64, [1, 9, 17, 49, 69, 97, 101])
    assert (fl, m2, mu, r1) == (108, 152, 40, 20) and cyc(64).val(S1_zeta(64, [1, 9, 17, 49, 69, 97, 101])) == 152
    print(f"(1) Theorem A: pi^(n+5) + 2 pi^3 has v = n + 3; (1,9,17,49,69,97,101): m2 = 152 = v(S1), margin 40 (single carry at floor + 20) [{time.time() - t0:.0f} s]")

    # (2) Proposition B on single committees
    rnd = random.Random(2)
    eq = 0
    for n in (64, 128):
        for _ in range(40):
            ks = [1 + 4 * j + n * rnd.randrange(2) for j in rnd.sample(range(n // 4), 5)]
            lB = 20 + emin(n, ks)
            vB = max(v2((a - b) % (2 * n)) for a, b in itertools.combinations(ks, 2))
            assert vB <= n.bit_length() - 2
            m2, Ns = newton(n, taylor(S1_poly(ks)))
            # the trimmed polynomial differs from V_B by a unit x^M: compare with the bound after re-basing at the true order
            assert m2 == lB == cyc(n).val(S1_zeta(n, ks)), (ks, m2, lB)
            rho = n // 2 ** (vB - 1) - 1
            assert all(N_ >= lB + (lB - j) * rho for N_, j, v in Ns), ks
            eq += min(Ns)[0] == lB + n - 2 ** (vB - 1)
    assert eq >= 50
    print(f"(2) Proposition B: convex carry bound on 80 committees; single-carry value attained on {eq} [{time.time() - t0:.0f} s]")

    # (3)-(5) the census sample at 64 and the named rows at 128
    rnd = random.Random(26)
    seen = {"below": 0, "beyond34": 0, "beyond_turn": 0}
    mu_any = []
    for N, cnt in ((7, 16), (9, 16), (11, 12), (13, 8), (15, 3)):
        for _ in range(cnt):
            js = sorted(rnd.sample(range(16), N))
            ks = [1 + 4 * j + 64 * rnd.randrange(2) for j in js]  # class order (sorted by j), lifted
            fl, m2, mu, r1, _ = analyse(64, ks)
            sk = m2 - fl
            m2u = newton(64, taylor(S1_poly([1 + 4 * j for j in js])))[0]
            sh = rnd.sample(ks, N)
            fl2, m2s, mus_, r1s, _ = analyse(64, sh)
            assert m2u == m2 == m2s == cyc(64).val(S1_zeta(64, ks)) == cyc(64).val(S1_zeta(64, sh)), (ks, m2, m2u)
            assert mu >= 20 and mus_ > 0, (ks, mu, mus_)
            mu_any.append(mus_)
            if sk < 48:
                assert mu >= 48 - sk  # Corollary T
                seen["below"] += 1
            else:
                assert mu >= 64 // 4 + 8 and r1 is not None and r1 > 0, (ks, mu, r1)
                seen["beyond34"] += 1
            seen["beyond_turn"] += sk >= 64
    for ks, skn in (([1 + 4 * j for j in range(15)], 80), ([1, 5, 9, 77, 17, 21, 25, 33, 37, 105, 109, 49, 57], 68),
                    ([1, 5, 17, 21, 25, 33, 37, 49, 53], 72), ([1, 5, 9, 13, 17, 21, 25, 37, 49, 53, 57], 44)):
        ks = sorted(ks, key=lambda k: k % 64)
        fl, m2, mu, r1, _ = analyse(64, ks)
        assert m2 - fl == skn and m2 == cyc(64).val(S1_zeta(64, ks)) and mu >= 20, (ks, m2 - fl, mu)
        if skn >= 48:
            assert mu >= 24 and r1 > 0
            seen["beyond34"] += 1
            seen["beyond_turn"] += skn >= 64
    assert seen["beyond34"] >= 8 and seen["beyond_turn"] >= 6
    print(f"(3)-(5) level 64 sample: {seen}; v(S1) = m2 = model in class order and in a shuffled order; class-order margins >= 20, "
          f"shuffled-order margins >= {min(mu_any)} [{time.time() - t0:.0f} s]")

    n = 128
    mus = []
    for js, ks in ROWS128:
        fl, m2, mu, r1, _ = analyse(n, ks)
        sk = m2 - fl
        cls = sorted(1 + 4 * (((k % n) - 1) // 4) for k in ks)
        assert newton(n, taylor(S1_poly(cls)))[0] == m2
        vals = {cyc(n).val(S1_zeta(n, o)) for o in (ks, ks[::-1], random.Random(len(ks)).sample(ks, len(ks)))}
        assert vals == {m2}, (ks, vals, m2)
        assert sk >= 96 and mu >= n // 4 + 8 and r1 is not None and r1 > 0, (ks, sk, mu, r1)
        mus.append((sk, mu))
    assert min(m for s, m in mus) == 40 and max(s for s, m in mus) == 208 and sum(1 for s, m in mus if s >= n) >= 8
    print(f"(4)-(5) level 128 rows: (skeleton, margin) {mus}; three orders agree [{time.time() - t0:.0f} s]")
    witt_claims(t0)
    print("all claims pass.  The prize is not proved.")
