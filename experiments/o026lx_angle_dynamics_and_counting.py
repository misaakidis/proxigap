"""o026lx -- where the angle leads: at 2 it is a one-carry object with a logistic fold dynamics, at the prize primes it is equidistributed
with square-root cancellation in every multiplicative character sum (framework section 171).

Setting: section 170, rho = z / sigma(z), z = T + zeta_n D, G = u sigma(z)(rho + 1).

Claims.
  (1) [P] / [T] at 2 the angle is invisible below one turn.  rho - 1 = 2 zeta_n D / sigma(z) and rho + 1 = 2 T / sigma(z), and v(z) = min(v(T),
          v(D)) (the legs never tie, section 149), so min(v(rho - 1), v(rho + 1)) = n exactly and max = n + |v(T) - v(D)| (the peer's identity of
          section 169).  The nearest 2-power root of unity to rho is always +1 or -1, never a root of higher order: in characteristic 2 the angle is
          1.  Checked on 100 configurations at level 64 against all 64 roots of unity of Q(zeta_n).
  (2) [P] the fold dynamics on the carry.  Writing rho = 1 + 2a, the 2-adic doubling rho -> rho^2 (sections 151, 169) is a -> 2a(1 + a), a
          logistic map over Z_2; an accident is a near -1.
  (3) [T] at the prize primes the angle is a uniform random element of F_p^*.  Over all 11 440 seven-point class sets at level 64 (lift 0),
          for p = 641 and 3329 and every nontrivial character chi of F_p^*, the sums S_chi = sum_X chi(rho(X)) satisfy mean |S_chi|/sqrt(M) ~ 0.9
          (the Rayleigh value sqrt(pi)/2 = 0.886 of a random walk) and max |S_chi|/sqrt(M) < 3 (about sqrt(log p)), with no bias at characters of
          2-power order; the accident count is M/(p - 1) + O(sqrt M).  (Scratch run charsums.py also gives p = 12289: mean 0.89, max 2.81.)
          So the counting half of the prize is a character-sum bound for the angle over configurations in the FFT subgroup.
Runtime: about 3 min.
"""
import cmath
import itertools
import math
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels  # noqa: E402
from o026lv_angle_and_primes import angle_data, prim_root, red  # noqa: E402


def claim_1():
    n, C = 64, Cyc(64)
    d = C.mono(4)
    rng = random.Random(3)
    for _ in range(100):
        ks = [k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7)]
        q1, q2t, z, sz = angle_data(C, ks)
        A1, B1 = channels(C, q1)
        A2, B2 = channels(C, q2t)
        T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
        D = C.sub(C.mul(A1, B2), C.mul(A2, B1))
        vT, vD, vsz = C.val(T), C.val(D), C.val(sz)
        vm, vp = C.val(C.sub(z, sz)) - vsz, C.val(C.add(z, sz)) - vsz
        assert min(vm, vp) == n and max(vm, vp) == n + abs(vT - vD), (ks, vm, vp, vT, vD)
        best = max(range(n), key=lambda j: (C.val(C.sub(z, C.mul(C.mono(2 * j), sz))) or 10 ** 9))
        assert best in (0, n // 2), (ks, best)


def claim_2():
    rng = random.Random(4)
    for _ in range(100):
        a = rng.randint(-10 ** 6, 10 ** 6)
        rho = 1 + 2 * a
        assert rho * rho == 1 + 2 * (2 * a * (1 + a))


def claim_3():
    n, C = 64, Cyc(64)
    zs = [angle_data(C, list(ks))[2:] for ks in itertools.combinations(range(1, n, 4), 7)]
    out = {}
    for p in (641, 3329):
        g = prim_root(p)
        r = pow(g, (p - 1) // (2 * n), p)
        dlog, x = {}, 1
        for k in range(p - 1):
            dlog[x] = k
            x = x * g % p
        ks_ = []
        for z, sz in zs:
            a, b = red(z, r, p), red(sz, r, p)
            if a and b:
                ks_.append(dlog[a * pow(b, p - 2, p) % p])
        M = len(ks_)
        w = [abs(sum(cmath.exp(2j * math.pi * aa * k / (p - 1)) for k in ks_)) / math.sqrt(M) for aa in range(1, p - 1)]
        mean, mx = sum(w) / len(w), max(w)
        two = (p - 1) & -(p - 1)
        w2 = [w[aa - 1] for aa in range(1, p - 1) if two % ((p - 1) // math.gcd(aa, p - 1)) == 0]
        acc = sum(1 for k in ks_ if k == (p - 1) // 2)
        assert 0.8 < mean < 1.0 and mx < 3.2 and max(w2) < 3.2 and abs(acc - M / (p - 1)) < 4 * math.sqrt(M / (p - 1)) + 3, (p, mean, mx, acc)
        out[p] = (M, round(mean, 3), round(mx, 2), round(max(w2), 2), acc, round(M / (p - 1), 1))
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) at 2 the angle is within one turn of both +1 and -1; the nearest 2-power root is always +1 or -1")
    claim_2()
    print("(2) rho = 1 + 2a: rho^2 = 1 + 2 * 2a(1 + a), the logistic fold dynamics on the carry")
    print(f"(3) p: (M, mean |S|/sqrt M, max, max over 2-power-order chars, accidents, expected): {claim_3()}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
