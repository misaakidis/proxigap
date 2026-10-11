"""Fast exact certificate G and 2-adic depth in Z[zeta_2n] (zeta^n = -1), numpy int64 negacyclic arithmetic.

Same G as o026gi Cyc.G (cosine and sine alphabets, Pell coordinates); val via Lucas: after dividing out the common power 2^m of the
coefficients, v = n m + min{ j : XOR over i superset-of j (bits) of coefficient parity }.
Overflow guard: every product checks L1(a) * L1(b) < 2^62.
"""
import itertools
import numpy as np

v2 = lambda x: (x & -x).bit_length() - 1
LIM = 1 << 62


class Fast:
    def __init__(self, n):
        self.n = n
        self.M = n.bit_length() - 1

    def mono(self, e):
        n = self.n
        e %= 2 * n
        v = np.zeros(n, dtype=np.int64)
        if e < n:
            v[e] = 1
        else:
            v[e - n] = -1
        return v

    def mul(self, a, b):
        la, lb = int(np.abs(a).sum()), int(np.abs(b).sum())
        assert la * lb < LIM, "overflow risk"
        r = np.convolve(a, b)
        n = self.n
        out = r[:n].copy()
        out[: n - 1] -= r[n:]
        return out

    def val(self, a):
        n = self.n
        nz = a[a != 0]
        if nz.size == 0:
            return None
        m = min(v2(int(abs(c))) for c in nz)
        p = ((a >> m) & 1).astype(np.uint8)
        # superset-sum transform mod 2 over the M bits of the index
        for b in range(self.M):
            s = 1 << b
            p = p.reshape(-1, 2, s)
            p[:, 0, :] ^= p[:, 1, :]
            p = p.reshape(-1)
        j = int(np.argmax(p != 0))
        assert p[j]
        return n * m + j

    def shift(self, a, e):
        n = self.n
        e %= 2 * n
        return np.roll(np.concatenate([a, -a]), e)[:n]

    def lmul(self, letter, a):
        (e1, s1), (e2, s2) = letter
        return s1 * self.shift(a, e1) + s2 * self.shift(a, e2)

    def G(self, ks):
        n = self.n
        h = n // 2
        one = self.mono(0)
        zero = np.zeros(n, dtype=np.int64)

        def esym(vs, m):
            e = [one.copy()] + [zero.copy() for _ in range(m)]
            for v in vs:
                for r in range(m, 0, -1):
                    e[r] = e[r] + self.lmul(v, e[r - 1])
            return e

        def qs(vs):
            a, b = zero.copy(), one.copy()
            for eta in vs:
                a, b = b - self.lmul(eta, a), 2 * a - self.lmul(eta, b)
            e = esym(vs, 3)
            return self.mul(e[1], a) + b, self.mul(e[3], a) + self.mul(e[2], b)

        q1, q2 = qs([((k, 1), (-k, 1)) for k in ks])
        p1, p2 = qs([((k + h, 1), (h - k, -1)) for k in ks])
        return self.mul(q2, p1) + self.mul(p2, q1) + 2 * (len(ks) - 1) * self.mul(q1, p1)

    def skeleton_raw(self, cs):
        """v(S1), S1 = sum over 5-committees of Vand(eta)."""
        eta = [self.mono(k) + self.mono(-k) for k in cs]
        s = np.zeros(self.n, dtype=np.int64)
        for S in itertools.combinations(range(len(cs)), 5):
            r = self.mono(0)
            for i, j in itertools.combinations(S, 2):
                r = self.mul(r, eta[i] - eta[j])
            s = s + r
        return self.val(s)


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


def emin(cs, n):
    return min(energy(S, n) for S in itertools.combinations(cs, 5))


if __name__ == "__main__":
    import random
    import sys
    import time
    import os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "experiments"))
    from o026gi_coset_law import Cyc
    from o026kj_rotation_pencil import skeleton
    rng = random.Random(5)
    for n in (64, 128):
        C, F = Cyc(n), Fast(n)
        t0 = time.time()
        for _ in range(30 if n == 128 else 60):
            ks = rng.sample(range(1, 2 * n, 4), 7)
            g1, g2 = C.G(ks), F.G(ks)
            assert list(g2) == g1
            assert F.val(g2) == C.val(g1)
        t1 = time.time()
        for _ in range(200):
            ks = rng.sample(range(1, 2 * n, 4), 7)
            F.val(F.G(ks))
        t2 = time.time()
        cs = sorted(rng.sample(range(1, n, 4), 7))
        assert F.skeleton_raw(cs) - 20 - emin(cs, n) == skeleton(C, cs)
        print(n, "agree; fast cert %.2f ms" % ((t2 - t1) / 200 * 1000), "slow+fast %.2f s" % (t1 - t0))


class Batch:
    """All lift patterns of one class set at once: arrays of shape (L, n)."""

    def __init__(self, n):
        self.n = n
        self.M = n.bit_length() - 1
        i = np.arange(n)[:, None]
        j = np.arange(n)[None, :]
        self.idx = (i - j) % n
        self.sgn = np.where(i >= j, 1, -1).astype(np.int64)

    def mul(self, a, b):
        la, lb = int(np.abs(a).sum(axis=1).max()), int(np.abs(b).sum(axis=1).max())
        assert la * lb < LIM, "overflow risk"
        A2 = np.concatenate([-a, a], axis=1)
        V = np.lib.stride_tricks.sliding_window_view(A2, self.n, axis=1)[:, 1:, :]
        return np.einsum('lst,lt->ls', V, b[:, ::-1])

    def shift(self, a, e):
        n = self.n
        e %= 2 * n
        return np.roll(np.concatenate([a, -a], axis=1), e, axis=1)[:, :n]

    def vals(self, a):
        n = self.n
        orr = np.bitwise_or.reduce(np.abs(a), axis=1)
        assert (orr != 0).all(), "vanishing certificate"
        low = orr & -orr
        m = np.zeros(len(a), dtype=np.int64)
        t = low.copy()
        while (t > 1).any():
            m += (t > 1)
            t = np.where(t > 1, t >> 1, t)
        p = ((a >> m[:, None]) & 1).astype(np.uint8)
        L = len(a)
        for b in range(self.M):
            s = 1 << b
            p = p.reshape(L, -1, 2, s)
            p[:, :, 0, :] ^= p[:, :, 1, :]
            p = p.reshape(L, n)
        j = np.argmax(p != 0, axis=1)
        return n * m + j

    def G(self, cs, lifts):
        """certificates of exponents c_i + n * bit_i(L) for each L in lifts."""
        n, h = self.n, self.n // 2
        Ls = np.array(lifts, dtype=np.int64)
        nl = len(Ls)
        sg = [(1 - 2 * ((Ls >> i) & 1))[:, None] for i in range(len(cs))]
        one = np.zeros((nl, n), dtype=np.int64)
        one[:, 0] = 1
        zero = np.zeros((nl, n), dtype=np.int64)

        def lm(letter, s, a):
            (e1, s1), (e2, s2) = letter
            return s * (s1 * self.shift(a, e1) + s2 * self.shift(a, e2))

        def qs(letters):
            a, b = zero.copy(), one.copy()
            e = [one.copy(), zero.copy(), zero.copy(), zero.copy()]
            for let, s in zip(letters, sg):
                a, b = b - lm(let, s, a), 2 * a - lm(let, s, b)
                for r in range(3, 0, -1):
                    e[r] = e[r] + lm(let, s, e[r - 1])
            return self.mul(e[1], a) + b, self.mul(e[3], a) + self.mul(e[2], b)

        q1, q2 = qs([((c, 1), (-c, 1)) for c in cs])
        p1, p2 = qs([((c + h, 1), (h - c, -1)) for c in cs])
        return self.mul(q2, p1) + self.mul(p2, q1) + 2 * (len(cs) - 1) * self.mul(q1, p1)

    def vG(self, cs, lifts):
        return self.vals(self.G(cs, lifts))


def batch_selftest():
    import random
    import time
    rng = random.Random(9)
    for n in (64, 128):
        F, B = Fast(n), Batch(n)
        for _ in range(4):
            cs = sorted(rng.sample(range(1, n, 4), 7))
            lifts = list(range(128))
            t0 = time.time()
            vb = B.vG(cs, lifts)
            t1 = time.time()
            for L in rng.sample(lifts, 12):
                ks = [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
                assert F.val(F.G(ks)) == vb[L], (n, cs, L)
            print(n, cs, "batch of 128 lifts %.3f s" % (t1 - t0))
