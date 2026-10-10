"""o026if -- exploring the oscilloscope: the envelope is the product formula on screen, and it is carried by the unit, not the chords
(framework section 90).

Claims.
  (1) [X]/[T] correction to o026ie / section 89: the real trace sum_e c_e cos(e theta) does NOT concentrate at the holes in general; its peaks sit
          near the holes for (5,21,29,33,41) and (1,5,13,21,29,49,57), near the axes for (1,5,9,13,17), and in between for (5,13,17,29,33,53,57)
          (level 32).  The real part is also basis-dependent; the honest screen quantity is the envelope |G(theta)|.
  (2) [P]/[T] the product formula on screen: the sum over the odd grid points a of log_2 |sigma_a G| equals v(G) + log_2(odd part of Norm G) exactly
          (eight configurations at level 32, compared with the exact norm of o026hr); for 2-units it is v(G) itself.
  (3) [T] the envelope is anticorrelated with the archimedean Vandermonde of the rotated configuration: the correlation of log|sigma_a G| with
          log|Vand(eta(a * ks))| over odd a is between -0.25 and -0.81 on the eight configurations, and the ratio |G|/|Vand| ranges over several
          orders of magnitude: the certificate is loud where the rotated points cluster, so its archimedean size is carried by the antisymmetric
          unit U (section 59), not by the chords.  An archimedean oscilloscope shows the unit; the depth is in the dead bits.
Runtime: seconds.
"""
import cmath
import itertools
import math
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hr_global_norms import norm, odd_part  # noqa: E402


def cx(v, a, n):
    return sum(c * cmath.exp(2j * math.pi * a * e / (2 * n)) for e, c in enumerate(v))


def claim_1():
    n = 32
    C = Cyc(n)
    out = {}
    for ks in ((5, 21, 29, 33, 41), (1, 5, 9, 13, 17), (1, 5, 13, 21, 29, 49, 57), (5, 13, 17, 29, 33, 53, 57)):
        G = C.G(list(ks))
        ts = [i * 2 * math.pi / 512 for i in range(512)]
        re = [sum(c * math.cos(e * t) for e, c in enumerate(G)) for t in ts]
        peak = ts[max(range(512), key=lambda i: abs(re[i]))] / (math.pi / 4)
        out[ks] = round(peak, 2)
    assert abs(out[(5, 21, 29, 33, 41)] - round(out[(5, 21, 29, 33, 41)])) < 0.2 and round(out[(5, 21, 29, 33, 41)]) % 2 == 1   # hole
    assert round(out[(1, 5, 9, 13, 17)]) % 2 == 0                                                                         # axis
    return out


def claims_23():
    n = 32
    C = Cyc(n)
    rng = random.Random(90)
    corrs = []
    for N in (5, 7):
        for _ in range(4):
            while True:
                ks = sorted(rng.sample(range(1, 64, 4), N))
                if len({k % n for k in ks}) == N:
                    break
            G = C.G(list(ks))
            v, odd, fac, r = odd_part(norm(C, G))
            lg = {a: math.log2(abs(cx(G, a, n))) for a in range(1, 2 * n, 2)}
            total = sum(lg.values())
            assert abs(total - (v + math.log2(odd))) < 1e-6, (ks, total, v, odd)
            lv = {}
            for a in range(1, 2 * n, 2):
                etas = [2 * math.cos(math.pi * a * k / n) for k in ks]
                lv[a] = math.log2(abs(math.prod(etas[i] - etas[j] for i, j in itertools.combinations(range(N), 2))))
            mg, mv = sum(lg.values()) / n, sum(lv.values()) / n
            cov = sum((lg[a] - mg) * (lv[a] - mv) for a in lg)
            corr = cov / math.sqrt(sum((lg[a] - mg) ** 2 for a in lg) * sum((lv[a] - mv) ** 2 for a in lv))
            assert corr < -0.2, (ks, corr)
            corrs.append(round(corr, 2))
    return corrs


if __name__ == "__main__":
    import time

    t0 = time.time()
    print(f"(1) [X] peak of the real trace in units of pi/4: {claim_1()} (holes for some configurations, axes for others)")
    print(f"(2)-(3) sum of log2 |conjugates| = v(G) + log2(odd part) exactly; correlation of the envelope with the rotated Vandermonde: {claims_23()}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
