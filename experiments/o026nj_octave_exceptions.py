"""o026nj -- the octave rule's exceptions are the twist-free law's: the real halved certificate and its delta-identity, the five-point base
case, and the transients as three-pair deviations (framework section 199).

Setting (section 194).  G = i^N W with W = q~2(eta) q1^-(y) - q1(eta) q~2^-(y), y = x - 1/x, an integer Laurent polynomial with real
coefficients, even as a polynomial; Psi = W/2.  dev(X) = v(G(X)) - n - ord D(q1 q2)(X) (zero where the twist-free law of section 194 holds).

Claims.
  (1) [P] the fold is a Frobenius lift of a real polynomial.  On Lambda = Z[x^+-1] with phi(x) = x^2, Psi(X^2) = Psi(X)^2 + 2 delta Psi(X)
          exactly: the quarter-turn constant has left with i^N, so the octave identity has no twist (proxigap-f6's M25 claim 2 in this
          normalisation).  Hence, if the law holds at X^2, it holds at X iff v(delta Psi(X)) > 2 v(Psi(X)) - n: one inequality per fold.
          [T] collision-free folds: v(Psi(X^2)) = 2 v(Psi(X)) on all, with margin v(2 delta Psi) - 2 v(Psi) >= 48 at 64 and >= 16 at 128.
  (2) [P] a turn cannot be crossed.  For P in Z[x^+-1], if the carry-free order of its reduction is below n, it is the true valuation (an even
          coefficient costs a full turn).  At five points G_5 = 2i prod_(i<j) (x_i + x_j) H_5 (factorisation over Q of the polynomial, scratch
          fac5.py: H_5 irreducible of total degree 20, 452 terms); the chord product is exact in both models and v(H_5) = 20 < n by the five-point
          lemma, so the law holds for five points.  [T] v(G_5) = n + ord D(q1 q2) = n + 20 + E on random five-point sets at 64 and 128.
  (3) [T] transients.  For X with no quarter-turn pair whose fold has three: the law holds at X, Frobenius holds, and
              excess(X) - excess(X^2) = -dev(X^2),
          on 40 such X at 64 (all dev 0) and 25 at 128 (one dev -16, jump +16).  The transient's jump is the law's failure at its fold.
  (4) [T] three-pair deviations are rare: dev != 0 on 5 of 600 random three-pair sets at 64 (values -16, -16, 16, 16, 32) and on none of 100 at 128.
Runtime: about 1.5 min.
"""
import itertools
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import energy  # noqa: E402
import o026ne_twist_free_transfer as ne  # noqa: E402


def Psi(C, ks):
    N = len(ks)
    eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    y = [C.sub(C.mono(k), C.mono(-k)) for k in ks]
    q1, q2 = ne.pell(C, eta, 1)
    m1, m2 = ne.pell(C, y, -1)
    W = C.sub(C.mul(C.add(q2, C.scal(N - 1, q1)), m1), C.mul(q1, C.sub(m2, C.scal(N - 1, m1))))
    assert all(c % 2 == 0 for c in W)
    return [c // 2 for c in W]


def claim_1():
    out = {}
    for n, cnt in ((64, 150), (128, 60)):
        C = Cyc(n)
        rng = random.Random(n + 3)
        margins = []
        for _ in range(cnt):
            ks = [k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7)]
            if any((a - b) % n == n // 2 for a, b in itertools.combinations(ks, 2)):
                continue
            P, P2 = Psi(C, ks), Psi(C, [2 * k for k in ks])
            assert C.mul(C.mono((n // 2) * 7), C.scal(2, P)) == C.G(ks)
            D = C.sub(P2, C.mul(P, P))
            assert all(c % 2 == 0 for c in D)
            vP = C.val(P)
            assert C.val(P2) == 2 * vP
            margins.append(n + C.val([c // 2 for c in D]) - 2 * vP)
        out[n] = (len(margins), min(margins))
    assert out == {64: (13, 48), 128: (25, 16)}, out
    return out


def claim_2():
    for n in (64, 128):
        C = Cyc(n)
        rng = random.Random(n + 5)
        for _ in range(20):
            ks = [k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 5)]
            vG = C.val(C.G(ks))
            assert vG == n + ne.models(ks, n)[0] == n + 20 + energy(ks, n), ks
    return 40


def claim_3():
    out = {}
    for n, want in ((64, 40), (128, 25)):
        C, C2 = Cyc(n), Cyc(n // 2)
        rng = random.Random(n + 13)
        st = Counter()
        got = 0
        while got < want:
            ks = [k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7)]
            if any((a - b) % n == n // 2 for a, b in itertools.combinations(ks, 2)):
                continue
            Y = [k % n for k in ks]
            if sum(1 for a, b in itertools.combinations(Y, 2) if (a - b) % (n // 2) == n // 4) != 3:
                continue
            if any((a - b) % (n // 2) == 0 for a, b in itertools.combinations(Y, 2)):
                continue
            vY = C2.val(C2.G(Y))
            if vY is None:
                continue
            got += 1
            vX = C.val(C.G(ks))
            f, fY = ne.models(ks, n)[0], ne.models(Y, n // 2)[0]
            assert vX == n + f and fY == f
            EX = min(energy(b, n) for b in itertools.combinations(ks, 5))
            EY = min(energy(b, n // 2) for b in itertools.combinations(Y, 5))
            dev = vY - n // 2 - fY
            assert (vX - n - EX) - (vY - n // 2 - EY) == -dev
            st[dev] += 1
        out[n] = dict(st)
    assert out == {64: {0: 40}, 128: {0: 24, -16: 1}}, out
    return out


def claim_4():
    out = {}
    for n, cnt in ((64, 600), (128, 100)):
        C = Cyc(n)
        rng = random.Random(n + 99)
        cls = list(range(1, 2 * n, 4))
        st = Counter()
        got = 0
        while got < cnt:
            a, b, c = rng.sample(cls, 3)
            ks = [a, (a + n // 2) % (2 * n), b, (b + n // 2) % (2 * n), c, (c + n // 2) % (2 * n), rng.choice(cls)]
            if any((x - y) % (2 * n) in (0, n) for x, y in itertools.combinations(ks, 2)):
                continue
            if sum(1 for x, y in itertools.combinations(ks, 2) if (x - y) % n == n // 2) != 3:
                continue
            got += 1
            st[C.val(C.G(ks)) - n - ne.models(ks, n)[0]] += 1
        out[n] = dict(st)
    assert out == {64: {0: 595, -16: 2, 16: 2, 32: 1}, 128: {0: 100}}, out
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    print(f"(1) G = 2 i^N Psi, v(Psi(X^2)) = 2 v(Psi(X)) on collision-free folds; (count, min margin) by level: {claim_1()}")
    print(f"(2) five points: v(G_5) = n + ord D(q1 q2) = n + 20 + E on {claim_2()} sets")
    print(f"(3) transients: excess jump = -dev at the three-pair fold; dev by level: {claim_3()}")
    print(f"(4) three-pair deviations by level: {claim_4()}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
