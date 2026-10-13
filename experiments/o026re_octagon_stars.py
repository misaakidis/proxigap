"""o026re -- the Pell products are the vanishing polynomial at the octagon's vertices: the Pell recursion is multiplication by J - eta_i with
J^2 = 2 = (2 cos 45 deg)^2, so the cosine-channel Pell product is prod(sqrt2 - eta_i) = (-1)^N e_N^(-1) V_S(zeta_8) V_S(zeta_8^7) and the sine-channel
one (J'^2 = -2) is prod(sqrt(-2) - y_i) = (-1)^N e_N^(-1) V_S(zeta_8) V_S(zeta_8^3), with V_S(X) = prod(X - x_i); the Pell coordinates are the
elementary symmetric functions of the cosines (sines) weighted by powers of 2 (-2), one turn per step; and every chord from an odd octagon
vertex to a chiral point has depth exactly one, so the stars' depths are universal and the certificate is cancellation among their
directions (fold calculus section XXI).

Setting.  Z[zeta_2n] via Cyc(n), level units.  pell(alph, sign): (a, b) <- (b - v a, 2 sign a - v b) from (0, 1); the cosine channel uses
alph = eta, sign = +1, the sine channel alph = y, sign = -1 (o026nl).  In Z[zeta_2n], sqrt2 = zeta_8 + zeta_8^(-1) and sqrt(-2) = zeta_8 - zeta_8^(-1)
with zeta_8 = zeta_2n^(n/4).  The identities hold only at the sampling point: on the ray eta_8^2 = 2 + eta(i), and eta(i) vanishes only there.

Claims (orbit (1, 5, 9, 17, 33, 37, 49), six random chiral 7-sets at 64, two at 128).
  (1) [P] sqrt2^2 = 2, sqrt(-2)^2 = -2 in the ring; b + a sqrt2 = (-1)^N e_N^(-1) V_S(zeta_8) V_S(zeta_8^(-1)) and
          b' + a' sqrt(-2) = (-1)^N e_N^(-1) V_S(zeta_8) V_S(zeta_8^3) for the recursion outputs (a, b), (a', b').
  (2) [P] Witt reading: with V_eta(X) = prod(X - eta_i) = sum (-1)^(N-m) e_(N-m) X^m and J^2 = 2,
          a = (-1)^(N-1) sum_j 2^j e_(N-1-2j)(eta),  b = (-1)^N sum_j 2^j e_(N-2j)(eta),
          and in the sine channel (J'^2 = -2) the same with (-2)^j and e(y).  Modulo 2 the Pell coordinates are e_N and e_(N-1) of the
          cosines, and each further turn brings in the elementary symmetric function two steps down.
  (3) [T] for every chiral point and every odd u, v(zeta_8^u - x_i) = 1 (level units), so v(V_S(zeta_8^u)) = N exactly and the depth of each
          Pell product is 2N - v(e_N) = 2N: the stars' lengths are universal; only their directions carry the configuration.
Runtime: about 1 s.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def pell_ab(C, alph, sign):
    a, b = [0] * C.n, C.mono(0)
    for v in alph:
        a, b = C.sub(b, C.mul(v, a)), C.sub(C.scal(2 * sign, a), C.mul(v, b))
    return a, b


def esym(C, vs):
    N = len(vs)
    e = [C.mono(0)] + [[0] * C.n for _ in range(N)]
    for v in vs:
        for r in range(N, 0, -1):
            e[r] = C.add(e[r], C.mul(v, e[r - 1]))
    return e


def vanishing_at(C, ks, u):
    V = C.mono(0)
    for k in ks:
        V = C.mul(V, C.sub(C.mono(u * C.n // 4), C.mono(k)))
    return V


def check(C, ks):
    n, N = C.n, len(ks)
    one = C.mono(0)
    r2, rm2 = C.add(C.mono(n // 4), C.mono(-n // 4)), C.sub(C.mono(n // 4), C.mono(-n // 4))
    assert C.mul(r2, r2) == C.scal(2, one) and C.mul(rm2, rm2) == C.scal(-2, one)
    eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    y = [C.sub(C.mono(k), C.mono(-k)) for k in ks]
    a, b = pell_ab(C, eta, 1)
    a2, b2 = pell_ab(C, y, -1)
    eNinv = C.mono(-sum(ks))
    s = (-1) ** N
    assert C.add(b, C.mul(a, r2)) == C.scal(s, C.mul(eNinv, C.mul(vanishing_at(C, ks, 1), vanishing_at(C, ks, -1))))
    assert C.add(b2, C.mul(a2, rm2)) == C.scal(s, C.mul(eNinv, C.mul(vanishing_at(C, ks, 1), vanishing_at(C, ks, 3))))
    e, ey = esym(C, eta), esym(C, y)
    A = [0] * n
    B = [0] * n
    A2 = [0] * n
    B2 = [0] * n
    for j in range(N // 2 + 1):
        if N - 2 * j >= 0:
            A = C.add(A, C.scal(s * 2 ** j, e[N - 2 * j]))
            A2 = C.add(A2, C.scal(s * (-2) ** j, ey[N - 2 * j]))
        if N - 1 - 2 * j >= 0:
            B = C.add(B, C.scal(-s * 2 ** j, e[N - 1 - 2 * j]))
            B2 = C.add(B2, C.scal(-s * (-2) ** j, ey[N - 1 - 2 * j]))
    assert a == B and b == A and a2 == B2 and b2 == A2, ks
    for k in ks:
        for u in (1, 3, 5, 7):
            assert C.val(C.sub(C.mono(u * n // 4), C.mono(k))) == 1
    for u in (1, 3, 5, 7):
        assert C.val(vanishing_at(C, ks, u)) == N
    assert C.val(C.add(b, C.mul(a, r2))) == 2 * N and C.val(C.add(b2, C.mul(a2, rm2))) == 2 * N
    return True


def run():
    rng = random.Random(226)
    C64 = Cyc(64)
    sets64 = [[1, 5, 9, 17, 33, 37, 49]] + [sorted(rng.sample(range(1, 128, 4), 7)) for _ in range(6)]
    for ks in sets64:
        check(C64, ks)
    C128 = Cyc(128)
    for ks in [sorted(rng.sample(range(1, 256, 4), 7)) for _ in range(2)]:
        check(C128, ks)
    return len(sets64) + 2


if __name__ == "__main__":
    t0 = time.time()
    print(f"(1)-(3) Pell products = V_S at the odd octagon vertices, Witt reading in elementary symmetric functions, star depths universal: {run()} configurations")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
