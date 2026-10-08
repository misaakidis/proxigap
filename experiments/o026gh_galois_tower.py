"""o026gh -- the Galois tower of the certificate (discussion note, section 41).

L = Q(zeta), zeta = zeta_2n, n = 2^M; Gal(L/Q) = (Z/2n)^*, sigma_u(zeta) = zeta^u.  Chiral X: x_j = zeta^k_j, k_j = 1 mod 4.
Claims.
  (1) [P] The eight automorphisms H = {u = +-1 mod n/2} = Gal(L/K), K = Q(cos 4pi/n), send a chiral X to its eight images under the
      square's symmetries (u = 1 + n/2: x -> ix; u = 1 + n: x -> -x; u = -1: x -> 1/x; u = n - 1: x -> -1/x; u = n/2 - 1: x -> i/x;
      u = 3n/2 - 1: x -> -i/x).  As a group H = C2 x C4 is abelian: Galois turns anti-chiral points the other way.
  (2) [P] sigma_u(G(X)) = chi(u) G(X) for u in H, with chi = the character of c(zeta) = zeta^2 + zeta^-2 (quarter turns and diagonal
      mirrors -1, half turn and axis mirrors +1).  Hence g(X) := G(X)/c(zeta) lies in K.
  (3) [P] Quantisation: e(L/K) = 8 and v(c(zeta)) = 4, so v(G(X)) = 4 mod 8 whenever G(X) != 0; every excess is a multiple of 8.
  (4) [P] Ramification: i(sigma_u) := v(sigma_u(pi) - pi) = 2^v2(u-1) (this is the depth lemma); Hilbert's formula gives the different
      d(L/K) = sum_{h in H, h != 1} i(sigma_h) = 2n + 8.
  (5) [P] Twins: for u = 1 mod 2^j, sigma_u(zeta^k) = zeta^k * zeta^((u-1)k), and the angle zeta^((u-1)k) depends only on k mod 2^(M+1-j):
      each inscribed 2^j-gon (2-adic ball) turns rigidly by its own angle.  The 2-adic tree is Galois-invariant.
  (6) [P] Fold ladder: (zeta_{2^(j+1)} - 1)^2 = (zeta_{2^j} - 1) - 2 (zeta_{2^(j+1)} - 1).
  (8) [P] Descent of every expansion to K: each committee term T_S of section 38.4 and each pair term of section 37.1 is chi-isotypic on
      its own (sigma_u(term) = chi(u) term for u in H; couple pair terms are exactly 0), so the whole cascade runs in c(zeta) K.
  (7) [P] Galois reading of the selector H1 of section 41: for Delta = k_B - k_0 = 4 mod 8, sigma_{1+n/8}(b/x0) = (b/x0) * zeta_16^Delta,
      i.e. +i for Delta = 4 and -i for Delta = 12 mod 16.
Exact arithmetic in Z[zeta] (as in o026ge).  Runtime: about 1 minute.
"""
import random
from math import comb

import sympy as sp


class Cyc:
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

    def sigma(self, u, vec):
        n = self.n
        out = [0] * n
        for j, cf in enumerate(vec):
            if cf:
                e = (u * j) % (2 * n)
                if e < n:
                    out[e] += cf
                else:
                    out[e - n] -= cf
        return out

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


def chiral(rng, n, N):
    while True:
        ks = rng.sample(range(1, 2 * n, 4), N)
        if len({k % n for k in ks}) == N:
            return ks


def claims_1_2_3():
    out = []
    for n, Ns in ((32, (5, 7)), (64, (5,))):
        C = Cyc(n)
        H = {1: +1, 1 + n // 2: -1, 1 + n: +1, 1 + 3 * n // 2: -1, 2 * n - 1: +1, n - 1: +1, n // 2 - 1: -1, 3 * n // 2 - 1: -1}
        for u in H:
            for w in H:
                assert (u * w) % (2 * n) in H  # closed, abelian
        geo = {1 + n // 2: lambda k: (k + n // 2), 1 + n: lambda k: k + n, 2 * n - 1: lambda k: -k,
               n - 1: lambda k: n - k, n // 2 - 1: lambda k: n // 2 - k, 3 * n // 2 - 1: lambda k: 3 * n // 2 - k}
        rng = random.Random(n)
        for N in Ns:
            for _ in range(2):
                ks = chiral(rng, n, N)
                for u, f in geo.items():  # (1) Galois image = geometric image, point by point
                    assert all((u * k - f(k)) % (2 * n) == 0 for k in ks), (u,)
                g = C.G(ks)
                c = C.add(C.mono(2), C.mono(-2))
                for u, chi in H.items():  # (2)
                    assert C.sigma(u, g) == C.scal(chi, g), (n, u)
                    assert C.sigma(u, c) == C.scal(chi, c), (n, u)
                v = C.val(g)  # (3)
                assert v % 8 == 4, (n, ks, v)
                out.append((n, N, v))
    return out


def claim_4():
    n = 32
    C = Cyc(n)
    pi = C.sub(C.mono(0), C.mono(1))
    v2 = lambda m: (m & -m).bit_length() - 1
    for u in range(3, 2 * n, 2):
        assert C.val(C.sub(C.sigma(u, pi), pi)) == 2 ** v2(u - 1), u
    H = [1 + n // 2, 1 + n, 1 + 3 * n // 2, 2 * n - 1, n - 1, n // 2 - 1, 3 * n // 2 - 1]
    d = sum(C.val(C.sub(C.sigma(u, pi), pi)) for u in H)
    assert d == 2 * n + 8, d
    return d


def claims_5_6_7():
    n, M = 64, 6
    for j in range(2, M + 1):
        for w in (1, 3):
            u = 1 + 2**j * w
            angle = lambda k: ((u - 1) * k) % (2 * n)
            for k in range(1, 2 * n, 4):
                assert angle(k) == angle(k + 2 ** (M + 1 - j))  # constant on classes k mod 2^(M+1-j)
    x = sp.symbols("x")
    assert sp.expand((x - 1) ** 2 - ((x**2 - 1) - 2 * (x - 1))) == 0  # fold ladder with x = zeta_{2^(j+1)}
    u = 1 + n // 8
    for Delta in (4, 12, 20, 28, 36, 44, 52, 60):
        turn = (Delta * (u - 1)) % (2 * n)  # exponent of zeta in sigma_u(b/x0)/(b/x0)
        assert turn == (n // 2 if Delta % 16 == 4 else 3 * n // 2), (Delta, turn)
    return True


def claim_8():
    import cmath
    import functools
    import itertools
    prod = lambda it: functools.reduce(lambda a, b: a * b, it, 1)

    def esym(v, m):
        e = [1] + [0] * m
        for y in v:
            for r in range(m, 0, -1):
                e[r] += y * e[r - 1]
        return e

    def qs(v):
        a, b = 0, 1
        for eta in v:
            a, b = b - eta * a, 2 * a - eta * b
        e = esym(v, 3)
        return e[1] * a + b, e[3] * a + e[2] * b

    def G(xs, I):
        N = len(xs)
        q1, q2 = qs([x + 1 / x for x in xs])
        p1, p2 = qs([I * (x - 1 / x) for x in xs])
        return q2 * p1 + p2 * q1 + 2 * (N - 1) * q1 * p1

    c = lambda t: t**2 + t**-2
    c4 = lambda t: t**4 + t**-4

    def TS(xs, S, I):
        out = [t for t in range(len(xs)) if t not in S]
        return I ** (len(xs) - 5) * G([xs[s] for s in S], I) * prod(c(xs[t]) for t in out) * prod((xs[s] + xs[t]) / (xs[s] - xs[t]) for s in S for t in out)

    def pair(xs, a, b, I):
        N = len(xs)
        K = lambda p, q: (xs[p] - xs[q]) / (xs[p] + xs[q])
        kap = [prod(K(p, q) for q in range(N) if q != p) for p in range(N)]
        rest = [xs[j] for j in range(N) if j not in (a, b)]
        E2 = sum(rest) * sum(1 / x for x in rest) - 1
        return 2 * I**N * K(a, b) / (kap[a] * kap[b]) * E2 * (c4(xs[a]) - c4(xs[b])) * prod(c(xs[j]) for j in range(N) if j not in (a, b))

    n = 32
    z = cmath.exp(1j * cmath.pi / n)
    H = {1 + n // 2: -1, 1 + n: 1, 2 * n - 1: 1, n - 1: 1, n // 2 - 1: -1, 3 * n // 2 - 1: -1}
    worst = 0.0
    for ks in ([25, 29, 33, 37, 41, 45, 49], [5, 9, 17, 21, 29, 33, 57]):
        for u, chi in H.items():
            X, Xu, I, Iu = [z**k for k in ks], [z ** (u * k) for k in ks], z ** (n // 2), z ** (u * n // 2)
            for S in itertools.combinations(range(7), 5):
                b = TS(X, S, I)
                worst = max(worst, abs(TS(Xu, S, Iu) - chi * b) / abs(b))
            for p_, q_ in itertools.combinations(range(7), 2):
                b = pair(X, p_, q_, I)
                if abs(b) > 1e-9:
                    worst = max(worst, abs(pair(Xu, p_, q_, Iu) - chi * b) / abs(b))
    assert worst < 1e-9, worst
    return worst


if __name__ == "__main__":
    for n, N, v in claims_1_2_3():
        print("(1)-(3) n = %d, N = %d: Galois signs = chi, c(zeta) has the same signs, v(G) = %d = 4 mod 8" % (n, N, v))
    print("(4) ramification numbers 2^v2(u-1); different d(L/K) =", claim_4(), "= 2n + 8 at n = 32")
    print("(5)-(7) twins rotate inscribed polygons rigidly; fold ladder; H1 = sign of the sixteenth-level twist:", claims_5_6_7())
    print("(8) committee and pair terms chi-isotypic one by one, rel dev %.1e" % claim_8())
    print("all claims pass")
