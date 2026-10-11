"""o026mg -- the octave theorem reduced to the product rule: in characteristic 2 the certificate is the derivative of the Pell product
along the conjugate points, and the fold conserves it unless the two product-rule halves cancel by half a turn (framework section 177).

Model (sections 156, 165, 174).  F_2[[pi]], x = 1 + pi, eta_c = x^k + x^-k, xbar_c = x^-k, I = i = 1 + pi^(n/2) (I^2 = 1 + pi^n),
D = sum_c xbar_c d/d eta_c.

Claims.
  (1) [P] the Pell collapse.  Without its carry the Pell recursion (a, b) -> (b + s a, s b) is multiplication by [[s, 1], [0, s]], so
          (a, b) = (e_(N-1), e_N) and q1 = e1 e_(N-1) + e_N, q2 = e3 e_(N-1) + e2 e_N (symmetric functions of the cosine alphabet).  With the sine
          alphabet s = I eta + eps I xbar, every e_k(s) is I^k e_k(eta) + eps I^k D e_k(eta), hence
              F(x, I) = I^N (q2 Dq1 + I^2 q1 Dq2) = I^N (D(q1 q2) + pi^n q1 Dq2):
          the carry-free certificate is the derivative of the cosine Pell product q1 q2 along the conjugate points (up to a unit and one turn).
          Exact against the direct carry-free model on 70 configurations at levels 128 and 256.
  (2) [P] the octave criterion.  F(x, I)^2 = F(x^2, I^2) (Frobenius) and F(x^2, I) - (unit) F(x^2, I^2) = (unit) pi^n q1 Dq2 (x^2), so with
          c = ord(q2 Dq1 + I^2 q1 Dq2) - ord(q1 Dq2) the fold conserves the carry-free certificate iff c < n/2 (when the two halves have different
          orders it is automatic).
  (3) [T] the halves always tie: ord(q2 Dq1) = ord(q1 Dq2) on every configuration tested.  The certificate is always a product-rule
          cancellation, and c is its depth.  The criterion of (2) predicts carry-free conservation on every configuration tested.
  (4) [T] margin.  With no quarter-turn pair and a fold that is not a seed: c <= 22 at level 128 (139 samples, margin >= 42 below n/2) and
          c <= 70 at 256 (129 samples, margin >= 58).  With one quarter-turn pair (a collision at the next tick) c can exceed n/2.
Runtime: about 2 min.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026kt_square_waves as sw  # noqa: E402
import o026mc_octave_frobenius_twist as tw  # noqa: E402

sw.M = 900
sw.MASK = (1 << 900) - 1


def pieces(ks):
    clmul, xpow = sw.clmul, sw.xpow
    eta = [xpow(k) ^ xpow(-k) for k in ks]
    xb = [xpow(-k) for k in ks]
    N = len(ks)
    e, f = [1] + [0] * N, [0] * (N + 1)
    for v, w in zip(eta, xb):
        for r in range(N, 0, -1):
            f[r] ^= clmul(v, f[r - 1]) ^ clmul(w, e[r - 1])
            e[r] ^= clmul(v, e[r - 1])
    q1 = clmul(e[1], e[N - 1]) ^ e[N]
    q2 = clmul(e[3], e[N - 1]) ^ clmul(e[2], e[N])
    Dq1 = clmul(f[1], e[N - 1]) ^ clmul(e[1], f[N - 1]) ^ f[N]
    Dq2 = clmul(f[3], e[N - 1]) ^ clmul(e[3], f[N - 1]) ^ clmul(f[2], e[N]) ^ clmul(e[2], f[N])
    return q1, q2, Dq1, Dq2


def pairs(ks, n, mod, rem):
    return sum(1 for a, b in itertools.combinations(ks, 2) if (a - b) % mod == rem)


def run():
    clmul, xpow, order = sw.clmul, sw.xpow, sw.order
    out = {}
    for n, trials, margin_min in ((128, 600, 42), (256, 200, 58)):
        I = xpow(n // 2)
        I2 = clmul(I, I)
        rng = random.Random(n + 9)
        checked = clean = 0
        cmax = 0
        for t in range(trials):
            ks = [k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7)]
            q1, q2, Dq1, Dq2 = pieces(ks)
            F0 = clmul(q2, Dq1) ^ clmul(I2, clmul(q1, Dq2))
            a, b = order(clmul(q2, Dq1)), order(clmul(q1, Dq2))
            assert a == b, ks
            c = order(F0) - b
            if t < 35:
                hx = tw.F(ks, I)
                assert hx == clmul(xpow(7 * n // 2), F0), ks
                conserved = order(tw.F([2 * k for k in ks], I)) == 2 * order(hx)
                assert conserved == (c < n // 2), (ks, c)
                checked += 1
            if pairs(ks, n, n, n // 2) == 0 and pairs(ks, n, n // 2, n // 4) <= 1:
                clean += 1
                cmax = max(cmax, c)
        assert n // 2 - cmax >= margin_min, (n, cmax)
        out[n] = (checked, clean, cmax, n // 2 - cmax)
    assert out[128][1] == 139 and out[256][1] == 129, out
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    res = run()
    print(f"(1)-(4) (formula and criterion checked, clean samples, max c, margin below n/2) by level: {res}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
