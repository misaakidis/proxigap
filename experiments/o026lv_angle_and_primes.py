"""o026lv -- the angle formula and the primes: the certificate is the distance of the fold-plane angle from a right angle, at every prime
(framework section 170).

Setting (sections 25, 47, 49; o026gv).  Fold plane Q(zeta_n) over Q(zeta_(n/2)), x = A + zeta_n B, half turn sigma: zeta_n -> -zeta_n.  With the
Pell coordinates q1, q2~ = q2 + (N - 1) q1, put z = q2~ sigma(q1) (the Pell product) and rho = z / sigma(z) (norm one: the angle).

Claims.
  (1) [P] the angle formula.  z = T + zeta_n D with T = <q1, q2~> (the certificate leg) and D = A1 B2 - A2 B1 (the anti-certificate), so
          rho = (T + zeta_n D)/(T - zeta_n D) = (1 + zeta_n t)/(1 - zeta_n t) with t = tan(phi) = D/T, and
              G = u (z + sigma z) = u sigma(z) (rho + 1),   u a root of unity:
          the certificate is sigma(z) times the distance of the angle from a right angle (rho = -1).  Exact on 10 configurations at level 64.
  (2) [P] / [T] at the primes p = 1 mod 2n the fold plane splits and rho mod P lies in F_p^*; whenever sigma(z) is a P-unit, G = 0 mod P iff
          rho = -1 mod P: an accident at P is the angle hitting the unique element of order 2.  On 3000 configurations at level 64 and the primes
          257, 641, 769, 1153, 3329, 7681, 12289 the equivalence holds without exception, accidents occur at a rate compatible with 1/(p - 1) (the
          fair darts of section 128), and the share of rho in the 2-Sylow subgroup matches 1/(odd part of p - 1): the angle is equidistributed.
  (3) [T] the fold is not a map on angles at p: rho(X^2) / rho(X)^2 mod 641 is a 2n-th root of unity on about the random share of
          configurations only.  The doubling of the angle is a 2-adic (leading order) phenomenon, sections 151, 169.
  (4) [D] at 2, v(rho + 1) = v(G) - v(z) = n + (excess over the tie, section 49): the depth is the 2-adic distance to the right angle.  Since
          rho + 1 = 2T / sigma(z), the product formula shares the archimedean size of N(T) between the 2-adic depth and the accident primes.
Runtime: about 1 min.
"""
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords, sigma  # noqa: E402


def angle_data(C, ks):
    N = len(ks)
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    z = C.mul(q2t, sigma(C, q1))
    return q1, q2t, z, sigma(C, z)


def red(v, r, p):
    s, pw = 0, 1
    for c in v:
        s = (s + c * pw) % p
        pw = pw * r % p
    return s


def prim_root(p):
    fac = [q for q in range(2, p) if (p - 1) % q == 0 and all(q % s for s in range(2, int(q ** 0.5) + 1))]
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in fac))


def claim_1():
    n, C = 64, Cyc(64)
    d = C.mono(4)
    rng = random.Random(1)
    for _ in range(10):
        ks = [k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7)]
        q1, q2t, z, sz = angle_data(C, ks)
        A1, B1 = channels(C, q1)
        A2, B2 = channels(C, q2t)
        T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
        D = C.sub(C.mul(A1, B2), C.mul(A2, B1))
        Az, Bz = channels(C, z)
        assert Az == T and (Bz == D or Bz == C.scal(-1, D)), ks
        G, T2 = C.G(ks), C.add(z, sz)
        assert any(C.val(C.sub(G, C.scal(sgn, C.mul(C.mono(e), T2)))) is None for e in range(2 * n) for sgn in (1, -1)), ks


def claims_2_3():
    n, C, C2 = 64, Cyc(64), Cyc(32)
    rng = random.Random(7)
    samples = [[k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7)] for _ in range(3000)]
    pre = [angle_data(C, ks)[2:] + (C.G(ks),) for ks in samples]
    out = {}
    for p in (257, 641, 769, 1153, 3329, 7681, 12289):
        r = pow(prim_root(p), (p - 1) // (2 * n), p)
        two = (p - 1) & -(p - 1)
        odd = (p - 1) // two
        acc = insyl = tot = 0
        for z, sz, G in pre:
            a, b = red(z, r, p), red(sz, r, p)
            if b == 0:
                continue
            rho = a * pow(b, p - 2, p) % p
            assert (red(G, r, p) == 0) == (rho == p - 1)
            tot += 1
            acc += rho == p - 1
            insyl += pow(rho, two, p) == 1
        expect = tot / (p - 1)
        assert acc <= 3 * expect + 6
        assert abs(insyl / tot - 1 / odd) < 0.03, (p, insyl / tot, 1 / odd)
        out[p] = (acc, round(expect, 1), round(insyl / tot, 3), round(1 / odd, 3))
    p = 641
    r = pow(prim_root(p), (p - 1) // (2 * n), p)
    r2 = r * r % p
    hit = tot = 0
    for ks in samples[:300]:
        _, _, z, sz = angle_data(C, ks)
        _, _, z2, sz2 = angle_data(C2, [k % 64 for k in ks])
        a, b, c, d = red(z, r, p), red(sz, r, p), red(z2, r2, p), red(sz2, r2, p)
        if 0 in (a, b, c, d):
            continue
        ratio = (c * pow(d, p - 2, p)) * pow(a * pow(b, p - 2, p) % p, 2 * (p - 2), p) % p
        tot += 1
        hit += pow(ratio, 2 * n, p) == 1
    assert hit / tot < 0.4, hit / tot
    out["fold/angle^2 is a 2n-th root mod 641"] = round(hit / tot, 3)
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) z = T + zeta_n D, rho = (1 + zeta_n t)/(1 - zeta_n t), G = u sigma(z) (rho + 1) exactly")
    print(f"(2)(3) p: (accidents, expected (p-1)^-1 share, rho in 2-Sylow, random): {claims_2_3()}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
