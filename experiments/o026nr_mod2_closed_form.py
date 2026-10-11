"""o026nr -- the certificate modulo 2 in closed form: a sum over ordered four-tuples of points, the five-point committee expansion as an
exact identity in characteristic 2, and the parity law of committees without a remainder (framework section 204).

Setting.  Over F2 the Pell coordinates reduce to q1 = e1 e_(N-1) + e_N and q2 = e3 e_(N-1) + e2 e_N (elementary symmetric functions of
eta_a = x_a + 1/x_a), and section 194's congruence G = -2 i^N (q2 D q1 - q1 D q2) mod 4 gives, for the halved certificate Psi = G / (2 i^N),
        Psi-bar := Psi mod 2 = sum_a x_a^(-1) d/d eta_a (q1 q2)        in F2[x^(+-1)].
Write Q_N = q1 q2 = e2 e_N^2 + e1 e3 e_(N-1)^2 + (e1 e2 + e3) e_(N-1) e_N.

Claims.
  (1) [P] (section 194 + Taylor; checked as a polynomial identity in F2[t^(+-1)] along random chiral rays, N = 5, 7, 9, 11): the true
          halved certificate reduced mod 2 equals sum_a x_a^(-1) d_a Q_N.
  (2) [P] restriction rule: Q_N(eta, eta, rest) = eta^4 Q_(N-2)(rest) + eta^6 q1(rest)^2 in F2[eta], hence Psi-bar(x, x, rest) =
          eta(x)^4 Psi-bar(rest) for every N (the derivative along the doubled letter is a derivative of even powers).  Symbolic, N = 5, 7, 9.
  (3) [P] closed form.  For odd N,
              d_a Q_N = eta_a^2 * sum over ordered triples (b, c, d) of distinct points other than a of eta_c^3 eta_d^4 prod_(e not in {a,b,c,d}) eta_e^2,
          i.e. (N-1)(N-2)(N-3) monomials, so
              Psi-bar_N = sum over ordered 4-tuples (a, b, c, d) of x_a^(-1) eta_a^2 eta_c^3 eta_d^4 prod_(e not in {a,b,c,d}) eta_e^2.
          Proof: both sides obey (2) (for the right side: tuples missing the doubled pair give eta^4 times the smaller sum, tuples meeting it in
          one point cancel in pairs, tuples containing both cancel in pairs), so by induction on N the difference vanishes on every diagonal
          x_a = x_b and is divisible by prod_(a<b) (x_a + x_b), of degree N - 1 in each variable, while the difference has x_a-exponents in
          [-4, 4]; so it is zero for N >= 10, and N = 3, 5, 7, 9 are checked symbolically in F2[eta] (also N = 11, 13).
  (4) [P] the committee expansion is exact modulo 2: Psi-bar_N = sum_(|S| = 5) Psi-bar_5(S) prod_(c not in S) eta_c^2 for odd N (each 4-tuple
          lies in N - 4 five-sets, an odd number).  Symbolic N = 7, 9, 11; along rays N = 7, 9, 11.  It fails for even N.
  (5) [P] five points: Psi-bar_5 is divisible by the chord product prod_(a<b) (x_a + x_b) (it vanishes on diagonals, Psi-bar_3 = 0); the
          cofactor has 392 monomials with exponents in [-4, 0], order 20 along every chiral ray tested, so ord Psi-bar_5 = 20 + E (the five-
          point lemma mod 2) and ord Psi-bar_5 = ord Vand(eta).  The three-point sum is an alternant: sum over orderings of eta_c^3 eta_d^4 =
          Vand(eta_T) (e2(T)^2 + e1(T) e3(T)).
  (6) [P] parity law without remainder: with each committee term of exact order 4N + E(S) and leading coefficient 1 over F2, an odd number of
          cheapest committees gives j0 = ord(Psi-bar) = 4N + E_min exactly, and an even number gives j0 > 4N + E_min.  Random seven- and
          nine-point sets at 64 and 128.
Runtime: about 1 min.
"""
import itertools
import random
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])

v2 = lambda x: (x & -x).bit_length() - 1
OFF = 1 << 14


# ---------------------------------------------------------------- F2[t^(+-1)] as Python ints (bit i <-> t^(i - off))
def clmul(a, b):
    r = 0
    while b:
        lsb = b & -b
        r ^= a << (lsb.bit_length() - 1)
        b ^= lsb
    return r


class L:
    __slots__ = ("v", "off")

    def __init__(self, v=0, off=0):
        self.v, self.off = v, off

    @staticmethod
    def mono(e):
        return L(1 << (e + OFF), OFF)

    def norm(self):
        if self.v == 0:
            return L(0, 0)
        tz = (self.v & -self.v).bit_length() - 1
        return L(self.v >> tz, self.off - tz)

    def __add__(self, o):
        a, b = self.norm(), o.norm()
        if a.v == 0:
            return b
        if b.v == 0:
            return a
        off = max(a.off, b.off)
        return L((a.v << (off - a.off)) ^ (b.v << (off - b.off)), off).norm()

    def __mul__(self, o):
        a, b = self.norm(), o.norm()
        return L(clmul(a.v, b.v), a.off + b.off).norm()

    def __pow__(self, k):
        r = L.mono(0)
        for _ in range(k):
            r = r * self
        return r

    def ordp1(self):
        v, o = self.v, 0
        if v == 0:
            return None
        while True:
            if bin(v).count("1") % 2:
                return o
            g, x = 0, v
            while x:
                x >>= 1
                g ^= x
            v, o = g, o + 1


def eta_t(k):
    return L.mono(k) + L.mono(-k)


def esym_t(vals, r):
    e = [L.mono(0)] + [L() for _ in range(r)]
    for v in vals:
        for j in range(r, 0, -1):
            e[j] = e[j] + v * e[j - 1]
    return e


def psibar_t(ks):
    """sum_a x_a^(-1) d_a (q1 q2) along the ray x_a = t^(k_a), in F2[t^(+-1)]."""
    N = len(ks)
    etas = [eta_t(k) for k in ks]
    e = esym_t(etas, N)
    q1 = e[1] * e[N - 1] + e[N]
    q2 = e[3] * e[N - 1] + e[2] * e[N]
    out = L()
    for a in range(N):
        f = esym_t([x for i, x in enumerate(etas) if i != a], N - 1)
        dq1 = e[N - 1] + e[1] * f[N - 2] + f[N - 1]
        dq2 = f[2] * e[N - 1] + e[3] * f[N - 2] + f[1] * e[N] + e[2] * f[N - 1]
        out = out + L.mono(-ks[a]) * (q2 * dq1 + q1 * dq2)
    return out


def hat_t(ks):
    """the closed form along the ray."""
    N = len(ks)
    etas = [eta_t(k) for k in ks]
    out = L()
    for a, b, c, d in itertools.permutations(range(N), 4):
        term = L.mono(-ks[a]) * etas[a] ** 2 * etas[c] ** 3 * etas[d] ** 4
        for e in range(N):
            if e not in (a, b, c, d):
                term = term * etas[e] ** 2
        out = out + term
    return out


# ---------------------------------------------------------------- the true halved certificate in Z[t^(+-1)] (exact integers)
class ZL:
    def __init__(self, a, off):
        self.a = np.array(a, dtype=object)
        self.off = off

    @staticmethod
    def mono(e, c=1):
        return ZL([c], -e)

    def __add__(self, o):
        off = max(self.off, o.off)
        n = max(len(self.a) + off - self.off, len(o.a) + off - o.off)
        r = np.zeros(n, dtype=object)
        r[off - self.off: off - self.off + len(self.a)] += self.a
        r[off - o.off: off - o.off + len(o.a)] += o.a
        return ZL(r, off)

    def __sub__(self, o):
        return self + ZL(-o.a, o.off)

    def scal(self, c):
        return ZL(self.a * c, self.off)

    def __mul__(self, o):
        return ZL(np.convolve(self.a, o.a), self.off + o.off)

    def coeffs(self):
        return {i - self.off: int(c) for i, c in enumerate(self.a) if c}


def pell_z(alph, sign):
    a, b = ZL([0], 0), ZL.mono(0)
    e = [ZL.mono(0), ZL([0], 0), ZL([0], 0), ZL([0], 0)]
    for v in alph:
        a, b = b - v * a, a.scal(2 * sign) - v * b
        for r in (3, 2, 1):
            e[r] = e[r] + v * e[r - 1]
    return e[1] * a + b, e[3] * a + e[2] * b


def psi_z(ks):
    """Psi_k(t) = W/2 in Z[t^(+-1)] from the Pell definition (o026gi / o026nl)."""
    N = len(ks)
    etas = [ZL.mono(k) + ZL.mono(-k) for k in ks]
    ys = [ZL.mono(k) - ZL.mono(-k) for k in ks]
    q1, q2 = pell_z(etas, 1)
    m1, m2 = pell_z(ys, -1)
    W = (q2 + q1.scal(N - 1)) * m1 - q1 * (m2 - m1.scal(N - 1))
    c = W.coeffs()
    assert all(v % 2 == 0 for v in c.values())
    return {k: v // 2 for k, v in c.items()}


def psi_mod2_t(ks):
    out = L()
    for e, c in psi_z(ks).items():
        if c % 2:
            out = out + L.mono(e)
    return out


# ---------------------------------------------------------------- F2[eta_1..eta_N] (and F2[x]) as sets of exponent tuples
def pmul(f, g):
    r = set()
    for a in f:
        for b in g:
            m = tuple(x + y for x, y in zip(a, b))
            if m in r:
                r.remove(m)
            else:
                r.add(m)
    return r


def const(N):
    return {tuple([0] * N)}


def var(N, i, e=1):
    t = [0] * N
    t[i] = e
    return {tuple(t)}


def esym_s(vals, N):
    e = [const(N)] + [set() for _ in vals]
    for v in vals:
        for j in range(len(vals), 0, -1):
            e[j] = e[j] ^ pmul(v, e[j - 1])
    return e


def Q_s(N, etas):
    n = len(etas)
    e = esym_s(etas, N)
    q1 = pmul(e[1], e[n - 1]) ^ e[n]
    q2 = pmul(e[3], e[n - 1]) ^ pmul(e[2], e[n])
    return q1, q2, pmul(q1, q2)


def dQ_s(N, idx, a):
    """d_a (q1 q2) for the points idx, in F2[eta_0..eta_(N-1)]."""
    etas = [var(N, i) for i in idx]
    n = len(idx)
    e = esym_s(etas, N)
    q1 = pmul(e[1], e[n - 1]) ^ e[n]
    q2 = pmul(e[3], e[n - 1]) ^ pmul(e[2], e[n])
    rest = [x for i, x in enumerate(etas) if i != idx.index(a)]
    f = esym_s(rest, N)
    dq1 = e[n - 1] ^ pmul(e[1], f[n - 2]) ^ f[n - 1]
    dq2 = pmul(f[2], e[n - 1]) ^ pmul(e[3], f[n - 2]) ^ pmul(f[1], e[n]) ^ pmul(e[2], f[n - 1])
    return pmul(q2, dq1) ^ pmul(q1, dq2)


def closed_s(N, a):
    rhs = set()
    for b, c, d in itertools.permutations([i for i in range(N) if i != a], 3):
        m = [2] * N
        m[b], m[c], m[d] = 0, 3, 4
        rhs ^= {tuple(m)}
    return rhs


def chords_energy(S):
    return sum(2 ** v2(a - b) for a, b in itertools.combinations(S, 2))


def admissible(ks, n):
    return len({k % n for k in ks}) == len(ks)


def sample(rng, N, n):
    while True:
        ks = sorted(rng.sample(range(1, 2 * n, 4), N))
        if admissible(ks, n):
            return ks


def claim_1(rng):
    for N, n in ((5, 64), (7, 64), (7, 128), (9, 64), (11, 64)):
        for _ in range(2):
            ks = sample(rng, N, n)
            assert (psi_mod2_t(ks) + psibar_t(ks)).v == 0, (N, ks)
    print("claim 1: true Psi mod 2 == sum_a x_a^-1 d_a(q1 q2) as polynomials along rays, N = 5, 7, 9, 11")


def claim_2():
    for N in (5, 7, 9):
        etas = [var(N, i) for i in range(N)]
        # doubled letter: eta_1 := eta_0
        dbl = [etas[0], etas[0]] + etas[2:]
        _, _, Q = Q_s(N, dbl)
        q1r, _, Qr = Q_s(N, etas[2:])
        e4 = pmul(pmul(etas[0], etas[0]), pmul(etas[0], etas[0]))
        e6 = pmul(e4, pmul(etas[0], etas[0]))
        assert Q == pmul(e4, Qr) ^ pmul(e6, pmul(q1r, q1r)), N
    print("claim 2: Q_N(eta, eta, rest) = eta^4 Q_(N-2) + eta^6 q1(rest)^2 symbolically, N = 5, 7, 9")


def claim_3(rng):
    for N in (3, 5, 7, 9, 11):
        lhs = dQ_s(N, list(range(N)), 0)
        assert lhs == closed_s(N, 0), N
        assert len(lhs) == (N - 1) * (N - 2) * (N - 3)
    for N in (5, 7, 9, 11, 13):
        ks = sample(rng, N, 64)
        assert (psibar_t(ks) + hat_t(ks)).v == 0, (N, ks)
    print("claim 3: d_a Q_N = eta_a^2 sum_(b,c,d) eta_c^3 eta_d^4 prod eta_e^2 symbolically (N = 3..11) and along rays (N = 5..13)")


def claim_4(rng):
    for N in (7, 9, 11):
        a = 0
        rhs = set()
        for S in itertools.combinations(range(N), 5):
            if a in S:
                w = const(N)
                for c in range(N):
                    if c not in S:
                        w = pmul(w, var(N, c, 2))
                rhs ^= pmul(dQ_s(N, list(S), a), w)
        assert dQ_s(N, list(range(N)), a) == rhs, N
        ks = sample(rng, N, 64)
        etas = [eta_t(k) for k in ks]
        tot = L()
        for S in itertools.combinations(range(N), 5):
            term = psibar_t([ks[i] for i in S])
            for c in range(N):
                if c not in S:
                    term = term * etas[c] ** 2
            tot = tot + term
        assert (tot + psibar_t(ks)).v == 0, (N, ks)
    # even N: the five-set expansion is not an identity
    ks = sample(rng, 6, 64)
    etas = [eta_t(k) for k in ks]
    tot = L()
    for S in itertools.combinations(range(6), 5):
        term = psibar_t([ks[i] for i in S])
        for c in range(6):
            if c not in S:
                term = term * etas[c] ** 2
        tot = tot + term
    assert (tot + psibar_t(ks)).v != 0
    print("claim 4: Psi-bar_N = sum_|S|=5 Psi-bar_5(S) prod eta_c^2 exactly for N = 7, 9, 11 (symbolic and along rays); not for N = 6")


def claim_5(rng):
    N = 5
    def pmul_pow(f, e, N):
        r = const(N)
        for _ in range(e):
            r = pmul(r, f)
        return r

    # Psi-bar_5 in F2[x^(+-1)]: substitute eta_i = x_i + 1/x_i
    psi_x = set()
    for a in range(N):
        d = dQ_s(N, list(range(N)), a)
        d_x = set()
        for m in d:
            term = const(N)
            for i, e in enumerate(m):
                term = pmul(term, pmul_pow(var(N, i) ^ var(N, i, -1), e, N))
            d_x ^= term
        psi_x ^= pmul(var(N, a, -1), d_x)
    V = const(N)
    for i, j in itertools.combinations(range(N), 2):
        V = pmul(V, var(N, i) ^ var(N, j))
    f, q, lead = set(psi_x), set(), max(V)
    while f:
        m = max(f)
        d = tuple(x - y for x, y in zip(m, lead))
        q ^= {d}
        f ^= pmul({d}, V)
        assert not f or max(f) < m, "chord product does not divide Psi-bar_5"
    assert len(q) == 392 and all(-4 <= x <= 0 for m in q for x in m), len(q)
    # orders along chiral rays: cofactor 20, Psi-bar_5 = 20 + E, Vand(eta) = 20 + E
    for n in (64, 128):
        for _ in range(4):
            ks = sample(rng, 5, n)
            E = chords_energy(ks)
            cof = L()
            for m in q:
                term = L.mono(0)
                for i, e in enumerate(m):
                    term = term * L.mono(ks[i] * e)
                cof = cof + term
            etas = [eta_t(k) for k in ks]
            V_t = L.mono(0)
            for i, j in itertools.combinations(range(5), 2):
                V_t = V_t * (etas[i] + etas[j])
            assert cof.ordp1() == 20 and psibar_t(ks).ordp1() == 20 + E == V_t.ordp1(), (ks, E)
    # the three-point alternant
    M = 3
    alt = set()
    for b, c, d in itertools.permutations(range(M), 3):
        alt ^= {tuple(0 if i == b else 3 if i == c else 4 for i in range(M))}
    e = esym_s([var(M, i) for i in range(M)], M)
    V3 = pmul(pmul(var(M, 0) ^ var(M, 1), var(M, 0) ^ var(M, 2)), var(M, 1) ^ var(M, 2))
    assert alt == pmul(V3, pmul(e[2], e[2]) ^ pmul(e[1], e[3]))
    print("claim 5: chord product | Psi-bar_5, cofactor 392 monomials of order 20, ord Psi-bar_5 = 20 + E = ord Vand(eta); alternant identity")


def claim_6(rng):
    seen = {True: 0, False: 0}
    for N, n in ((7, 64), (7, 128), (9, 64)):
        for _ in range(12):
            ks = sample(rng, N, n)
            energies = [chords_energy(S) for S in itertools.combinations(ks, 5)]
            Emin = min(energies)
            odd = energies.count(Emin) % 2 == 1
            j0 = psibar_t(ks).ordp1()
            if odd:
                assert j0 == 4 * N + Emin, (ks, j0, Emin)
            else:
                assert j0 > 4 * N + Emin, (ks, j0, Emin)
            seen[odd] += 1
    assert min(seen.values()) >= 3
    print(f"claim 6: parity law mod 2 exact: odd cheapest tier gives j0 = 4N + E_min ({seen[True]} sets), even gives j0 > floor ({seen[False]} sets)")


if __name__ == "__main__":
    rng = random.Random(2026)
    claim_1(rng)
    claim_2()
    claim_3(rng)
    claim_4(rng)
    claim_5(rng)
    claim_6(rng)
    print("o026nr: all claims hold. The prize is not proved.")
