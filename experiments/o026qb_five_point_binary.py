"""o026qb -- committees inside the point form, a closed form and a binary proof of the five-point lemma, and the certificate as one
integer polynomial in s = zeta_(n/2) (addendum to note KUMMER_TRACE_POINT_FORM_20261011.md, sections 6-9).

Conventions of o026qa.  Chiral points x_j = zeta^k_j written in the frame of the hole h = zeta_8 as x_j = h t s^(a_j), t = zeta, s = t^4 = zeta_(n/2),
k_j = n/4 + 1 + 4 a_j.  m_j = point window of o026qa claim 6, 3 m_j / 2 = (a^2 + b^2)(ab - 3) - (bA + aB) in the relative power sums.

Claims.
  (1) [P] Subset expansion of the point window.  Every monomial of m_j involves at most four relative points, and the window of the empty set and
      of one relative point pair vanish (K = 0, 2), so by Moebius inversion, with K = N - 1,
          m_j(X) = sum_(|S|=4) m_j(j + S) + (5 - N) sum_(|T|=3) m_j(j + T) + c_N sum_l m_j({j, l}),   c_N = 1 - (N-2) + C(N-2,2) - C(N-2,3).
      Closed forms (grid identities): K = 1: 3m/2 = -3 (r^4 + 1)/r^2;  K = 2: m = 0 (the three-point window vanishes, so G_3 = 0 point by point);
      K = 4:  3m/2 = 3 prod_(l<l') (r_l + r_l') (r_1 r_2 r_3 r_4 + 1) / (r_1 r_2 r_3 r_4)^2   (a product of sum-chords).  Exact on configurations.
  (2) [P] Five-point closed form:  2 G_5 = -i prod_(a<b) (x_a + x_b) X^-4 sum_(h^4=-1) (X - h) prod_(h' != h) F(h'),  and exactly
          G_5 = -2i prod_(a<b) (x_a + x_b) X^-4 N_a(zeta_(n/2)),
      N_a(s) = sum over e_0 in {0,1}, e_1..e_5 in {0,..,3}, e_0 + sum e_j = 0 mod 4, of s^((A+1) e_0 + sum e_j a_j + (e_0 + sum e_j)/4), A = sum a_j:
      512 monomials with coefficient 1.  Exact at n = 32, 64, 128.
  (3) [P] Binary proof of the five-point lemma v(G_5) = n + 20 + E: in F_2[s] the polynomial N_a vanishes to order exactly 5 at s = 1, because
      the first eight pi-adic digits of w = (1 + s) z, z = (1 + t s^(A+1)) / prod (1 - t s^(a_j)), are 1 + pi^3 + pi^4 + c (pi^6 + pi^7) by the
      carry identity C(A+1, 2) + sum C(a_j, 2) = A + e_2(a) (mod 2), and [pi^6 + pi^7]_0 = 0.  Checked: order 5 on 400 random a, and
      v(N_a(zeta_(n/2))) = 20 on the configurations of (2).
  (4) [P] The certificate as one integer polynomial: for odd N,
          G_N = ((-i)^N / 2) X^-2 Phi_a(zeta_(n/2)),   Phi_a(s) = [ m(t) prod_j (1 - t s^(a_j))^2 (1 + t^2 s^(2 a_j)) ]_(t^0),
      where [.]_(t^0) keeps the t-exponents divisible by 4 and replaces t^4 by s, and m(t) is the hole window with u = t sum s^a, v = t^-1 sum s^-a,
      U = t^3 sum s^3a, V = t^-3 sum s^-3a.  (Core_2) <=> s^(n/4) + 1 does not divide Phi_a(s) in Z[s, s^-1].  Exact for N = 5, 7, 9.
  (5) [P] The turn expansion: (1 - t b)^2 (1 + t^2 b^2) = (1 + s b^4) - 2 t b (1 - t b + t^2 b^2), so
          Phi_a = sum_(S subset [N]) (-2)^|S| prod_(j not in S) (1 + s^(4 a_j + 1)) [ m prod_(j in S) (t b_j - t^2 b_j^2 + t^3 b_j^3) ]_(t^0),
      whose S = empty term is Pi * [m]_(t^0) = Pi * 4 (alpha_1 alpha_-1 - 1), alpha_(+-1) = sum s^(+-a_j) (Corollary 2.2).  Exact for N = 7.
  (6) [P] / [T] Committees.  y_0 = sum_j omega_j m_j splits exactly as A5 + A4 + A2 by (1); each five-committee piece is
          Gamma(Q; X) = prod_(pairs in Q) (x + x') X_Q^-2 [ -sum_h (X_Q - h) kappa(h)/F_Q(h) + 4 sum_(k not in Q) x_k kappa'_k phi_Q(x_k)/F_Q(x_k) ],
      kappa(z) = prod_(k not in Q) (x_k + z)/(x_k - z), phi_Q(z) = (z^4 - 1)(X_Q + z^5)/(z (z^4 + 1)) [P, exact].  Measured [T] on four seven-point
      configurations at level 64: the hole parts equal sum_Q kappa_0(Q) y_0(Q), kappa_0 = prod_(k not in Q) (x_k^4 - 1)/(x_k^4 + 1), to relative depth
      >= n + 56; y_0 = -sum_Q kappa_0(Q) y_0(Q) to relative depth >= n + 24 (the committee expansion of framework section 58 with its sign
      (-1)^((N-5)/2)); the even-committee and outsider pieces add up to -2 y_0 to the same depth.
Runtime: about 10 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time
from collections import defaultdict
from fractions import Fraction
from functools import reduce
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


# ------------------------------------------------------------------ (1) window identities on grids (rational arithmetic)
def window3(rs):
    """3m/2 for relative points rs (list of nonzero Fractions)."""
    a = sum(rs, Fraction(0))
    b = sum((1 / r for r in rs), Fraction(0))
    A = sum((r ** 3 for r in rs), Fraction(0))
    B = sum((1 / r ** 3 for r in rs), Fraction(0))
    return (a * a + b * b) * (a * b - 3) - (b * A + a * B)


def grid_windows():
    vals = [Fraction(v) for v in (1, -1, 2, -2, 3, Fraction(1, 2), Fraction(-1, 3), 5)]   # 8 > degree 7 in each variable
    for r in vals:
        assert window3([r]) == -3 * (r ** 4 + 1) / r ** 2
    for r1, r2 in itertools.product(vals, repeat=2):
        assert window3([r1, r2]) == 0
    cnt = 0
    for rs in itertools.product(vals, repeat=4):
        p = reduce(lambda x, y: x * y, rs)
        pairs = reduce(lambda x, y: x * y, [rs[i] + rs[j] for i, j in itertools.combinations(range(4), 2)])
        assert window3(list(rs)) == 3 * pairs * (p + 1) / p ** 2
        cnt += 1
    return cnt


def subset_expansion_exact(C, ks):
    n, N = C.n, len(ks)
    one = C.mono(0)
    mul = lambda *f: reduce(C.mul, f, one)
    ps = lambda rel, e: reduce(C.add, [C.mono(e * k) for k in rel], [0] * n)

    def w3(kj, sub):
        rel = [k - kj for k in sub]
        a, b, A, B = ps(rel, 1), ps(rel, -1), ps(rel, 3), ps(rel, -3)
        return C.sub(mul(C.add(mul(a, a), mul(b, b)), C.sub(mul(a, b), C.scal(3, one))), C.add(mul(b, A), mul(a, B)))
    cN = 1 - (N - 2) + comb(N - 2, 2) - comb(N - 2, 3)
    for j, kj in enumerate(ks):
        others = [k for i, k in enumerate(ks) if i != j]
        tot = [0] * n
        for size, coef in ((4, 1), (3, 5 - N), (1, cN)):
            for sub in itertools.combinations(others, size):
                tot = C.add(tot, C.scal(coef, w3(kj, list(sub))))
        assert tot == w3(kj, others), (ks, j)
    return True


# ------------------------------------------------------------------ (2), (3) five points
def Npoly(a):
    A = sum(a)
    out = defaultdict(int)
    for e0 in (0, 1):
        for es in itertools.product(range(4), repeat=5):
            T = e0 + sum(es)
            if T % 4 == 0:
                out[e0 * (A + 1) + sum(e * x for e, x in zip(es, a)) + T // 4] += 1
    return out


def five_point(C, ks):
    n = C.n
    one = C.mono(0)
    mul = lambda *f: reduce(C.mul, f, one)
    a = [(k - n // 4 - 1) // 4 for k in ks]
    V = mul(*[C.add(C.mono(p), C.mono(q)) for p, q in itertools.combinations(ks, 2)])
    X = sum(ks)
    H = [b * n // 4 for b in (1, 3, 5, 7)]
    Fh = lambda h: mul(*[C.sub(C.mono(h), C.mono(k)) for k in ks])
    hs = [0] * n
    for h in H:
        hs = C.add(hs, mul(C.sub(C.mono(X), C.mono(h)), *[Fh(g) for g in H if g != h]))
    assert C.scal(2, C.G(ks)) == C.scal(-1, mul(C.mono(n // 2), V, C.mono(-4 * X), hs))
    val = [0] * n
    for e, c in Npoly(a).items():
        val = C.add(val, C.scal(c, C.mono(4 * e)))
    assert C.G(ks) == C.scal(-2, mul(C.mono(n // 2), V, C.mono(-4 * X), val))
    assert C.val(val) == 20 and C.val(hs) == 2 * n + 20
    return True


def f2_order_at_1(p):
    """order of vanishing at s = 1 of a polynomial over F_2 given as an int bitmask."""
    k = 0
    while p:
        if bin(p).count("1") % 2:
            return k
        q, r = 0, p
        for i in range(p.bit_length() - 1, 0, -1):
            if (r >> i) & 1:
                q |= 1 << (i - 1)
                r ^= 0b11 << (i - 1)
        p, k = q, k + 1
    return None


def carry_identity_and_orders():
    rnd = random.Random(1)
    for _ in range(400):
        a = [rnd.randrange(0, 64) for _ in range(5)]
        A = sum(a)
        e2 = sum(x * y for x, y in itertools.combinations(a, 2))
        assert (comb(A + 1, 2) + sum(comb(x, 2) for x in a) - A - e2) % 2 == 0
        mask = 0
        for e, c in Npoly(a).items():
            if c % 2:
                mask ^= 1 << e
        assert f2_order_at_1(mask) == 5, a
    return True


# ------------------------------------------------------------------ (4), (5) the polynomial Phi_a
def pmul(P, Q):
    R = defaultdict(int)
    for (a1, b1), c1 in P.items():
        for (a2, b2), c2 in Q.items():
            R[(a1 + a2, b1 + b2)] += c1 * c2
    return {k: v for k, v in R.items() if v}


def padd(*Ps):
    R = defaultdict(int)
    for P in Ps:
        for k, v in P.items():
            R[k] += v
    return {k: v for k, v in R.items() if v}


def sc(c, P):
    return {k: c * v for k, v in P.items()}


ONE = {(0, 0): 1}


def hole_window3(a):
    """3m/2 as a Laurent polynomial in (t, s): keys (t-exponent, s-exponent)."""
    u, v, U, V = defaultdict(int), defaultdict(int), defaultdict(int), defaultdict(int)
    for x in a:
        u[(1, x)] += 1
        v[(-1, -x)] += 1
        U[(3, 3 * x)] += 1
        V[(-3, -3 * x)] += 1
    u, v, U, V = dict(u), dict(v), dict(U), dict(V)
    u3, v3 = pmul(pmul(u, u), u), pmul(pmul(v, v), v)
    return padd(pmul(padd(v, ONE), padd(u3, sc(-1, U))), pmul(padd(u, ONE), padd(v3, sc(-1, V))),
                sc(3, pmul(padd(pmul(u, v), sc(-1, ONE)), padd(u, v, sc(2, ONE)))))


def t0(W):
    out = defaultdict(int)
    for (et, es), c in W.items():
        if et % 4 == 0:
            out[es + et // 4] += c
    return {k: v for k, v in out.items() if v}


def Phi3(a):
    P = ONE
    for x in a:
        f = {(0, 0): 1, (1, x): -1}
        P = pmul(P, pmul(pmul(f, f), {(0, 0): 1, (2, 2 * x): 1}))
    return t0(pmul(hole_window3(a), P))


def Phi3_turns(a):
    tot = {}
    for S in itertools.product((0, 1), repeat=len(a)):
        P = ONE
        for x, inS in zip(a, S):
            if inS:
                P = pmul(P, {(1, x): -2, (2, 2 * x): 2, (3, 3 * x): -2})      # -2 t b (1 - t b + t^2 b^2)
            else:
                P = pmul(P, {(0, 0): 1, (0, 4 * x + 1): 1})                    # 1 + s b^4
        tot = padd(tot, t0(pmul(hole_window3(a), P)))
    return tot


def poly_form(C, ks):
    n, N = C.n, len(ks)
    a = [(k - n // 4 - 1) // 4 for k in ks]
    val = [0] * n
    for e, c in Phi3(a).items():
        val = C.add(val, C.scal(c, C.mono(4 * e)))
    # 3G = (-i)^N X^-2 Phi3
    return C.scal(3, C.G(ks)) == C.mul(C.mono(-(n // 2) * N), C.mul(C.mono(-2 * sum(ks)), val))


# ------------------------------------------------------------------ (6) committees, exact fractions in Q(zeta)
def committee_checks(n, ks):
    C = Cyc(n)
    ONEc, ZERO = C.mono(0), [0] * n

    class F:
        def __init__(s, a, b=None):
            s.a, s.b = a, (ONEc if b is None else b)

        def __add__(s, o):
            return F(C.add(C.mul(s.a, o.b), C.mul(o.a, s.b)), C.mul(s.b, o.b))

        def __sub__(s, o):
            return F(C.sub(C.mul(s.a, o.b), C.mul(o.a, s.b)), C.mul(s.b, o.b))

        def __mul__(s, o):
            return F(C.mul(s.a, o.a), C.mul(s.b, o.b))

        def __truediv__(s, o):
            return F(C.mul(s.a, o.b), C.mul(s.b, o.a))

        def val(s):
            va = C.val(s.a)
            return None if va is None else va - C.val(s.b)
    M = lambda e: F(C.mono(e))
    c = lambda k: F(C.scal(k, ONEc))
    prod = lambda it: reduce(lambda p, q: p * q, it, c(1))
    ssum = lambda it: reduce(lambda p, q: p + q, it, F(ZERO))
    N = len(ks)
    X = [M(k) for k in ks]
    H = [n // 4 * b for b in (1, 3, 5, 7)]

    def w3(j, R):
        rel = [r / j for r in R if r is not j]
        a = ssum(rel)
        b = ssum(c(1) / r for r in rel)
        A = ssum(r * r * r for r in rel)
        B = ssum(c(1) / (r * r * r) for r in rel)
        return (a * a + b * b) * (a * b - c(3)) - (b * A + a * B)

    def omega(j):
        return (j * j * j * j - c(1)) / (j * j * j * j + c(1)) * prod((x + j) / (x - j) for x in X if x is not j)
    two3 = F(C.scal(2, ONEc), C.scal(3, ONEc))
    y0 = ssum(omega(x) * w3(x, X) for x in X) * two3
    cK = {5: 1, 4: 5 - N, 2: 1 - (N - 2) + comb(N - 2, 2) - comb(N - 2, 3)}
    parts = {}
    for size in (5, 4, 2):
        parts[size] = c(cK[size]) * ssum(omega(x) * w3(x, list(R)) for R in itertools.combinations(X, size) for x in R) * two3
    assert (y0 - (parts[5] + parts[4] + parts[2])).val() is None
    Fz = lambda S, w: prod(w - x for x in S)
    hole_tot, out_tot, k0_tot = F(ZERO), F(ZERO), F(ZERO)
    for Qi in itertools.combinations(range(N), 5):
        Q = [X[i] for i in Qi]
        O = [X[i] for i in range(N) if i not in Qi]
        XQ = prod(Q)
        pre = prod(Q[p] + Q[q] for p, q in itertools.combinations(range(5), 2)) / (XQ * XQ)
        kap = lambda w: prod((xk + w) / (xk - w) for xk in O)
        phi = lambda w: (w * w * w * w - c(1)) * (XQ + w * w * w * w * w) / (w * (w * w * w * w + c(1)))
        hole = ssum((XQ - M(h)) * kap(M(h)) / Fz(Q, M(h)) for h in H)
        outs = ssum(c(4) * xk * prod((xo + xk) / (xo - xk) for xo in O if xo is not xk) * phi(xk) / Fz(Q, xk) for xk in O)
        gam = ssum(omega(x) * w3(x, Q) for x in Q) * two3
        assert (gam - pre * (outs - hole)).val() is None                      # the residue formula for Gamma(Q; X)
        k0 = prod((x * x * x * x - c(1)) / (x * x * x * x + c(1)) for x in O)
        hole_tot = hole_tot - pre * hole
        out_tot = out_tot + pre * outs
        k0_tot = k0_tot - pre * k0 * ssum((XQ - M(h)) / Fz(Q, M(h)) for h in H)
    vy = y0.val()
    d_hole = (hole_tot - k0_tot).val() - vy
    d_exp = (y0 + k0_tot).val() - vy
    d_rest = (out_tot + parts[4] + parts[2] + y0 + y0).val() - vy
    return vy, d_hole, d_exp, d_rest


if __name__ == "__main__":
    t0_ = time.time()
    g = grid_windows()
    print(f"(1) windows: K=1 closed form, K=2 vanishes, K=4 product of sum-chords [{g} grid points] [{time.time() - t0_:.0f} s]")
    Cs = {32: Cyc(32), 64: Cyc(64), 128: Cyc(128)}
    rnd = random.Random(20261011)

    def admissible(n, N):
        while True:
            ks = rnd.sample(range(1, 2 * n, 4), N)
            if len({k % n for k in ks}) == N:
                return ks
    for n, N in ((32, 7), (64, 7), (64, 9)):
        assert subset_expansion_exact(Cs[n], admissible(n, N))
    print(f"(1) subset expansion m_j = sum_4 + (5 - N) sum_3 + c_N sum_1: exact (N = 7, 9) [{time.time() - t0_:.0f} s]")
    for n in (32, 64, 128):
        for _ in range(3):
            five_point(Cs[n], admissible(n, 5))
    print(f"(2) G_5 = -2i prod(x_a + x_b) X^-4 N_a(zeta_(n/2)) and the hole-sum form: exact at 32, 64, 128; v(N_a) = 20 [{time.time() - t0_:.0f} s]")
    carry_identity_and_orders()
    print(f"(3) carry identity and ord_(s=1) N_a = 5 in F_2[s] on 400 random a [{time.time() - t0_:.0f} s]")
    for n, N in ((32, 5), (32, 7), (64, 5), (64, 7), (64, 9)):
        assert poly_form(Cs[n], admissible(n, N))
    print(f"(4) G_N = ((-i)^N/2) X^-2 Phi_a(zeta_(n/2)): exact for N = 5, 7, 9 [{time.time() - t0_:.0f} s]")
    a7 = [0, 3, 5, 6, 9, 12, 14]
    assert Phi3_turns(a7) == Phi3(a7)
    # [m]_(t^0) = 4 (alpha_1 alpha_-1 - 1) in the 3/2-normalisation: 3/2 * 16/4 (uv - 1) = 6 (uv - 1)
    lhs = t0(hole_window3(a7))
    al = defaultdict(int)
    for x in a7:
        for y in a7:
            al[x - y] += 6
    al[0] -= 6
    assert lhs == {k: v for k, v in al.items() if v}
    print(f"(5) turn expansion over subsets reproduces Phi_a (N = 7); its S = empty window is 4 (alpha_1 alpha_-1 - 1) [{time.time() - t0_:.0f} s]")
    rows = [[17, 77, 1, 105, 61, 33, 69], [17, 21, 97, 73, 5, 37, 117], [5, 105, 109, 33, 61, 77, 93], [113, 121, 117, 17, 45, 13, 5]]
    for ks in rows:
        vy, dh, de, dr = committee_checks(64, ks)
        assert dh >= 64 + 56 and de >= 64 + 24 and dr >= 64 + 24, (ks, dh, de, dr)
        print(f"    {ks}: v(y0) = {vy}; hole parts = kappa_0 expansion to +{dh}; y0 = -expansion to +{de}; rest = -2 y0 to +{dr}")
    print(f"(6) committees: exact split and residue formula; measured depths above [{time.time() - t0_:.0f} s]")
    print("The prize is not proved.")
