"""o026mc -- the octave theorem in carry-free form: the fold is Frobenius up to the quarter-turn twist, and the twist matters only one tick
before a double collision (framework section 174).

Model (sections 156, 165).  F_2[[pi]], x = 1 + pi.  The leading term of the reduced certificate H = G/2 is the first-order Hilbert term L/2,
whose carry-free model is a polynomial F(x, I) over F_2 in the points and in the quarter-turn constant I = i = x^(n/2) = 1 + pi^(n/2) (the sine
alphabet is I xi); section 165 found it exact off equality in the square-wave law.

Claims.
  (1) [P] Frobenius.  F(x, I)^2 = F(x^2, I^2) exactly (coefficients in F_2).  The true fold evaluates F(x^2, I): the quarter-turn constant is not
          squared (i is the same element at the next level).  So the carry-free certificate is conserved by the fold (ord F(x^2, I) = 2 ord F(x, I),
          i.e. conserved in own units) iff the twist F(x^2, I) - F(x^2, I^2) is strictly deeper than F(x, I)^2.  The twist is driven by
          I - I^2 = pi^(n/2) + pi^n, the half-turn digit.
  (2) [T] the twist matters only near a double collision.  On random seven-point configurations with lifts at levels 128 and 256: when neither
          the configuration nor its fold is a seed (fewer than two quarter-turn pairs at the level and at the next), the twist is strictly deeper
          on every case (138/138, 72/72), so the carry-free certificate is conserved; when the configuration or its fold is a seed it can reach
          (24/112 at 128, 1/8 at 256).  At 64 every sampled configuration is a seed or folds to one (16 classes), and the twist reaches on 12/80.
  (3) [D] with section 165 (the carry-free model exact off equality, and equality configurations are seeds) this is the regular part of the
          octave theorem of sections 166, 168: the excess is conserved under the fold except one tick from a double collision and at the explicit
          collision events.  What remains to prove is the twist bound itself: the dependence of the certificate on the quarter-turn constant is
          weak unless two points differ by a quarter turn (x' = i x), i.e. unless a collision is one tick away.
Runtime: about 1 min.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026kt_square_waves as sw  # noqa: E402

sw.M = 900
sw.MASK = (1 << 900) - 1


def F(ks, I):
    clmul, xpow = sw.clmul, sw.xpow

    def dm(u, v):
        return (clmul(u[0], v[0]), clmul(u[0], v[1]) ^ clmul(u[1], v[0]))

    def da(u, v):
        return (u[0] ^ v[0], u[1] ^ v[1])
    one, zero = (1, 0), (0, 0)

    def esym(vs, m):
        e = [one] + [zero] * m
        for v in vs:
            for r in range(m, 0, -1):
                e[r] = da(e[r], dm(v, e[r - 1]))
        return e

    def qs(vs):
        a, b = zero, one
        for eta in vs:
            a, b = da(b, dm(eta, a)), dm(eta, b)
        e = esym(vs, 3)
        return da(dm(e[1], a), b), da(dm(e[3], a), dm(e[2], b))
    eta = [(xpow(k) ^ xpow(-k), 0) for k in ks]
    s = [(clmul(I, xpow(k) ^ xpow(-k)), clmul(I, xpow(-k))) for k in ks]
    q1, q2 = qs(eta)
    p1, p2 = qs(s)
    return da(dm(q2, p1), dm(p2, q1))[1]


def run():
    order, clmul, xpow = sw.order, sw.clmul, sw.xpow
    out = {}
    for n, trials in ((64, 80), (128, 250), (256, 80)):
        I = xpow(n // 2)
        I2 = clmul(I, I)
        rng = random.Random(n + 1)
        counts = {"neither seed": [0, 0], "seed": [0, 0]}
        for _ in range(trials):
            ks = [k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7)]
            qt = sum(1 for a, b in itertools.combinations(ks, 2) if (a - b) % n == n // 2)
            qt_next = sum(1 for a, b in itertools.combinations(ks, 2) if (a - b) % (n // 2) == n // 4)
            hx = F(ks, I)
            sq = [2 * k for k in ks]
            fI, fI2 = F(sq, I), F(sq, I2)
            assert fI2 == clmul(hx, hx)
            d = order(fI ^ fI2)
            reach = d is not None and d <= 2 * order(hx)
            assert (order(fI) == 2 * order(hx)) == (not reach)
            key = "seed" if (qt >= 2 or qt_next >= 2) else "neither seed"
            counts[key][reach] += 1
        assert counts["neither seed"][1] == 0, (n, counts)
        out[n] = counts
    assert out[64]["neither seed"] == [0, 0] and out[128]["neither seed"][0] == 138 and out[256]["neither seed"][0] == 72, out
    assert out[64]["seed"] == [68, 12] and out[128]["seed"] == [88, 24] and out[256]["seed"] == [7, 1], out
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    res = run()
    print("(1) F(x, I)^2 = F(x^2, I^2) exactly; conservation iff the quarter-turn twist is deeper")
    print(f"(2) (twist deeper, twist reaches) by seed status: {res}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
