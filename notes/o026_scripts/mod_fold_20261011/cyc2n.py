"""Certificate G in the unreduced cyclic ring Z[X]/(X^(2n) - 1), X -> zeta_2n, i -> X^(n/2) (formula of o026gi Cyc.G),
so that the lift bit M of every exponent is kept.  Reduction X^n -> -1 gives Cyc.G.  Pure python ints (exact)."""
import itertools

v2 = lambda x: 99 if x == 0 else (abs(x) & -abs(x)).bit_length() - 1


class Cyc2:
    def __init__(self, n):
        self.n, self.N2 = n, 2 * n
        self.M = n.bit_length() - 1

    def mono(self, e):
        v = [0] * self.N2
        v[e % self.N2] = 1
        return v

    def add(self, a, b):
        return [p + q for p, q in zip(a, b)]

    def sub(self, a, b):
        return [p - q for p, q in zip(a, b)]

    def scal(self, c, a):
        return [c * p for p in a]

    def mul(self, a, b):
        N2 = self.N2
        r = [0] * N2
        nb = [(j, q) for j, q in enumerate(b) if q]
        for i, p in enumerate(a):
            if p:
                for j, q in nb:
                    r[(i + j) % N2] += p * q
        return r

    def reduce(self, a):
        n = self.n
        return [a[e] - a[e + n] for e in range(n)]

    def G(self, ks):
        X = [self.mono(k) for k in ks]
        Xi = [self.mono(-k) for k in ks]
        I = self.mono(self.n // 2)

        def esym(vs, m):
            e = [self.mono(0)] + [[0] * self.N2 for _ in range(m)]
            for v in vs:
                for r in range(m, 0, -1):
                    e[r] = self.add(e[r], self.mul(v, e[r - 1]))
            return e

        def qs(vs):
            a, b = [0] * self.N2, self.mono(0)
            for eta in vs:
                a, b = self.sub(b, self.mul(eta, a)), self.sub(self.scal(2, a), self.mul(eta, b))
            e = esym(vs, 3)
            return self.add(self.mul(e[1], a), b), self.add(self.mul(e[3], a), self.mul(e[2], b))

        q1, q2 = qs([self.add(p, q) for p, q in zip(X, Xi)])
        p1, p2 = qs([self.mul(I, self.sub(p, q)) for p, q in zip(X, Xi)])
        return self.add(self.add(self.mul(q2, p1), self.mul(p2, q1)), self.scal(2 * (len(ks) - 1), self.mul(q1, p1)))


def superset_sums(c):
    """S_k = sum over e superset of k (bitwise) of c_e, for a vector of length 2^m."""
    s = list(c)
    L = len(s)
    b = 1
    while b < L:
        for k in range(L):
            if not k & b:
                s[k] += s[k | b]
        b <<= 1
    return s


def fold_val(c):
    """v(sum c_e zeta^e), zeta^n = -1, len(c) = n: min_k (k + n v2(s_k))."""
    n = len(c)
    s = superset_sums(c)
    best = None
    for k in range(n):
        if s[k]:
            d = k + n * v2(s[k])
            best = d if best is None else min(best, d)
    return best
