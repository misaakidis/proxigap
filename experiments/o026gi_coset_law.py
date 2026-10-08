"""o026gi -- the coset law of the coarsest anomaly shape (discussion note, section 42).

Shape (sections 26.5, 37.4, 37.5): sibling couples A = {a, ia}, C = {c, ic} with c = zeta_8^m a, lone point x0 = zeta_16^q a (q, m odd),
root couple B = {b, ib}; N = 7, chiral, admissible.  Excess := v(G) - (4N + n + E_min), E_min the least five-point tree energy (section 38).

Claims [T] (exact in Z[zeta_2n], n = 128, 256, 512):
  (1) H1 of section 41.7 is a torsion coset:  k_B - k_0 = 12 mod 16  <=>  k_B + 3 k_0 = 0 mod 16  <=>  b * x0^3 in mu_{n/8}.
      Always v2(k_B + 3k_0) >= 3, so v := v2(k_B + 3 k_0) measures how close b x0^3 is to 1: v(b x0^3 - 1) = 2^v.
  (2) The coset law:  excess = 3n/4 + [H2] * min(2^(v+1) - 8, n/4),  H2 <=> q - m = 2 mod 4 (x0^4 = a ia c ic).
      So the tie deepens by twice the closeness of b x0^3 to 1 (minus 8) and saturates at total excess n, one carry;
      on the exact coset b = x0^-3 the excess is exactly n and G != 0.
  (The law fails at n = 64, where the rungs n/8 = 8 are too short to separate; section 41.7's table covers n = 64.)
Runtime: about 5 seconds.
"""
import itertools
import random
from math import comb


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


v2 = lambda x: (x & -x).bit_length() - 1


def check(n, q, m, rng, vs):
    C = Cyc(n)
    M = n.bit_length() - 1
    out = []
    for v in vs:
        for _ in range(20):
            kA = rng.randrange(1, 2 * n, 4)
            k0, kC = (kA + q * n // 8) % (2 * n), (kA + m * n // 4) % (2 * n)
            kB = (-3 * k0) % (2 * n) if v is None else (-3 * k0 + 2**v * rng.choice([1, 3, 5, 7])) % (2 * n)
            ks = [k % (2 * n) for k in (k0, kA, kA + n // 2, kC, kC + n // 2, kB, kB + n // 2)]
            if len({k % n for k in ks}) == 7 and all(k % 4 == 1 for k in ks):
                break
        assert (kB - k0) % 16 in (4, 12) and v2((kB + 3 * k0) % (2 * n) or 2 ** (M + 1)) >= 3
        assert ((kB - k0) % 16 == 12) == ((kB + 3 * k0) % 16 == 0)  # claim (1)
        E = min(sum(2 ** v2(ks[a] - ks[b]) for a, b in itertools.combinations(S, 2)) for S in itertools.combinations(range(7), 5))
        exc = C.val(C.G(ks)) - (28 + n + E)
        vv = M + 1 if v is None else v
        pred = 3 * n // 4 + (min(2 ** (vv + 1) - 8, n // 4) if (q - m) % 4 == 2 else 0)
        assert exc == pred, (n, q, m, v, ks, exc, pred)
        out.append((n, q, m, v, exc))
    return out


if __name__ == "__main__":
    rng = random.Random(42)
    rows = []
    for n in (128, 256):
        M = n.bit_length() - 1
        for q, m in ((9, 7), (3, 1), (5, 3), (9, 1)):
            rows += check(n, q, m, rng, list(range(3, M)) + [None])
    rows += check(512, 9, 7, rng, [3, 4, 5, 6, 7, None])
    for r in rows:
        print("n = %d (q, m) = (%d, %d) v2(kB + 3k0) = %s: excess %d" % (r[0], r[1], r[2], "exact" if r[3] is None else r[3], r[4]))
    print("all claims pass (%d configurations)" % len(rows))
