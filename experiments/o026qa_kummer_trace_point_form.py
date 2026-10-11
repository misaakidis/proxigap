"""o026qa -- the certificate as a cyclic quartic Kummer trace (four holes) and, dually, as a sum over the N points with Cauchy weights
(note KUMMER_TRACE_POINT_FORM_20261011.md).

Conventions of o026gi: x_j = zeta^k_j, zeta = zeta_2n, N odd, q = Pell coordinates of the cosine alphabet eta = x + 1/x, q~2 = q2 + (N - 1) q1,
p = the same for the sine alphabet i xi = eta(i x), G = q~2 p1 + p~2 q1 (= Cyc.G).  h_a = zeta_8^a, s = sqrt2 = zeta_8 + zeta_8^-1, X = prod x_j,
Pi = prod (x_j^4 + 1), P_m = sum x_j^m.  The four holes are the roots of z^4 = -1.

Claims.
  (1) [P] Hole form.  With T_h = prod_j (x_j - h)/(x_j + h) (a product of Cayley transforms) and the window
          m = (s + e1)(s e~2' - e~3') + (s e~2 + e~3)(s - e1'),   e~2 = e2 + N - 1, e~3 = e3 + (N - 1) e1, primes = sine alphabet,
      exactly   8 G = -(-i)^N X^-2 Pi * sum_{r=0..3} m(i^r X) T_(zeta_8)(i^r X),
      and (i^r X) runs over the four holes: T_(zeta_8)(i^r X) = T_(zeta_8^(1 - 2r))(X).  For chiral X the map X -> iX is the Galois
      automorphism sigma = sigma_(1+n/2), which generates Gal(Q(zeta_2n)/Q(zeta_(n/2))) (cyclic of order 4, Kummer: zeta^4 = zeta_(n/2)), so
      the bracket is Tr_(K/k)(m T_(zeta_8)) and G = 0 iff the zeta^0 Kummer component of m T_(zeta_8) vanishes.  Exact at n = 32 (N = 5, 7) and 64 (N = 5, 7, 9).
  (2) [P] The window depends only on P_(+-1), P_(+-3), with rational coefficients in the hole frame:
          m = (2/3) [ (v + 1)(u^3 - U) + (u + 1)(v^3 - V) + 3 (u v - 1)(u + v + 2) ],
          u = P_1/h, v = h P_-1, U = P_3/h^3, V = h^3 P_-3, h = zeta_8.
      Proved as a polynomial identity in (P_1, P_-1, P_3, P_-3, P_2 + P_-2, N) over Q(i, sqrt2) by exact evaluation on a grid larger than
      the degree in every variable (m has degree <= 4 in the P's and <= 1 in P_2 + P_-2 and in N).  In particular m is blind to antipodal pairs.
  (3) [P] Hole-blind trace: sum_r m(i^r X) = 16 (P_1 P_-1 - 1)  (grid identity; sigma: P_1 -> i P_1, P_-1 -> -i P_-1, P_3 -> -i P_3, P_-3 -> i P_-3).
  (4) [P] Antipodal factorisation (section 116) from (1)-(2): a pair {x, -x} leaves m and T_h unchanged (odd power sums cancel,
      Cayley(x) Cayley(-x) = 1), so G(X + {x, -x}) = -(x^2 + x^-2)^2 G(X).  Exact on sampled configurations.
  (5) [P] Point form.  Residues of m(tX) T(tX) * 2(t^4 + 1)/(t (t^4 - 1)) on P^1: the boundary residues at 0 and infinity cancel by the
      symmetry t -> 1/t, so
          G = -((-i)^N / 2) X^-2 sum_j (x_j^4 - 1) prod_(l != j) (x_l^4 + 1) * C_j * m_j,   C_j = prod_(l != j) (x_l + x_j)/(x_l - x_j),
      m_j = m(-P_1/x_j, -x_j P_-1, -P_3/x_j^3, -x_j^3 P_-3) (the hole has disappeared).  Exact at n = 32 (N = 5, 7) and 64 (N = 5, 7, 9).
  (6) [P] The point window in relative power sums a = sum_(l != j) x_l/x_j, b = sum x_j/x_l, A = sum (x_l/x_j)^3, B = sum (x_j/x_l)^3:
          m_j = (2/3) [ (a^2 + b^2)(a b - 3) - (b A + a B) ]   (grid identity).
  (7) [P] Fold-butterfly form of the Cauchy weight: with F = prod (z - x_l) = E - O split by the parity of e_k (O = sum_(k odd) e_k z^(N-k), an even
      polynomial), C_j = O(x_j) / (x_j F'(x_j)).  2-adically every weight (x_j^4 - 1) prod (x_l^4 + 1) C_j has depth exactly 4N on admissible chiral
      configurations, and omega_j = C_j (x_j^4 - 1)/(x_j^4 + 1) = 1 mod pi^(n - max(4, nu_j)), nu_j the largest chord of x_j.  Exact checks.
Runtime: about 6 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time
from fractions import Fraction
from functools import reduce

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

# ---------------------------------------------------------------- Q(i, sqrt2), elements (p, q, r, t) = p + q i + r s + t i s
F0 = Fraction(0)


class Q2:
    __slots__ = ("c",)

    def __init__(self, p=0, q=0, r=0, t=0):
        self.c = (Fraction(p), Fraction(q), Fraction(r), Fraction(t))

    def __add__(self, o):
        o = lift(o)
        return Q2(*[x + y for x, y in zip(self.c, o.c)])

    __radd__ = __add__

    def __neg__(self):
        return Q2(*[-x for x in self.c])

    def __sub__(self, o):
        return self + (-lift(o))

    def __rsub__(self, o):
        return lift(o) - self

    def __mul__(self, o):
        o = lift(o)
        a, b, c, d = self.c
        e, f, g, h = o.c
        # basis 1, i, s, is with i^2 = -1, s^2 = 2
        return Q2(a * e - b * f + 2 * c * g - 2 * d * h,
                  a * f + b * e + 2 * c * h + 2 * d * g,
                  a * g + c * e - b * h - d * f,
                  a * h + d * e + b * g + c * f)

    __rmul__ = __mul__

    def __pow__(self, k):
        r = Q2(1)
        for _ in range(k):
            r = r * self
        return r

    def __eq__(self, o):
        return self.c == lift(o).c


def lift(o):
    return o if isinstance(o, Q2) else Q2(o)


I_, S_ = Q2(0, 1), Q2(0, 0, 1)
H = Q2(0, 0, Fraction(1, 2), Fraction(1, 2))       # zeta_8 = (1 + i)/sqrt2 = (s + i s)/2
HI = Q2(0, 0, Fraction(1, 2), Fraction(-1, 2))     # zeta_8^-1
assert H * HI == Q2(1) and H ** 4 == Q2(-1)


def window(P1, Pm1, P3, Pm3, W, N):
    """m from the definition, with power sums of eta and of i xi written through P_(+-1), P_(+-3), W = P_2 + P_-2."""
    def esym(p1, p2, p3):
        return p1, (p1 * p1 - p2) * Fraction(1, 2), (p1 ** 3 - 3 * p1 * p2 + 2 * p3) * Fraction(1, 6)
    E = esym(P1 + Pm1, W + 2 * N, P3 + Pm3 + 3 * (P1 + Pm1))
    Ep = esym(I_ * (P1 - Pm1), -(W - 2 * N), -I_ * (P3 - Pm3 - 3 * (P1 - Pm1)))

    def ab(e):
        e1, e2, e3 = e
        t2, t3 = e2 + (N - 1), e3 + (N - 1) * e1
        return S_ + e1, S_ - e1, S_ * t2 + t3, S_ * t2 - t3
    ap, am, bp, bm = ab(E)
    app, amp, bpp, bmp = ab(Ep)
    return ap * bmp + bp * amp


def window_hole(P1, Pm1, P3, Pm3):
    u, v, U, V = P1 * HI, H * Pm1, P3 * HI ** 3, H ** 3 * Pm3
    return Fraction(2, 3) * ((v + 1) * (u ** 3 - U) + (u + 1) * (v ** 3 - V) + 3 * (u * v - 1) * (u + v + 2))


def grid_identities():
    vals = [Q2(0), Q2(1), Q2(-2), Q2(3, 1), Q2(-1, 2, 1, 0)]      # 5 > degree 4 in each P
    n_ok = 0
    for P1, Pm1, P3, Pm3 in itertools.product(vals, repeat=4):
        mh = window_hole(P1, Pm1, P3, Pm3)
        for W in (Q2(0), Q2(5, -1)):                            # 2 > degree 1
            for N in (1, 7):                                    # 2 > degree 1
                assert window(P1, Pm1, P3, Pm3, W, N) == mh
        tr = (window_hole(P1, Pm1, P3, Pm3) + window_hole(I_ * P1, -I_ * Pm1, -I_ * P3, I_ * Pm3)
              + window_hole(-P1, -Pm1, -P3, -Pm3) + window_hole(-I_ * P1, I_ * Pm1, I_ * P3, -I_ * Pm3))
        assert tr == 16 * (P1 * Pm1 - 1)
        n_ok += 1
    # claim 6: (2/3)[(a^2 + b^2)(ab - 3) - (bA + aB)] = m(-1 - a, -1 - b, -1 - A, -1 - B) in hole-free form
    vals = [Fraction(x) for x in (0, 1, -2, 3, 5)]
    for a, b, A, B in itertools.product(vals, repeat=4):
        u, v, U, V = -1 - a, -1 - b, -1 - A, -1 - B
        lhs = Fraction(2, 3) * ((v + 1) * (u ** 3 - U) + (u + 1) * (v ** 3 - V) + 3 * (u * v - 1) * (u + v + 2))
        assert lhs == Fraction(2, 3) * ((a * a + b * b) * (a * b - 3) - (b * A + a * B))
    return n_ok


# ---------------------------------------------------------------- exact checks in Z[zeta_2n]
def tools(C):
    one = C.mono(0)
    mul = lambda *fs: reduce(C.mul, fs, one)
    return one, mul


def m3_cyc(C, u, v, U, V):
    """3m/2 in Z[zeta]."""
    one, mul = tools(C)
    t1 = mul(C.add(v, one), C.sub(mul(u, u, u), U))
    t2 = mul(C.add(u, one), C.sub(mul(v, v, v), V))
    t3 = C.scal(3, mul(C.sub(mul(u, v), one), C.add(C.add(u, v), C.scal(2, one))))
    return C.add(C.add(t1, t2), t3)


def psum(C, ks, e):
    return reduce(C.add, [C.mono(e * k) for k in ks])


def hole_form_holds(C, ks):
    """claim 1: 8G = -(-i)^N X^-2 Pi sum_r m(i^r X) T(i^r X), denominators cleared: T_h = D_h / D_-h."""
    n, N = C.n, len(ks)
    one, mul = tools(C)
    D = {a: mul(*[C.sub(C.mono(k), C.mono(a * n // 4)) for k in ks]) for a in range(8)}
    tot = [0] * n
    for r in range(4):
        rot = r * n // 2                                     # i^r X
        ksr = [k + rot for k in ks]
        P = [psum(C, ksr, e) for e in (1, -1, 3, -3)]
        u, v = C.mul(P[0], C.mono(-n // 4)), C.mul(C.mono(n // 4), P[1])
        U, V = C.mul(P[2], C.mono(-3 * n // 4)), C.mul(C.mono(3 * n // 4), P[3])
        m3 = m3_cyc(C, u, v, U, V)                          # 3m/2 at i^r X, frame zeta_8
        a = (1 - 2 * r) % 8                                 # T_zeta8(i^r X) = T_(zeta_8^a)(X)
        # Pi * T_a = D_a^2 * prod of the two holes other than +-h_a
        others = [b for b in (1, 3, 5, 7) if b not in (a, (a + 4) % 8)]
        tot = C.add(tot, mul(m3, D[a], D[a], D[others[0]], D[others[1]]))
    kappa = C.scal(-1, C.mul(C.mono(-(n // 2) * N), C.mono(-2 * sum(ks))))
    return C.scal(12, C.G(ks)) == C.mul(kappa, tot)          # 8G * 3/2


def point_form_holds(C, ks):
    """claim 5 with claim 6's m_j and claim 7's weight form, denominators cleared by the Vandermonde."""
    n, N = C.n, len(ks)
    one, mul = tools(C)
    tot = [0] * n
    for j, kj in enumerate(ks):
        rel = [k - kj for i, k in enumerate(ks) if i != j]
        a, b = psum(C, rel, 1), psum(C, rel, -1)
        A, B = psum(C, rel, 3), psum(C, rel, -3)
        # 3 m_j / 2 = (a^2 + b^2)(ab - 3) - (bA + aB)
        m3 = C.sub(mul(C.add(mul(a, a), mul(b, b)), C.sub(mul(a, b), C.scal(3, one))), C.add(mul(b, A), mul(a, B)))
        # cross-check against m(-P1/x_j, ...)
        P = [psum(C, ks, e) for e in (1, -1, 3, -3)]
        u, v = C.scal(-1, C.mul(P[0], C.mono(-kj))), C.scal(-1, C.mul(P[1], C.mono(kj)))
        U, V = C.scal(-1, C.mul(P[2], C.mono(-3 * kj))), C.scal(-1, C.mul(P[3], C.mono(3 * kj)))
        assert m3 == m3_cyc(C, u, v, U, V)
        term = mul(C.sub(C.mono(4 * kj), one), m3)
        for l, kl in enumerate(ks):
            if l != j:
                term = mul(term, C.add(C.mono(4 * kl), one), C.add(C.mono(kl), C.mono(kj)))
        for p_, q_ in itertools.combinations(range(N), 2):
            if j not in (p_, q_):
                term = C.mul(term, C.sub(C.mono(ks[p_]), C.mono(ks[q_])))
        tot = C.add(tot, C.scal((-1) ** (N - 1 - j), term))
    Vd = mul(*[C.sub(C.mono(ks[p_]), C.mono(ks[q_])) for p_, q_ in itertools.combinations(range(N), 2)])
    lhs = C.scal(3, C.mul(C.G(ks), Vd))
    rhs = C.scal(-1, mul(C.mono(-(n // 2) * N), C.mono(-2 * sum(ks)), tot))
    return lhs == rhs


def weight_checks(C, ks):
    """claim 7: C_j = O(x_j)/(x_j F'(x_j)); v(weight) = 4N; omega_j = 1 mod pi^(n - max(4, nu_j))."""
    n, N = C.n, len(ks)
    one, mul = tools(C)
    X = [C.mono(k) for k in ks]
    e = [one] + [[0] * n for _ in range(N)]
    for x in X:
        for r in range(N, 0, -1):
            e[r] = C.add(e[r], C.mul(x, e[r - 1]))
    for j, kj in enumerate(ks):
        xj = X[j]
        O = [0] * n
        for k in range(1, N + 1, 2):
            O = C.add(O, C.mul(e[k], C.mono((N - k) * kj)))
        num = mul(*[C.add(X[l], xj) for l in range(N) if l != j])
        assert C.mul(num, xj) == O                                      # prod_(l != j)(x_l + x_j) = O(x_j)/x_j
        den = mul(*[C.sub(X[l], xj) for l in range(N) if l != j])
        nu = max(1 << ((abs(ks[l] - kj) & -abs(ks[l] - kj)).bit_length() - 1) for l in range(N) if l != j)
        assert C.val(num) == C.val(den)                                 # Cauchy weight is a unit
        w = mul(C.sub(C.mono(4 * kj), one), *[C.add(C.mono(4 * kl), one) for l, kl in enumerate(ks) if l != j])
        assert C.val(w) == 4 * N
        # omega_j - 1 = [num (x^4 - 1) - den (x^4 + 1)] / [den (x^4 + 1)]
        diff = C.sub(C.mul(num, C.sub(C.mono(4 * kj), one)), C.mul(den, C.add(C.mono(4 * kj), one)))
        assert C.val(diff) - C.val(den) - 4 >= n - max(4, nu), (ks, j, C.val(diff) - C.val(den) - 4, nu)
    return True


def admissible(ks, n):
    return len({k % n for k in ks}) == len(ks)


if __name__ == "__main__":
    t0 = time.time()
    g = grid_identities()
    print(f"(2),(3),(6) grid identities over Q(i, sqrt2): window = hole-normalised form, N- and P_2-blind; hole-blind trace "
          f"16(P_1 P_-1 - 1); point window [{g} grid points] [{time.time() - t0:.0f} s]")
    random.seed(20261011)
    cases = []
    for n in (32, 64):
        for N in ((5, 7) if n == 32 else (5, 7, 9)):    # level 32 has only 8 chiral classes
            for _ in range(2):
                while True:
                    ks = random.sample(range(1, 2 * n, 4), N)
                    if admissible(ks, n):
                        break
                cases.append((n, ks))
    cases.append((64, [1, 13, 41, 57, 85, 101, 117]))
    cases.append((64, [1, 33, 17, 49, 5, 9, 21]))           # two quarter-turn pairs
    Cs = {32: Cyc(32), 64: Cyc(64)}
    for n, ks in cases:
        assert hole_form_holds(Cs[n], ks), (n, ks)
    print(f"(1) hole form 8G = -(-i)^N X^-2 Pi Tr(m T): exact on {len(cases)} configurations [{time.time() - t0:.0f} s]")
    # (4) antipodal pair: G(X + {x, -x}) = -(x^2 + x^-2)^2 G(X)
    for n, ks in cases[:6]:
        C = Cs[n]
        x = next(k for k in range(1, 2 * n, 4) if all((k - kk) % n for kk in ks))
        big = ks + [x, x + n]
        fac = C.scal(-1, C.mul(C.add(C.mono(2 * x), C.mono(-2 * x)), C.add(C.mono(2 * x), C.mono(-2 * x))))
        assert C.G(big) == C.mul(fac, C.G(ks))
    print(f"(4) antipodal factorisation re-derived: exact on 6 configurations [{time.time() - t0:.0f} s]")
    for n, ks in cases:
        assert point_form_holds(Cs[n], ks), (n, ks)
    print(f"(5),(6) point form with Cauchy weights and the point window: exact on {len(cases)} configurations [{time.time() - t0:.0f} s]")
    for n, ks in cases:
        weight_checks(Cs[n], ks)
    print(f"(7) C_j = O(x_j)/(x_j F'(x_j)), weights of depth exactly 4N, omega_j = 1 mod pi^(n - max(4, nu_j)) [{time.time() - t0:.0f} s]")
    print("The prize is not proved.")
