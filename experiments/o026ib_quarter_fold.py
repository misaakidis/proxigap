"""o026ib -- the dihedral symmetry of the glued wave, the chiral orbit folded into a quarter, and the integrals of the quarter (framework section 86).

Claims.
  (1) [P]/[T] the symmetries of the glued wave W form the dihedral group of the square (order 8): the quarter turn k -> k + n/2 preserves the
          chiral orbit (n/2 = 0 mod 4), the mirrors k -> -k and k -> n/2 - k send it to the anti-chiral orbit (k = 3 mod 4).  Hence the plot folds into
          an eighth [0, pi/4] (all eight symmetries), but the chiral orbit folds only into a quarter [0, pi/2): it is the union of the four quarter-turn
          rotations of its n/8 points in [0, pi/2), and its mirror image is the other chirality (levels 32, 64, 128).
  (2) [P] classical / [T] (mpmath, 40 digits): the integrals over the quarter are exact:
              int_0^{pi/2} W = log 2    (int_0^{pi/4} tan = log(2)/2: the area of one tooth is one e-folding, one turn),
              int_0^{pi/2} W^2 = 2 - pi/2    (Parseval with the Leibniz coefficients of o026hk),
              int_0^{pi/4} log tan = -G, Catalan's constant (the log chart of o026hy over the eighth).
  (3) [P] classical (Cauchy) / [T]: the orbit sums are exact: sum over chiral k of W(k pi/n) = 0 (quarter-turn antisymmetry), and
              sum over chiral k of cot^2(k pi/n) = sum over chiral k of tan^2(k pi/n) = n (n - 2) / 4,
          from Cauchy's identity sum_{k=1}^{m-1} cot^2(k pi/m) = (m-1)(m-2)/3 by removing the even k and halving by the mirror; n <= 128.  The
          quarter Riemann sum of W over the chiral points is within 0.02 of (n/4pi) log 2.
Runtime: seconds.
"""
import math
import sys

from mpmath import catalan, cot, log, mp, mpf, pi, quad, tan

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026hk_fold_wave import W  # noqa: E402

mp.dps = 40


def claim_1():
    for n in (32, 64, 128):
        chiral = {k % (2 * n) for k in range(1, 2 * n, 4)}
        anti = {k % (2 * n) for k in range(3, 2 * n, 4)}
        assert {(k + n // 2) % (2 * n) for k in chiral} == chiral
        assert {(-k) % (2 * n) for k in chiral} == anti and {(n // 2 - k) % (2 * n) for k in chiral} == anti
        quarter = [k for k in sorted(chiral) if k < n // 2]
        assert len(quarter) == n // 8 and {(k + j * n // 2) % (2 * n) for k in quarter for j in range(4)} == chiral
        eighth = [k for k in quarter if k < n // 4]
        assert len(eighth) == n // 16 and {(k + j * n // 2) % (2 * n) for k in eighth for j in range(4)} != chiral


def claim_2():
    I1 = quad(lambda t: tan(t), [0, pi / 4]) + quad(lambda t: cot(t), [pi / 4, pi / 2])
    I2 = quad(lambda t: tan(t) ** 2, [0, pi / 4]) + quad(lambda t: cot(t) ** 2, [pi / 4, pi / 2])
    I3 = quad(lambda t: log(tan(t)), [0, pi / 4])
    assert abs(I1 - log(2)) < mpf(10) ** -30 and abs(I2 - (2 - pi / 2)) < mpf(10) ** -30 and abs(I3 + catalan) < mpf(10) ** -30
    assert abs(quad(lambda t: tan(t), [0, pi / 4]) - log(2) / 2) < mpf(10) ** -30


def claim_3():
    for n in (16, 32, 64, 128):
        ks = list(range(1, 2 * n, 4))
        assert abs(sum(W(k * math.pi / n) for k in ks)) < 1e-12
        sc = sum(cot(mpf(k) * pi / n) ** 2 for k in ks)
        st = sum(tan(mpf(k) * pi / n) ** 2 for k in ks)
        assert abs(sc - n * (n - 2) // 4) < mpf(10) ** -25 and abs(st - n * (n - 2) // 4) < mpf(10) ** -25, (n, sc)
        m = n
        full = sum(cot(mpf(k) * pi / m) ** 2 for k in range(1, m))
        assert abs(full - (m - 1) * (m - 2) / mpf(3)) < mpf(10) ** -25
        q = sum(W(k * math.pi / n) for k in ks if k < n // 2)
        assert abs(q - n / (4 * math.pi) * math.log(2)) < 0.02


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) D4 symmetry: quarter turns preserve chirality, mirrors reverse it; the chiral orbit folds into a quarter (4 rotations of its n/8 points), not an eighth")
    claim_2()
    print("(2) int_0^{pi/2} W = log 2, int_0^{pi/2} W^2 = 2 - pi/2, int_0^{pi/4} log tan = -Catalan (40 digits)")
    claim_3()
    print("(3) sum_chiral W = 0; sum_chiral cot^2 = sum_chiral tan^2 = n(n-2)/4 (Cauchy on the chiral orbit), n <= 128; quarter Riemann sum ~ (n/4pi) log 2")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
