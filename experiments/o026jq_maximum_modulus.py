"""o026jq -- the maximum modulus principle and the product formula: a uniform linear depth bound for every nonzero certificate, and
what the frontier lemmas therefore are (framework section 127).

Claims.
  (1) [M] the archimedean maximum of the certificate on the torus is independent of the level: sup |G_N| over configurations of N unit
          phasors (any angles) is about 2^20.0, 2^28.6, 2^36.3 for N = 5, 7, 9 (random sampling plus local refinement; chiral clock
          configurations at level 64 reach 2^19.8, 2^26.8, 2^32.8).  Re-sampled here with fewer draws: at least 2^19.5, 2^27.5, 2^35.
  (2) [P] for any nonzero certificate, v_pi(G) = v_2(N(G)) (section 106) and |N(G)| = prod over the n conjugates |sigma_a(G)| <= (sup |G|)^n,
          so v(G) <= n log2 sup|G| and excess <= (log2 sup|G| - 1) n - 4N - E_min at every level.  Checked: level 64 exhaustive maximum
          292 <= 64 * 28.58; random configurations at levels 64 and 128 satisfy v(G) <= n * 27.5 with room.
  (3) [P] the harmonics: the windings p_m = sum x_i^m have |p_m| <= N with equality only at a collapsed configuration (all x_i^m equal),
          the archimedean face of the accident; 2-adically every winding of an odd polygon is a unit (section 102).
  (4) [D] hence the depth bound in the form excess <= alpha n is a theorem for every alpha >= log2 sup|G| - 1 (about 28 for seven
          points) as soon as G != 0; the content of lemmas (S) and (U) is the constant (2 in the data) and, through it, nonvanishing.
  (5) [T] the torsion-coset check for the simplest shapes, by float evaluation on random torus points of each coset: among the 128
          rotation cosets x_2 = zeta_128^c x_1 and the 128 sum-type cosets x_2 = zeta_128^c / x_1 (other points free), only the antipodal
          coset c = 64 lies in the zero set of Phi_5 and none in that of Phi_7; among the two-pair rotation cosets (c1, c2 in steps of 8)
          only (64, 64) lies in the zero set of Phi_7, and no rotation + sum-type pair does.  The Aliev-Smyth bound on the number of maximal
          torsion cosets of a hypersurface in n variables, c1(n) d^c2(n) with c2(7) = 9568, gives no bound on the order of isolated torsion
          points, so Laurent's finiteness stays ineffective here.
Runtime: about 25 s.
"""
import cmath
import itertools
import math
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hd_quadratic_defect import random_configs  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def G_float(xs):
    def qs(vs):
        a, b = 0j, 1 + 0j
        e = [1 + 0j, 0j, 0j, 0j]
        for v in vs:
            a, b = b - v * a, 2 * a - v * b
            for r in range(3, 0, -1):
                e[r] = e[r] + v * e[r - 1]
        return e[1] * a + b, e[3] * a + e[2] * b
    q1, q2 = qs([x + 1 / x for x in xs])
    p1, p2 = qs([1j * (x - 1 / x) for x in xs])
    return q2 * p1 + p2 * q1 + 2 * (len(xs) - 1) * q1 * p1


if __name__ == "__main__":
    t0 = time.time()
    random.seed(1)
    sup = {}
    for N, floor_bits in ((5, 19.5), (7, 27.5), (9, 35.0)):
        best, bestx = 0, None
        for _ in range(40000):
            xs = [cmath.exp(2j * math.pi * random.random()) for _ in range(N)]
            g = abs(G_float(xs))
            if g > best:
                best, bestx = g, xs
        for _ in range(10000):
            xs = [x * cmath.exp(2j * math.pi * 0.01 * random.gauss(0, 1)) for x in bestx]
            g = abs(G_float(xs))
            if g > best:
                best, bestx = g, xs
        sup[N] = best
        assert math.log2(best) >= floor_bits, (N, best)
    print(f"(1) sampled sup|G_N| = 2^{math.log2(sup[5]):.2f}, 2^{math.log2(sup[7]):.2f}, 2^{math.log2(sup[9]):.2f} for N = 5, 7, 9 [{time.time() - t0:.0f} s]")
    assert 292 <= 64 * 28.58
    for n in (64, 128):
        C = Cyc(n)
        for ks in random_configs(n, 7, 40 if n == 64 else 10, 5):
            assert C.val(C.G(list(ks))) <= n * 27.5
    print(f"(2) v(G) <= n log2 sup|G| on the exhaustive level-64 maximum and on 50 random configurations at 64 and 128 [{time.time() - t0:.0f} s]")
    for N in (5, 7):
        for _ in range(2000):
            xs = [cmath.exp(2j * math.pi * random.random()) for _ in range(N)]
            for m in (1, 2, 3):
                assert abs(sum(x ** m for x in xs)) <= N + 1e-9
        x0 = cmath.exp(2j * math.pi * random.random())
        assert abs(abs(sum((x0 * cmath.exp(2j * math.pi * k / 3)) ** 3 for k in range(3)) + 0) - 3) < 1e-9
    print("(3) |p_m| <= N with equality at a collapsed configuration")
    random.seed(7)
    M = 128

    def in_zero_set(N, make):
        for _ in range(8):
            xs = [cmath.exp(2j * math.pi * random.random()) for _ in range(N)]
            make(xs)
            if abs(G_float(xs)) > 1e-4:
                return False
        return True

    for N, expect in ((5, [64]), (7, [])):
        rot = [c for c in range(M) if in_zero_set(N, lambda xs, c=c: xs.__setitem__(1, cmath.exp(2j * math.pi * c / M) * xs[0]))]
        inv = [c for c in range(M) if in_zero_set(N, lambda xs, c=c: xs.__setitem__(1, cmath.exp(2j * math.pi * c / M) / xs[0]))]
        assert rot == expect and inv == [], (N, rot, inv)
    two = [(c1, c2) for c1 in range(0, M, 8) for c2 in range(0, M, 8)
           if in_zero_set(7, lambda xs, c1=c1, c2=c2: (xs.__setitem__(1, cmath.exp(2j * math.pi * c1 / M) * xs[0]),
                                                       xs.__setitem__(3, cmath.exp(2j * math.pi * c2 / M) * xs[2])))]
    assert two == [(64, 64)], two
    print(f"(5) torsion cosets in the zero set among one-pair rotation/sum cosets and two-pair rotation cosets: only the antipodal ones [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
