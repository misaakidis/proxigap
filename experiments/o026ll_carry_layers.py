"""o026ll -- where the digit is added and which carries cause the conflicts: Kummer layers, the carry-free committee sum, and the Hilbert
split of the certificate into carry layers (framework section 165).

Claims.
  (1) [P] Kummer.  x^k = sum_j C(k, j) pi^j and v_2 C(k, j) is the number of carries when j and k - j are added in binary, so each term sits at
          depth j + n * (carries): one carry is one full turn, i.e. one more binary digit.  A collision of two equal leading terms is 1 + 1 = 2 =
          -pi^n / E(pi), E = 1 + pi^(n/2) mod 2 (section 148): its carry lands one turn deeper, with an echo half a turn further.  Checked for k < 512.
  (2) [T] the committee sum never meets a carry.  The carry-free skeleton (F_2[[pi]], section 156) equals the true one for nine points on 80 random
          configurations at level 64 plus the extremal one, and on 30 at level 128 plus two extremal ones, including skeletons beyond 3n/4 and,
          for the dilated nine-point family, beyond a full turn (152 at 128).  Colliding twin committees carry opposite Vandermonde signs and
          subtract (T - T, no carry), which is what characteristic 2 sees.
  (3) [T] the certificate is one Hilbert carry down.  With delta = i xi - i eta = -2 i / x (section 149) and s = i eta + eps delta, exact dual-number
          expansion splits G = G_c + L + R by the number of Hilbert carries (0, 1, >= 2), with G_c the cosine-only form and L = sum delta_c dG/ds_c.
          At level 64 (Galois orbits with lifts): off equality in the square-wave law (252 samples) L alone leads, v(L) = v(G), G_c is exactly one
          turn deeper (v(G_c) - v(G) = 64, once 72), R is 24 to 62 deeper, and the carry-free model of L/2 (all other carries dropped, lifts as the
          top-bit factor 1 + pi^n) gives v(G) - n exactly.
  (4) [T] all conflicts are carry collisions at equality.  At equality (240 samples) the carry-free model is exact on 162 and wrong on 78; every
          wrong case has a carry in view: on 76, R has risen to the depth of L (v(R) = v(L) < v(G)) and the two cancel; on the other 2 the
          carries inside L itself (the dropped 2a of the Pell recursion and the shear 2(N - 1)) move it.  Off equality there are no conflicts.
Runtime: about 3 min.
"""
import itertools
import random
import sys
from collections import Counter
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026kt_square_waves as sw  # noqa: E402
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import D5, energy  # noqa: E402
from o026ky_lift_law import W_tree  # noqa: E402

sw.M = 700
sw.MASK = (1 << 700) - 1


def v2(x):
    return (x & -x).bit_length() - 1


def carries(a, b):
    c = cnt = 0
    while a or b or c:
        s = (a & 1) + (b & 1) + c
        c = s >> 1
        cnt += c
        a >>= 1
        b >>= 1
    return cnt


def claim_1():
    for k in range(1, 512):
        for j in range(k + 1):
            assert v2(comb(k, j)) == carries(j, k - j)


def claim_2():
    out = Counter()
    for n, trials, extra in ((64, 80, [[1, 9, 17, 25, 29, 33, 41, 49, 57]]),
                             (128, 30, [[1, 13, 29, 33, 61, 65, 93, 97, 125], [2 * k - 1 for k in [1, 9, 17, 25, 29, 33, 41, 49, 57]]])):
        C = Cyc(n)
        rng = random.Random(9 * n)
        for ks in [sorted(rng.sample(range(1, n, 4), 9)) for _ in range(trials)] + extra:
            Emin = min(energy(B, n) for B in itertools.combinations(ks, 5))
            sk = (C.val(D5(C, ks)) - 40 - 2 * Emin) // 2
            assert sw.order(sw.S1flat(ks)) - 20 - Emin == sk, (n, ks)
            out[(n, sk >= 3 * n // 4, sk >= n)] += 1
    assert out[(128, True, True)] >= 1 and out[(64, True, False)] + out[(64, True, True)] >= 1
    return dict(out)


def hflat(ks, n):
    clmul, xpow, order = sw.clmul, sw.xpow, sw.order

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
    I = xpow(n // 2)
    eta = [(xpow(k) ^ xpow(-k), 0) for k in ks]
    s = [(clmul(I, xpow(k) ^ xpow(-k)), clmul(I, xpow(-k))) for k in ks]
    q1, q2 = qs(eta)
    p1, p2 = qs(s)
    return order(da(dm(q2, p1), dm(p2, q1))[1])


def split(C, ks):
    n = C.n

    def dm(u, v):
        return (C.mul(u[0], v[0]), C.add(C.mul(u[0], v[1]), C.mul(u[1], v[0])))

    def da(u, v):
        return (C.add(u[0], v[0]), C.add(u[1], v[1]))

    def ds(u, v):
        return (C.sub(u[0], v[0]), C.sub(u[1], v[1]))

    def dsc(c, u):
        return (C.scal(c, u[0]), C.scal(c, u[1]))
    one, zero = (C.mono(0), [0] * n), ([0] * n, [0] * n)

    def esym(vs, m):
        e = [one] + [zero] * m
        for v in vs:
            for r in range(m, 0, -1):
                e[r] = da(e[r], dm(v, e[r - 1]))
        return e

    def qs(vs):
        a, b = zero, one
        for eta in vs:
            a, b = ds(b, dm(eta, a)), ds(dsc(2, a), dm(eta, b))
        e = esym(vs, 3)
        return da(dm(e[1], a), b), da(dm(e[3], a), dm(e[2], b))
    I = C.mono(n // 2)
    eta = [(C.add(C.mono(k), C.mono(-k)), [0] * n) for k in ks]
    s = [(C.mul(I, C.add(C.mono(k), C.mono(-k))), C.mul(I, C.scal(-2, C.mono(-k)))) for k in ks]
    q1, q2 = qs(eta)
    p1, p2 = qs(s)
    Gc, L = da(da(dm(q2, p1), dm(p2, q1)), dsc(2 * (len(ks) - 1), dm(q1, p1)))
    G = C.G(ks)
    R = C.sub(C.sub(G, Gc), L)
    return C.val(G), C.val(Gc), C.val(L), C.val(R)


def claims_3_4():
    n, C = 64, Cyc(64)
    reps = set()
    for cls in itertools.combinations(range(1, n, 4), 7):
        reps.add(min(tuple(sorted((a * k) % n for k in cls)) for a in range(1, n, 4)))
    rng = random.Random(5)
    off = eq_ok = eq_bad = bad_collide = bad_inner = 0
    for ks in sorted(reps):
        Emin = min(energy(B, n) for B in itertools.combinations(ks, 5))
        sk = (C.val(D5(C, list(ks))) - 40 - 2 * Emin) // 2
        eq = sk == W_tree(list(ks), n) - 4
        if not eq and rng.random() > 0.1:
            continue
        for bits in [(0,) * 7] + [tuple(rng.randint(0, 1) for _ in range(7)) for _ in range(3)]:
            cfg = [k + n * b for k, b in zip(ks, bits)]
            vG, vGc, vL, vR = split(C, cfg)
            vh = hflat(cfg, n)
            if not eq:
                assert vL == vG and vGc - vG in (64, 72) and vR - vG >= 24 and vh == vG - n, (cfg, vG, vGc, vL, vR, vh)
                off += 1
            elif vh == vG - n:
                eq_ok += 1
            else:
                eq_bad += 1
                if vR < vG and vL == vR:
                    bad_collide += 1
                else:
                    assert vh != vL - n, cfg
                    bad_inner += 1
    assert (off, eq_ok, eq_bad, bad_collide, bad_inner) == (252, 162, 78, 76, 2), (off, eq_ok, eq_bad, bad_collide, bad_inner)
    return off, eq_ok, eq_bad, bad_collide, bad_inner


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) Kummer: v2 C(k, j) = carries(j, k - j) for k < 512: one carry = one turn")
    print(f"(2) committee sum carry-free for nine points, (level, sk >= 3n/4, sk >= n): {claim_2()}")
    off, ok, bad, col, inner = claims_3_4()
    print(f"(3) off equality: L leads, G_c one turn deeper, carry-free L exact on {off}; (4) at equality exact on {ok}, conflicts {bad}: "
          f"{col} collisions of the second Hilbert carry with L, {inner} from carries inside L")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
