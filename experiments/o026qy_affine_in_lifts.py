"""o026qy -- the Pascal lift law: a lift of the points A at level n is the one-parameter family x_A -> x_A (1 + u) with u = (1 + T)^n - 1, so
the lifted series is the Taylor series of the plain one along the Euler field of A, g^A = sum_m u^m D_A^(m) g, with D_A^(m) the m-th Hasse
derivative (coefficientwise the binomial C(e_A, m) of the monomial's A-exponent sum); modulo 4, u^m = T^(mn) + 2m T^(mn - n/2), so

        g^A = sum_m (T^(mn) + 2m T^(mn - n/2)) D_A^(m) g   (mod 4),        g^A = sum_m T^(mn) D_A^(m) g   (mod 2),

and by Lucas the mod-2 skeleton of the lifted configuration reads the binary digits of the A-exponent sums of the wound counts, digit m
shifted by m turns (framework section 218).  Below T^(2n) the dependence on the lift bits is affine with increment u E_A, E_A the Euler
derivative; on the window of the accidents (above 2n) the second and third derivatives enter.

Claims.
  (1) [P] the formulas above.  [T] on the orbit (1, 5, 9, 17, 33, 37, 49) at 64, with jets of order 3 along the Euler field: the mod-4 identity
          holds on all 256 = 4n coefficients for every single lift, every double lift and every triple lift (63 patterns); below T^(2n)
          the first derivative alone suffices (affine in the bits, no cross terms).
  (2) [T] the parity halves of section 217 are the Euler derivative: for every single lift, v(G_o) = n + v(E_a) in the normalisation of Cyc.G
          (G = 2 i^N Psi): the odd half is the Euler derivative exactly to leading order, the second Hasse term being two turns down.
          Values v(E_a) - n: 36 on the active singles 1, 17, 33, 49 (j0 - 2n), 68 on 5, 37 (j0 - 3n/2), 116 on 9 (j0 - 3n/4).
  (3) [T] the lifted skeleton: j0 of the lifted vector is the order of sum_m T^(mn) D^(m) g-bar, i.e. 212, 228, 196, 196 for the singles
          1, 17, 33, 49 and 164 for 5, 37, 9.  The first-derivative term alone (the affine law) already gives 212, 220, 196, 196: it
          separates the loss class (carry-free order above the depth, singles 1 and 17) from the accident class (196, singles 33 and 49);
          the second Hasse derivative, two turns down, only moves the lift of 17 from 220 to 228.
Runtime: about 5 min.
Correction (same day): the jets are taken along x_a -> x_a (1 + eps), the multiplicative family of the lift, so that D^(m) is
coefficientwise C(e_A, m); an earlier version expanded along x_a (1 + eps)^(k_a), a reparametrisation that agrees to first order
modulo 2 but not beyond; all claims re-verified with the corrected family.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026nl_one_power_series import Ser, series  # noqa: E402

ORDER = 4  # jets modulo eps^4


class Jet:
    def __init__(self, M):
        self.S = Ser(M)
        self.M = M

    def const(self, a):
        return [a] + [[0] * self.M for _ in range(ORDER - 1)]

    def add(self, p, q):
        return [self.S.add(x, y) for x, y in zip(p, q)]

    def sub(self, p, q):
        return [self.S.sub(x, y) for x, y in zip(p, q)]

    def scal(self, c, p):
        return [self.S.scal(c, x) for x in p]

    def mul(self, p, q):
        r = [[0] * self.M for _ in range(ORDER)]
        for i in range(ORDER):
            for j in range(ORDER - i):
                if any(p[i]) and any(q[j]):
                    r[i + j] = self.S.add(r[i + j], self.S.mul(p[i], q[j]))
        return r


def pell_jet(J, alph, sign):
    one, z = J.const([1] + [0] * (J.M - 1)), J.const([0] * J.M)
    a, b, e = z, one, [one, z, z, z]
    for v in alph:
        a, b = J.sub(b, J.mul(v, a)), J.sub(J.scal(2 * sign, a), J.mul(v, b))
        for r in (3, 2, 1):
            e[r] = J.add(e[r], J.mul(v, e[r - 1]))
    return J.add(J.mul(e[1], a), b), J.add(J.mul(e[3], a), J.mul(e[2], b))


def binom_series(S, k, d):
    """coefficient of eps^d in (1 + eps)^k as a scalar: C(k, d) (k may be negative)."""
    from math import comb
    if k >= 0:
        return comb(k, d)
    return (-1) ** d * comb(-k + d - 1, d)


def jets(ks, A, M):
    """[g, D^(1) g, D^(2) g, D^(3) g] along the Euler field of A: x_a -> x_a (1 + eps) for a in A, so the jet of x_a is (x_a, x_a, 0, 0)
    and of x_a^(-1) is x_a^(-1) (1, -1, 1, -1); coefficientwise D^(m) multiplies a monomial by C(e_A, m)."""
    J = Jet(M)
    S = J.S
    N = len(ks)
    eta, y = [], []
    for i, k in enumerate(ks):
        xp, xm = S.mono(k), S.mono(-k)
        if i in A:
            xpj = [S.scal(binom_series(S, 1, d), xp) for d in range(ORDER)]
            xmj = [S.scal(binom_series(S, -1, d), xm) for d in range(ORDER)]
        else:
            xpj, xmj = J.const(xp), J.const(xm)
        eta.append(J.add(xpj, xmj))
        y.append(J.sub(xpj, xmj))
    q1, q2 = pell_jet(J, eta, 1)
    m1, m2 = pell_jet(J, y, -1)
    W = J.sub(J.mul(J.add(q2, J.scal(N - 1, q1)), m1), J.mul(q1, J.sub(m2, J.scal(N - 1, m1))))
    assert all(c % 2 == 0 for part in W for c in part)
    return [[c // 2 for c in part] for part in W]


def predicted(D, n, M, mod):
    out = [0] * M
    for m in range(ORDER):
        for j in range(M):
            if j >= m * n:
                out[j] += D[m][j - m * n]
            if mod == 4 and m and j >= m * n - n // 2:
                out[j] += 2 * m * D[m][j - (m * n - n // 2)]
    return out


def claim_1_3(n=64, M=300):
    base = [1, 5, 9, 17, 33, 37, 49]
    checked, j0s, j0first = 0, {}, {}
    for size in (1, 2, 3):
        for A in itertools.combinations(range(7), size):
            D = jets(base, set(A), M)
            ks = [k + n * (1 if i in A else 0) for i, k in enumerate(base)]
            gl = series(ks, M)
            p4 = predicted(D, n, M, 4)
            assert all((gl[j] - p4[j]) % 4 == 0 for j in range(4 * n)), A
            aff = [D[0][j] + (D[1][j - n] if j >= n else 0) + 2 * (D[1][j - n // 2] if j >= n // 2 else 0) for j in range(2 * n)]
            assert all((gl[j] - aff[j]) % 4 == 0 for j in range(2 * n)), A
            checked += 1
            if size == 1:
                p2 = predicted(D, n, M, 2)
                j0s[base[A[0]]] = next(j for j, x in enumerate(p2) if x & 1)
                assert j0s[base[A[0]]] == next(j for j, x in enumerate(gl) if x & 1)
                j0first[base[A[0]]] = next(j for j, x in enumerate(aff + [D[0][j] + D[1][j - n] for j in range(2 * n, M)]) if x & 1)
    assert j0s == {1: 212, 17: 228, 33: 196, 49: 196, 5: 164, 37: 164, 9: 164}, j0s
    assert j0first == {1: 212, 17: 220, 33: 196, 49: 196, 5: 164, 37: 164, 9: 164}, j0first
    return checked, j0s


def eval_series(C, c, n):
    pi = C.sub(C.mono(1), C.mono(0))
    acc, p = [0] * n, C.mono(0)
    for j, cj in enumerate(c):
        if j > 4 * n:
            break
        if cj:
            acc = C.add(acc, C.scal(cj, p))
        p = C.mul(p, pi)
    return acc


def claim_2(n=64, M=300):
    C = Cyc(n)
    base = [1, 5, 9, 17, 33, 37, 49]
    G0 = C.G(base)
    out = {}
    for a in range(7):
        ks = [k + n * (1 if i == a else 0) for i, k in enumerate(base)]
        GA = C.G(ks)
        Go = [x // 2 for x in C.sub(G0, GA)]
        E = jets(base, {a}, M)[1]
        vE = C.val(eval_series(C, E, n))
        assert C.val(Go) == n + vE, (a, C.val(Go), vE)
        out[base[a]] = vE - n
    assert out == {1: 36, 17: 36, 33: 36, 49: 36, 5: 68, 37: 68, 9: 116}, out
    return out


if __name__ == "__main__":
    t0 = time.time()
    checked, j0s = claim_1_3()
    print(f"(1)(3) Pascal lift law mod 4 on 4n coefficients for {checked} lift patterns; lifted j0 from the jets: {j0s}")
    print("(2) odd half = Euler derivative: v(E_a) - n =", claim_2())
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
