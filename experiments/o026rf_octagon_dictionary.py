"""o026rf -- the octagon dictionary: negatives re-root a chord at the opposite vertex, fractions (inverses) at the mirror vertex, the two stars
agree modulo 2 (which is why the certificate is the half of their difference), the octagon's own lengths sqrt2, sqrt(-2), 1 + i are half
turns and 1 - zeta_8 a quarter turn, the uniformiser of the next octave is the square root of the current one, and at the moduli 2^m -/+ 1 the
number 2 is a root of unity so the turn axis closes into a polygon (fold calculus section XXII).

Claims.
  (1) [P] negatives: zeta_8^u - (-x) = -(zeta_8^(u+4) - x); hence for a lift pattern A, V_(S^A)(zeta_8^u) = (-1)^|A| prod_(i not in A)(zeta_8^u - x_i)
          prod_(i in A)(zeta_8^(u+4) - x_i): checked on the sixteen lift patterns of the orbit at 64 for u = 1, 3.
  (2) [P] fractions: V_(1/S)(zeta_8^u) = (-1)^N zeta_8^(uN) e_N^(-1) V_S(zeta_8^(-u)): inversion sends the vertex to its mirror image.
  (3) [P] the two stars agree modulo 2 (zeta_8^3 and zeta_8^7 are antipodal), so W is even; W = q2 m1 - q1 m2 + 2(N-1) q1 m1 and
          G = i^N W (the Cyc normalisation), checked on the orbit and random sets.
  (4) [P] lengths: v(sqrt2) = v(sqrt(-2)) = v(1 + i) = n/2, v(1 - zeta_8) = n/4, v(2) = n, v(4) = 2n; (1 + pi_2n)^2 = 1 + pi_n across octaves.
  (5) [P] moduli: ord(2 mod 2^m - 1) = m and ord(2 mod 2^m + 1) = 2m with 2^m = -1; sqrt2 exists modulo the Fermat primes 17 and 257
          (p = 1 mod 8); the KoalaBear prime 2^31 - 2^24 + 1 contains the 2^24-gon (an element of order exactly 2^24).
Runtime: about 1 s.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026re_octagon_stars import pell_ab, vanishing_at  # noqa: E402


def esym_vals(C, vs):
    N = len(vs)
    e = [C.mono(0)] + [[0] * C.n for _ in range(N)]
    for v in vs:
        for r in range(N, 0, -1):
            e[r] = C.add(e[r], C.mul(v, e[r - 1]))
    return e


def claim_1_2(C, base):
    n, N = C.n, len(base)
    q = n // 4  # zeta_8 = zeta_2n^q
    for u in (1, 3):
        for x in base:
            assert C.sub(C.mono(u * q), C.mono(x + n)) == C.scal(-1, C.sub(C.mono((u + 4) * q), C.mono(x)))
        for lifts in itertools.product((0, 1), repeat=4):
            A = [i for i in range(3, 7) if lifts[i - 3]]
            ks = [k + n * (1 if i in A else 0) for i, k in enumerate(base)]
            pred = C.mono(0)
            for i, k in enumerate(base):
                pred = C.mul(pred, C.sub(C.mono((u + (4 if i in A else 0)) * q), C.mono(k)))
            assert vanishing_at(C, ks, u) == C.scal((-1) ** len(A), pred)
        inv = [-k for k in base]
        lhs = vanishing_at(C, inv, u)
        rhs = C.scal((-1) ** N, C.mul(C.mono(u * q * N), C.mul(C.mono(-sum(base)), vanishing_at(C, base, -u))))
        assert lhs == rhs
    return True


def claim_3(C, ks):
    n, N = C.n, len(ks)
    eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    y = [C.sub(C.mono(k), C.mono(-k)) for k in ks]
    a, b = pell_ab(C, eta, 1)
    a2, b2 = pell_ab(C, y, -1)
    r2, rm2 = C.add(C.mono(n // 4), C.mono(-n // 4)), C.sub(C.mono(n // 4), C.mono(-n // 4))
    diff = C.sub(C.add(b, C.mul(a, r2)), C.add(b2, C.mul(a2, rm2)))
    assert all(c % 2 == 0 for c in diff)
    e, ey = esym_vals(C, eta), esym_vals(C, y)
    q1, q2 = C.add(C.mul(e[1], a), b), C.add(C.mul(e[3], a), C.mul(e[2], b))
    m1, m2 = C.add(C.mul(ey[1], a2), b2), C.add(C.mul(ey[3], a2), C.mul(ey[2], b2))
    W = C.add(C.sub(C.mul(q2, m1), C.mul(q1, m2)), C.scal(2 * (N - 1), C.mul(q1, m1)))
    assert all(c % 2 == 0 for c in W)
    iN = C.mono((n // 2) * N)
    assert C.G(ks) == C.mul(iN, W)
    return True


def claim_4():
    C, n = Cyc(64), 64
    one = C.mono(0)
    r2, rm2 = C.add(C.mono(16), C.mono(-16)), C.sub(C.mono(16), C.mono(-16))
    assert C.val(r2) == n // 2 and C.val(rm2) == n // 2 and C.val(C.add(one, C.mono(32))) == n // 2
    assert C.val(C.sub(one, C.mono(16))) == n // 4 and C.val(C.scal(2, one)) == n and C.val(C.scal(4, one)) == 2 * n
    C2 = Cyc(128)
    assert C2.mul(C2.mono(1), C2.mono(1)) == C2.mono(2)  # (1 + pi_128)^2 = 1 + pi_64 in Z[zeta_256]
    return True


def claim_5():
    for m in (3, 5, 7, 13, 31):
        p = 2 ** m - 1
        assert min(t for t in range(1, 4 * m) if pow(2, t, p) == 1) == m
    for m in (1, 2, 4, 8, 16):
        p = 2 ** m + 1
        assert pow(2, m, p) == p - 1 and min(t for t in range(1, 4 * m + 1) if pow(2, t, p) == 1) == 2 * m
    for p in (17, 257):
        assert any(x * x % p == 2 for x in range(p))
    p = 2 ** 31 - 2 ** 24 + 1
    assert (p - 1) % 2 ** 24 == 0
    g = next(pow(h, (p - 1) // 2 ** 24, p) for h in range(2, 100) if pow(h, (p - 1) // 2, p) == p - 1)
    assert pow(g, 2 ** 24, p) == 1 and pow(g, 2 ** 23, p) != 1
    return True


if __name__ == "__main__":
    t0 = time.time()
    C = Cyc(64)
    base = [1, 5, 9, 17, 33, 37, 49]
    claim_1_2(C, base)
    rng = random.Random(227)
    for ks in [base] + [sorted(rng.sample(range(1, 128, 4), 7)) for _ in range(4)]:
        claim_3(C, ks)
    claim_4()
    claim_5()
    print("(1)-(5) octagon dictionary: opposite vertex, mirror vertex, stars = mod 2 and W = det + sign term with G = i^N W, lengths, octaves, moduli 2^m -/+ 1")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
