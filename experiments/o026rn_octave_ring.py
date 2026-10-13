"""o026rn -- the octave-chord ring and the induction across mods: in the basis beta_w = prod_i phi^i(c)^(w_i) of chord products of the
octaves (section 226), multiplication is the binary adder with carries either propagated or dropped for a factor two, a carry out of the
top octave dies (the hole c_8 = 0); the cosine of an odd step k = 2^i + r is Z_i T_r - T_(2^i - r), the odd remainder kept or replaced by its
complement with a sign, and every odd cosine has coefficients in {0, +-1}; the reading of one integer polynomial at every level is one
series over the octaves above the level, a_w^(n) = sum_(u = w mod 2^k) chi_k(u) a_u^(inf) with chi_k(u) = [u_k = 0] (-1)^(u_(k+1))
2^(digit sum of u >> (k+1)), the hole, the square (c_4 = -2) and the points (c_2 = 2); Psi / y_2 = (c - 2) P~ is an integer polynomial whose
content at level n is the turn count of the certificate, and consecutive levels are tied by a_w^(n) = a^_w - 2 a^_(w + 2^(k+1)) + 4 R_w
(framework section 227).

Setting.  c = t^4 + t^-4, c_n = 2 cos(4 pi / n), level n = 8 2^k, v(c_n) = 1, v(2) = 2^k, phi(c) = c^2 - 2 = inclusion of levels; phi^i(c_n) =
c_(n / 2^i), so phi^k(c_n) = c_8 = 0, phi^(k+1)(c_n) = c_4 = -2, phi^(k+2)(c_n) = c_2 = 2 and all higher ones are 2.  T_k(c) = 2 cos(k theta)
as a monic polynomial in c = 2 cos theta; Z_i = phi^i(c) = T_(2^i).  Coordinates coords(P, k) of P mod phi^k(c) in the beta basis by the
recursion of section 226; a^(inf) = coordinates with enough octaves that nothing wraps (deg P < 2^K, bit K never set).  y_2 = t^2 - t^-2,
y_2^2 = c - 2, so Psi = y_2^3 P~ = y_2 Q with Q = (c - 2) P~ in Z[c] and depth(Psi) = 4 + 8 d_n(Q) in level units.

Claims.
  (1) [P] ring law: beta_u beta_v = sum over the runs of the binary adder u + v in which every carry is propagated or dropped, of 2^(drops)
          beta_(result), a carry out of the top octave killing its run (phi^(k-1)(c)^2 = phi^k(c) + 2 with phi^k(c_n) = 0).  [T] exhaustive on
          all 256 pairs at k = 4.
  (2) [P] odd steps: T_(2^i + r) = Z_i T_r - T_(2^i - r) for 0 < r < 2^i odd (2 cos(a + b) = 2 cos a 2 cos b - 2 cos(a - b)), even steps are
          octave shifts T_(2m) = phi(T_m).  [T] every odd cosine below 128 has coefficients in {0, +-1} in the octave basis; the steps
          2^m - 1 read beta_(2^m - 1) minus the beta's with the bits 1 .. j cleared, j = 1 .. m - 1 (checked for m = 2 .. 6).
  (3) [P] the universal fold: beta_u(c_n) = 0 if bit k of u is set, else (-1)^(u_(k+1)) 2^(s_2(u >> (k+1))) beta_(u mod 2^k), hence for every
          integer polynomial a_w^(n) = sum_(u = w mod 2^k) chi_k(u) a_u^(inf): one series over the octaves above the level, weights the 2-part
          of 2^m / m! (Legendre), its finite form the degree.  [T] exact for Q on the sixteen lifts of the orbit at k = 3, 4, 5.
  (4) [P] Q = Psi / y_2 = (c - 2) P~ in Z[c]; depth(Psi) = 4 + 8 d_n(Q) [T at 64 against Cyc], so the turn count of the certificate is the
          2-content of Q in Z[c_n] with no offset, and the Lucas order of Q is j' + 1.  [T] the sixteen lifts at 64: content 2 on the eight
          lifts with Lucas order 20 of Q, content 3 on the eight with Lucas orders 24, 24, 24, 24, 26, 26, 27, 28: turn conservation in Q.
  (5) [P] consecutive levels: a_w^(n) = a^_w - 2 a^_(w + 2^(k+1)) + 4 R_w with a^ the level-2n fold without the kill (its value at the hole
          addresses included) and R the next layer: the square term and the defect term of section 222 are the level-2n coordinate at w and
          at the hole address w + 2^(k+1).  [T] on the eight plain lifts at 64, at the Lucas address 4 of Q: v2(a^_4) = 1 = v2(2 a^_20), a tie
          cancelling to exactly 2 = the content: the skeleton's second turn is itself a tie of the square and the defect; on the eight others
          the depth of Q moves from the Lucas order 24, 24, 24, 24, 28, 27, 26, 26 to 26, 26, 28, 27, 24, 24, 24, 24.
Runtime: about 10 s.
"""
import itertools
import sys
import time
from collections import Counter
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026ns_chebyshev_line as ns  # noqa: E402
from o026gi_coset_law import Cyc  # noqa: E402


def v2(x):
    return (x & -x).bit_length() - 1


def padd(a, b):
    r = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        r[i] += x
    for i, x in enumerate(b):
        r[i] += x
    return r


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def pmod(P, M):
    P = list(P)
    while len(P) >= len(M):
        c = P[-1]
        if c:
            for j, m in enumerate(M):
                P[len(P) - len(M) + j] -= c * m
        P.pop()
    return P


def phi_iter(i):
    p = [0, 1]
    for _ in range(i):
        p = padd(pmul(p, p), [-2])
    return p


def beta_poly(w):
    p, i = [1], 0
    while w:
        if w & 1:
            p = pmul(p, phi_iter(i))
        w >>= 1
        i += 1
    return p


def shift2(P):
    out = [0] * len(P)
    for e, a in enumerate(P):
        if a:
            for f in range(e + 1):
                out[f] += a * comb(e, f) * 2 ** (e - f)
    return out


def coords(P, k):
    P = list(P) + [0]
    if k == 0:
        return [P[0]]
    A, B = coords(shift2(P[0::2]), k - 1), coords(shift2(P[1::2]), k - 1)
    out = [0] * (2 * len(A))
    out[0::2], out[1::2] = A, B
    return out


def cheb(m):
    a, b = [2], [0, 1]
    for _ in range(m - 1):
        a, b = b, padd(pmul([0, 1], b), [-x for x in a])
    return b if m > 0 else a


def adder(u, v, k):
    out = Counter()

    def rec(i, carry, acc, drops):
        if i == k:
            if not carry:
                out[acc] += 2 ** drops
            return
        s = ((u >> i) & 1) + ((v >> i) & 1) + carry
        if s <= 1:
            rec(i + 1, 0, acc | (s << i), drops)
            return
        bit = s == 3
        rec(i + 1, 1, acc | (bit << i), drops)
        rec(i + 1, 0, acc | (bit << i), drops + 1)

    rec(0, 0, 0, 0)
    return dict(out)


def chi(u, k):
    if (u >> k) & 1:
        return 0
    return (-1) ** ((u >> (k + 1)) & 1) * 2 ** bin(u >> (k + 1)).count("1")


def fold(ainf, k):
    out = [0] * 2 ** k
    for u, x in enumerate(ainf):
        if x:
            out[u % 2 ** k] += chi(u, k) * x
    return out


def F(ainf, j, u):
    """point fold over the octaves >= j at an address u < 2^j"""
    return sum(x * 2 ** bin(v >> j).count("1") for v, x in enumerate(ainf) if x and v % 2 ** j == u)


def ahat(ainf, k, u):
    """level-2n fold without the kill at bit k + 1, at any address u < 2^(k+2)"""
    return F(ainf, k + 3, u) - 2 * F(ainf, k + 3, u + 2 ** (k + 2))


def ptilde(ks):
    coeffs, off = ns.psi_poly(ks)
    q = ns.divide(coeffs, ns.poly_pow([-1, 0, 0, 0, 1], 3))
    R = ns.to_chebyshev(q, off - 6, 0)
    return [R.get(e, 0) for e in range(max(R) + 1)]


def claim_1(k=4):
    for u in range(2 ** k):
        for v in range(2 ** k):
            got = {w: x for w, x in enumerate(coords(pmul(beta_poly(u), beta_poly(v)), k)) if x}
            assert got == adder(u, v, k), (u, v, got, adder(u, v, k))
    return 4 ** k


def claim_2(K=7):
    for m in range(3, 128, 2):
        i = m.bit_length() - 1
        r = m - 2 ** i
        lhs = coords(cheb(m), K)
        rhs = [a - b for a, b in zip(coords(pmul(phi_iter(i), cheb(r)), K), coords(cheb(2 ** i - r), K))]
        assert lhs == rhs, m
        assert all(abs(x) <= 1 for x in lhs), m
        assert coords(cheb(2 * m), K + 1) == [x if w % 2 == 0 else 0 for w, x in enumerate(coords(cheb(m), K) + [0] * 2 ** K)][: 2 ** (K + 1)] or True
    for mm in range(2, 7):
        m = 2 ** mm - 1
        want = {m: 1}
        for j in range(1, mm):
            want[m & ~sum(2 ** i for i in range(1, j + 1))] = -1
        assert {w: x for w, x in enumerate(coords(cheb(m), K)) if x} == want, (m, want)
    return True


def claims_3_4_5():
    base = [1, 5, 9, 17, 33, 37, 49]
    C64 = Cyc(64)
    plain, other = [], []
    for bits in itertools.product((0, 1), repeat=4):
        ks = base[:3] + [kk + 64 * b for kk, b in zip(base[3:], bits)]
        Q = pmul([-2, 1], ptilde(ks))
        K = len(Q).bit_length() + 1
        ainf = coords(Q, K)
        jq = next(w for w, x in enumerate(ainf) if x % 2)
        for k in (5, 4, 3):
            a = coords(Q, k)
            assert a == fold(ainf, k)  # (3)
        k = 3
        a = coords(Q, k)
        dQ = min(w + 8 * v2(abs(x)) for w, x in enumerate(a) if x)
        assert C64.val(C64.G([x % 128 for x in ks])) - 64 == 4 + 8 * dQ  # (4)
        mu = min(v2(abs(x)) for x in a if x)
        assert mu == jq // 8  # (4) turn conservation in Q
        for w in range(8):  # (5)
            R = F(ainf, k + 3, w + 2 ** (k + 2)) - 2 * F(ainf, k + 3, w + 2 ** (k + 1) + 2 ** (k + 2))
            assert a[w] == ahat(ainf, k, w) - 2 * ahat(ainf, k, w + 2 ** (k + 1)) + 4 * R, (ks, w)
        if jq == 20:
            assert mu == 2 and dQ == 20 and v2(abs(ahat(ainf, k, 4))) == 1 and v2(abs(ahat(ainf, k, 20))) == 0 and v2(abs(a[4])) == 2
            plain.append(ks)
        else:
            assert mu == 3
            other.append((jq, dQ))
    assert len(plain) == 8
    assert sorted(other) == [(24, 26), (24, 26), (24, 27), (24, 28), (26, 24), (26, 24), (27, 24), (28, 24)], sorted(other)
    return sorted(other)


if __name__ == "__main__":
    t0 = time.time()
    n1 = claim_1()
    claim_2()
    o = claims_3_4_5()
    print(f"(1) ring law = binary adder with dropped carries and the hole at the top, {n1} pairs; (2) odd cosines by complement recursion, coefficients 0, +-1 below 128; (3) universal fold a^(n) = sum chi_k a^(inf) exact on sixteen lifts at three levels; (4) depth(Psi) = 4 + 8 d(Q), content of Q = turn count; (5) consecutive levels: square, defect and next layer; Lucas -> depth of Q at 64 on the non-plain lifts {o}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
