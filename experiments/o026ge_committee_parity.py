"""o026ge -- five-point committees and the parity law for the core certificate (discussion note, section 38).

Claims.
  (1) [P] Five-point chord product.  For five free variables,
        s21(X) s21(1/X) - (P1 P-1 - 1)^2 = prod_{i<j} (x_i + x_j) / prod x_i^2,
      so the hole-free Pfaffian of five points is P_mono(S) = 2i prod_{s<t} (x_s + x_t)/prod x^2 = 2i prod_{s<t} 2cos((th_s - th_t)/2),
      the product of the ten chords from each point to the point opposite another; it vanishes only at an antipodal pair.
  (2) [P] Committee form (Laplace on the five borders + Schur's Pfaffian), with its sign:
        G(X)      = i^(N-5) sum_{|S|=5} G(S) prod_{t not in S} c(x_t) prod_{s in S, t not in S} (x_s + x_t)/(x_s - x_t),
        P_mono(X) =         sum_{|S|=5} P_mono(S)               prod_{s in S, t not in S} (x_s + x_t)/(x_s - x_t).
      Checked numerically here at N = 7, 9.  Merge law as a corollary: an antipodal pair {a, -a} is invisible to P_mono (committees with
      both have a zero chord, with one a zero weight, with neither the two outsider weights cancel); checked here.
  (3) [P] Five-point lemma.  For chiral five-point S (k = 1 mod 4, no antipodes) at every level n >= 32,
        v(G(S)) = 20 + n + E(S),   E(S) = sum_{s<t} 2^v2(k_s - k_t)  (tree energy),
      i.e. the holes do not change the leading coin.  Proof: G(S)/prod c = +-R(S) P_mono(S) with
      R(S) = det[c,1/x,1,x,1/c]_S / det[x^-2..x^2]_S = N(S)/prod(1 + x_s^4), N(S) a symmetric integer polynomial of degree 20.
      Expanding at x_s = x0(1 + z_s):  N = sum_mu C_mu(x0) s_mu(z),  C_mu = sum_lambda eps_lambda x0^|lambda| det[binom(lambda_i+5-i, mu_j+5-j)].
      Chiral points huddle: v(z_s) >= 4, so v(s_mu(z)) >= 4|mu|.  Each C_mu is a polynomial in X = x0^4, and for g in Z[X]
      v(g(X)) = 4 * (multiplicity of X = 1 in g mod 2) when this is < n, and >= n * v2(content) otherwise.
      C_0 = -(X-1)^3 (X^2 - 62X + 1) = (X+1)^5 mod 2 has v = 20 exactly; every 1 <= |mu| <= 5 has v(C_mu) > 20 - 4|mu|; |mu| >= 6 is
      automatic.  So v(N(S)) = 20 = v(prod(1 + x^4)), R(S) is a unit.  Smooth reading: C_0/(1+X)^5 = u^3 (16u^2 - 15), u = (1-X)/(1+X)
      = -i tan 2theta, the hole factor of five merged points: cubic zero on the mirror axes, pole at the square's corners, = 1 mod pi.
  (4) [P] Parity law.  Units of Z_2[zeta] are = 1 mod pi (residue field F_2) and the committee weights are units, so for every
      chiral admissible X at every n >= 32:  v(G) >= 4N + n + E_min, with equality (so G != 0) whenever the number of
      minimum-energy five-point committees is odd.  Checked exactly in Z[zeta_128] on a few sets here.
  (5) [P] The smooth circle alone cannot exclude zeros: G is real on |x| = 1 and odd under x -> 1/x (checked numerically here),
      so it vanishes on a real wall, which chiral grid points approach as n grows.

Exact valuations: Z_2[zeta_2n] = Z_2[s]/((1+s)^n + 1) is Eisenstein, so v(sum c_j s^j) = min_j (n v2(c_j) + j).
Runtime: about 1-2 minutes (sympy + pure-Python cyclotomic arithmetic).  Requires sympy.
"""
import cmath
import functools
import itertools
import random
from math import comb

import sympy as sp
from sympy.combinatorics import Permutation

prod = lambda it: functools.reduce(lambda a, b: a * b, it, 1)


def esym_num(v, m):
    e = [1] + [0] * m
    for y in v:
        for r in range(m, 0, -1):
            e[r] += y * e[r - 1]
    return e


def pmono_num(xs):
    e, f = esym_num(xs, 3), esym_num([1 / x for x in xs], 3)
    E2 = sum(xs) * sum(1 / x for x in xs) - 1
    return 2j * ((e[1] * e[2] - e[3]) * (f[1] * f[2] - f[3]) - E2**2)


def qs_num(v):
    a, b = 0, 1
    for eta in v:
        a, b = b - eta * a, 2 * a - eta * b
    e = esym_num(v, 3)
    return e[1] * a + b, e[3] * a + e[2] * b


def G_num(xs):
    N = len(xs)
    q1, q2 = qs_num([x + 1 / x for x in xs])
    p1, p2 = qs_num([1j * (x - 1 / x) for x in xs])
    return q2 * p1 + p2 * q1 + 2 * (N - 1) * q1 * p1


def claim1_symbolic():
    x = sp.symbols("x1:6")
    e = lambda k, v: sum(sp.Mul(*c) for c in itertools.combinations(v, k))
    xi = [1 / t for t in x]
    s21, s21i = e(1, x) * e(2, x) - e(3, x), e(1, xi) * e(2, xi) - e(3, xi)
    E2 = e(1, x) * e(1, xi) - 1
    d = sp.expand((s21 * s21i - E2**2) * sp.Mul(*[t**2 for t in x]) - sp.Mul(*[a + b for a, b in itertools.combinations(x, 2)]))
    assert d == 0
    return d


def claim2_numeric():
    rng = random.Random(2)
    worst = 0.0
    for N in (7, 9):
        xs = [cmath.exp(1j * rng.uniform(0, 6.28)) * rng.uniform(0.8, 1.2) for _ in range(N)]
        c = [x**2 + x**-2 for x in xs]
        tg = tp = 0
        for S in itertools.combinations(range(N), 5):
            out = [t for t in range(N) if t not in S]
            w = prod((xs[s] + xs[t]) / (xs[s] - xs[t]) for s in S for t in out)
            tg += G_num([xs[s] for s in S]) * prod(c[t] for t in out) * w
            tp += pmono_num([xs[s] for s in S]) * w
        worst = max(worst, abs(G_num(xs) / ((1j) ** (N - 5) * tg) - 1), abs(pmono_num(xs) / tp - 1))
        a = cmath.exp(1j * rng.uniform(0, 6.28)) * rng.uniform(0.8, 1.2)  # merge law: an antipodal pair is invisible to P_mono
        worst = max(worst, abs(pmono_num(xs + [a, -a]) / pmono_num(xs) - 1))
        S5 = xs[:5]
        r = pmono_num(S5) / (2j * prod(a + b for a, b in itertools.combinations(S5, 2)) / prod(t * t for t in S5))
        worst = max(worst, abs(r - 1))
    assert worst < 1e-9, worst
    return worst


def five_point_coefficients():
    x = sp.symbols("x")
    terms = []
    for e in itertools.product([0, 8], [1, 5], [2, 6], [3, 7], [4]):
        if len(set(e)) < 5:
            continue
        sgn = Permutation(sorted(range(5), key=lambda j: e[j])).signature()
        srt = sorted(e, reverse=True)
        terms.append((sgn, tuple(srt[i] - (4 - i) for i in range(5))))

    def dlm(lam, mu):
        return sp.Matrix(5, 5, lambda i, j: sp.binomial(lam[i] + 4 - i, mu[j] + 4 - j)).det()

    def parts(m, k=5, mx=None):
        mx = m if mx is None else mx
        if m == 0:
            yield (0,) * k
            return
        if k == 0:
            return
        for p in range(min(m, mx), 0, -1):
            for rest in parts(m - p, k - 1, p):
                yield (p,) + rest

    C = {mu: sp.expand(sum(s * x ** sum(l) * dlm(l, mu) for s, l in terms)) for m in range(6) for mu in parts(m)}
    return x, terms, C


def claim3_lemma():
    x, terms, C = five_point_coefficients()
    X = sp.symbols("X")
    NMIN = 32
    report = {}
    for mu, poly in C.items():
        size = sum(mu)
        if poly == 0:
            report[mu] = "zero"
            continue
        P = sp.Poly(poly, x)
        assert all(m[0] % 4 == 0 for m in P.monoms()), mu  # a polynomial in X = x^4
        g = sp.Poly(sum(cf * X ** (m[0] // 4) for m, cf in zip(P.monoms(), P.coeffs())), X)
        content = g.content()
        v2c = (int(content) & -int(content)).bit_length() - 1
        if v2c > 0:
            lower = NMIN * v2c
        else:
            gm, mult = sp.Poly(g.as_expr(), X, modulus=2), 0
            while gm.eval(1) % 2 == 0:
                gm = sp.Poly(sp.quo(gm.as_expr(), X - 1, X), X, modulus=2)
                mult += 1
            lower = 4 * mult
        report[mu] = lower
        if size == 0:
            assert sp.factor(g.as_expr() + (X - 1) ** 3 * (X**2 - 62 * X + 1)) == 0
            assert lower == 20
        else:
            assert lower > 20 - 4 * size, (mu, lower)
    u = (1 - X) / (1 + X)
    assert sp.simplify(-(X - 1) ** 3 * (X**2 - 62 * X + 1) / (1 + X) ** 5 - u**3 * (16 * u**2 - 15)) == 0
    # numeric check of the full diagonal expansion against the direct ratio (all mu)
    import numpy as np

    def schur(lam, v):
        a = np.array([[t ** (lam[j] + 4 - j) for j in range(5)] for t in v])
        b = np.array([[t ** (4 - j) for j in range(5)] for t in v])
        return np.linalg.det(a) / np.linalg.det(b)

    def dnum(lam, mu):
        return np.linalg.det(np.array([[comb(lam[i] + 4 - i, mu[j] + 4 - j) for j in range(5)] for i in range(5)], dtype=float))

    rng = random.Random(1)
    x0 = cmath.exp(0.7j)
    xs = [x0 * (1 + 0.3 * complex(rng.uniform(-1, 1), rng.uniform(-1, 1))) for _ in range(5)]
    z = [t / x0 - 1 for t in xs]
    fs = [lambda t: (1 + t**4) ** 2, lambda t: t * (1 + t**4), lambda t: t**2 * (1 + t**4), lambda t: t**3 * (1 + t**4), lambda t: t**4]
    Nd = np.linalg.det(np.array([[f(t) for f in fs] for t in xs])) / np.linalg.det(np.array([[t**j for j in range(5)] for t in xs]))
    mus = set(m for _, l in terms for m in itertools.product(*[range(l[i] + 1) for i in range(5)]) if all(m[i] >= m[i + 1] for i in range(4)))
    Ns = sum(s * x0 ** sum(l) * dnum(l, mu) * schur(mu, z) for s, l in terms for mu in mus)
    c = lambda t: t**2 + t**-2
    R = np.linalg.det(np.array([[c(t), 1 / t, 1, t, 1 / c(t)] for t in xs])) / np.linalg.det(np.array([[t**-2, 1 / t, 1, t, t**2] for t in xs]))
    assert abs(Ns / Nd - 1) < 1e-9 and abs(R * np.prod([1 + t**4 for t in xs]) / Nd - 1) < 1e-9
    return report


class Cyc:
    """Z[zeta_2n] as integer vectors of length n (zeta^n = -1), with the exact pi-adic valuation."""

    def __init__(self, n):
        self.n = n
        self.B = [[comb(i, j) for j in range(n)] for i in range(n)]

    def mono(self, e):
        n = self.n
        e %= 2 * n
        v = [0] * n
        if e < n:
            v[e] = 1
        else:
            v[e - n] = -1
        return v

    def add(self, a, b):
        return [p + q for p, q in zip(a, b)]

    def sub(self, a, b):
        return [p - q for p, q in zip(a, b)]

    def scal(self, c, a):
        return [c * p for p in a]

    def mul(self, a, b):
        n = self.n
        r = [0] * (2 * n)
        for i, p in enumerate(a):
            if p:
                for j, q in enumerate(b):
                    if q:
                        r[i + j] += p * q
        return [r[i] - r[i + n] for i in range(n)]

    def val(self, a):
        n, best = self.n, None
        for j in range(n):
            cj = sum(a[i] * self.B[i][j] for i in range(j, n))
            if cj:
                vv = n * ((cj & -cj).bit_length() - 1) + j
                best = vv if best is None else min(best, vv)
        return best

    def G(self, ks):
        X = [self.mono(k) for k in ks]
        Xi = [self.mono(-k) for k in ks]
        I = self.mono(self.n // 2)

        def esym(vs, m):
            e = [self.mono(0)] + [[0] * self.n for _ in range(m)]
            for v in vs:
                for r in range(m, 0, -1):
                    e[r] = self.add(e[r], self.mul(v, e[r - 1]))
            return e

        def qs(vs):
            a, b = [0] * self.n, self.mono(0)
            for eta in vs:
                a, b = self.sub(b, self.mul(eta, a)), self.sub(self.scal(2, a), self.mul(eta, b))
            e = esym(vs, 3)
            return self.add(self.mul(e[1], a), b), self.add(self.mul(e[3], a), self.mul(e[2], b))

        q1, q2 = qs([self.add(p, q) for p, q in zip(X, Xi)])
        p1, p2 = qs([self.mul(I, self.sub(p, q)) for p, q in zip(X, Xi)])
        return self.add(self.add(self.mul(q2, p1), self.mul(p2, q1)), self.scal(2 * (len(ks) - 1), self.mul(q1, p1)))


def v2(m):
    return (m & -m).bit_length() - 1


def energy_profile(ks, N):
    E = [sum(2 ** v2(ks[a] - ks[b]) for a, b in itertools.combinations(S, 2)) for S in itertools.combinations(range(N), 5)]
    Emin = min(E)
    return Emin, E.count(Emin)


def claim4_exact():
    n = 64
    cyc = Cyc(n)
    out = []
    # five-point lemma at the level of G(S), and the parity law on N = 7 sets with odd and even counts
    for ks in ([17, 29, 65, 113, 125], [29, 49, 73, 85, 109]):
        assert cyc.val(cyc.G(ks)) == 20 + n + energy_profile(ks, 5)[0]
    for ks in ([5, 13, 17, 21, 33, 109, 125], [1, 9, 37, 45, 93, 121, 125], [1, 13, 21, 29, 61, 97, 121]):
        Emin, cnt = energy_profile(ks, 7)
        v = cyc.val(cyc.G(ks)) - 4 * 7 - n
        assert v >= Emin and (v == Emin if cnt % 2 else True), (ks, Emin, cnt, v)
        out.append((ks, Emin, cnt, v))
    return out


def claim5_wall():
    rng = random.Random(5)
    worst = 0.0
    for N in (5, 7, 9):
        th = [rng.uniform(0, 6.28) for _ in range(N)]
        xs = [cmath.exp(1j * t) for t in th]
        g = G_num(xs)
        worst = max(worst, abs(g.imag) / abs(g), abs(G_num([1 / x for x in xs]) + g) / abs(g))
    assert worst < 1e-9, worst
    return worst


if __name__ == "__main__":
    print("(1) five-point chord product, symbolic difference:", claim1_symbolic())
    print("(2) committee forms and the 5-point product, max rel err: %.1e" % claim2_numeric())
    rep = claim3_lemma()
    print("(3) five-point lemma, lower bounds for v(C_mu) (need C_0 = 20, else > 20 - 4|mu|):")
    for mu, lb in rep.items():
        print("     ", mu, lb)
    for ks, Emin, cnt, v in claim4_exact():
        print("(4) n = 64", ks, "E_min", Emin, "count", cnt, "v(G) - 4N - n =", v)
    print("(5) G real on the circle and odd under x -> 1/x, max rel dev: %.1e" % claim5_wall())
    print("all claims pass")
