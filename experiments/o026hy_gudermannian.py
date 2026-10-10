"""o026hy -- the logarithmic chart of the glued wave: Mercator, the Gudermannian, and the seamless 2-adic gluing of the accident zones
(framework section 84).

Claims.
  (1) [P] classical / [T]: log tan(pi/4 + t/2) = artanh(sin t) = asinh(tan t), the inverse Gudermannian (the Mercator projection): the logarithm of
          the slope sends the holes (pi/4) to 0 and the axes to +-infinity; log|tan| is odd about the hole, log|tan(pi/4 + t)| = -log|tan(pi/4 - t)|,
          so in the log chart the sign disappears, the period halves from pi to pi/2 (the fold) and the two charts W, V = 1/W become the two signs
          of one quantity, log W = -log V.
  (2) [P] classical / [T]: log|tan theta| = -2 sum_{k odd} cos(2k theta)/k: the log chart has the certificate's frequency class 2 mod 4 with
          2-adic unit coefficients 1/k (the glued wave W itself had coefficients involving pi, o026hk); numerically to 4e-2 with 2000 terms (the
          singularity at the axes slows convergence).
  (3) [P]/[T] 2-adically: with rho = (T + zeta_n D)/sqrt N(Z) the doubled angle Theta = log(eps rho^2) of o026hp equals
              Theta = 2 artanh(T / (zeta_n D))     (accident zone, T the deep leg)   or   2 artanh(zeta_n D / T)   (anti-accident zone),
          exactly (artanh x = log((1+x)/(1-x))/2 and (1 + x)/(1 - x) = rho^2 for x = zeta_n s/c; the other zone uses 1/x and log(-1) = 0).  So the
          2-adic rapidity is the artanh of whichever chart is small, and the two charts' rapidities are glued WITHOUT the archimedean jump
          i pi/2 between artanh x and artanh 1/x: the sign is invisible to the 2-adic logarithm.  Level 32, five and seven points, exact
          rational arithmetic to the truncation depth.
Runtime: about 30 s.
"""
import itertools
import math
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords  # noqa: E402
from o026gy_parity_law import divide  # noqa: E402
from o026hp_doubled_angle import mulf, val_frac  # noqa: E402


def claim_1():
    for i in range(-150, 150):
        t = i * 0.0101 + 1e-4
        g = math.log(abs(math.tan(math.pi / 4 + t / 2)))
        assert abs(g - math.atanh(math.sin(t))) < 1e-9 and abs(g - math.asinh(math.tan(t))) < 1e-9
        assert abs(math.log(abs(math.tan(math.pi / 4 + t))) + math.log(abs(math.tan(math.pi / 4 - t)))) < 1e-9


def claim_2():
    worst = 0
    for i in range(1, 199):
        t = i * math.pi / 200 + 0.003
        s = -2 * sum(math.cos(2 * k * t) / k for k in range(1, 4000, 2))
        worst = max(worst, abs(s - math.log(abs(math.tan(t)))))
    assert worst < 5e-2, worst
    return worst


def log1p(C, u, K=14):
    one = [Fraction(1)] + [Fraction(0)] * (C.n - 1)
    out = [Fraction(0)] * C.n
    uk = one[:]
    for k in range(1, K):
        uk = mulf(C, uk, u)
        out = [l + Fraction((-1) ** (k + 1), k) * c for l, c in zip(out, uk)]
    return out


def artanh(C, x, K=14):
    out = [Fraction(0)] * C.n
    xk = x[:]
    x2 = mulf(C, x, x)
    for k in range(K):
        out = [o + Fraction(1, 2 * k + 1) * c for o, c in zip(out, xk)]
        xk = mulf(C, xk, x2)
    return out


def claim_3():
    n = 32
    C = Cyc(n)
    d = C.mono(4)
    rng = random.Random(84)
    one = [Fraction(1)] + [Fraction(0)] * (n - 1)
    checked = 0
    for N in (5, 7):
        for _ in range(3):
            while True:
                ks = sorted(rng.sample(range(1, 64, 4), N))
                if len({k % n for k in ks}) == N:
                    break
            q1, q2 = pell_coords(C, ks)
            q2t = C.add(q2, C.scal(N - 1, q1))
            A1, B1 = channels(C, q1)
            A2, B2 = channels(C, q2t)
            T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
            D = C.sub(C.mul(A1, B2), C.mul(A2, B1))
            NZ = C.sub(C.mul(T, T), C.mul(d, C.mul(D, D)))
            Z = C.add(T, C.mul(C.mono(2), D))
            rho2 = divide(C, C.mul(Z, Z), NZ)
            eps = -1 if C.val(T) > C.val(D) else 1
            Theta = log1p(C, [eps * a - b for a, b in zip(rho2, one)])
            small = divide(C, T, C.mul(C.mono(2), D)) if eps == -1 else divide(C, C.mul(C.mono(2), D), T)
            twice = [2 * a for a in artanh(C, small)]
            vT = val_frac(C, Theta)
            assert val_frac(C, twice) == vT and val_frac(C, [a - b for a, b in zip(Theta, twice)]) > 3 * vT, ks
            checked += 1
    return checked


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) log tan(pi/4 + t/2) = artanh(sin t) = asinh(tan t): Mercator; log|tan| odd about the hole, period halved, log W = -log V")
    print(f"(2) log|tan theta| = -2 sum_(k odd) cos(2k theta)/k, unit coefficients, frequencies 2 mod 4 (max error {claim_2():.2e})")
    print(f"(3) Theta = 2 artanh(small chart) exactly 2-adically on {claim_3()} configurations: the two rapidities glue without the i pi/2 jump")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
