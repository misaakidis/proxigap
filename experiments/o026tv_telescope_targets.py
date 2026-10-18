"""o026tv -- one fold and telescope: the per-level targets of a closing proof for one-class lines (framework section 394).
Monomial pencil of offset 2^14 on mu_n, n = 2^20, k = 2^19, answer rung a = 8193.  By section 392 every witness lies in one stratum: the
level N = n/m at which its agreement set is a union of cosets of mu_m, where it is a pair-poor witness of RS[mu_N, N/2] at rung
r_N = ceil(a/m) = N/128 + 1 (r_N - 1 minors).  Levels 64 and 128 are counted (2^124.15); the levels N >= 256 are the field half.

Claims.
  (1) [P] rotation.  At level N the pencil has offset l_N = 2^14/m = N/64, so rotation by c in mu_(l_N) fixes the ratio (section 341), and it
          acts freely on the error sets, whose size N/2 - r_N = 63N/128 - 1 is odd: every ratio of level N comes from at least N/64
          configurations, 4 at level 256.
  (2) [P arithmetic] what the field half needs at each level.  With remainders 2^124.94 (BN254) and 2^126.62 (BLS12-381) and the split
          2^-(log2 N - 7) of them to level N, level N may carry at most N/64 * 2^-(log2 N - 7) * remainder witness configurations, i.e.
          2^125.94 / 2^127.62 at level 256 (BN254 / BLS12-381), against |S_N| <= C(N, N/2 - r_N) configurations: 2^251.57 at level 256.
  (3) [P that it suffices; C as a statement] the square-root lemma.  If each window minor, on the zero set Z_j of the previous ones,
          has every fibre of size at most 2^c |Z_j|^(1/2), then after j minors log2|Z_j| <= log2|S_N|/2^j + 2c, and the targets of (2) are
          met at every level N >= 256 using j_N = ceil(log2(N/126)) <= 14 of its N/128 minors (c up to 8; the rotation factor N/64
          and the share 2^-(log2 N - 7) cancel, so every level may carry 2^(remainder + 1)); at level 256 one minor suffices if c <= 0.15
          (BN254) / 1.83 (BLS12-381), and both of its minors leave 2^63.0 / 2^64.7 room.  This is section 367's square-root bound, needed
          once per level and uniformly in N, rather than a statement about the full window.
  (4) [P arithmetic] sign-layer anti-concentration cannot supply (2) at level 256: per class pattern (pairs P, singles S, s <= 125)
          the witnesses are a subset of the 2^s sign patterns, so the needed average witness probability 2^-125.63 (BN254) is
          within 2^0.63 of the smallest nonzero value 2^-s >= 2^-125, while Littlewood-Offord and Halasz bounds are polynomial in 1/s;
          the statement has to be that almost every pattern has no witness at all.
Runtime: under a second.
"""
import math


def lg_binom(a, b):
    return (math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)) / math.log(2)


n, a = 2 ** 20, 8193
REM = {"BN254": 124.94, "BLS12-381": 126.62}


def levels():
    out = []
    for j in range(12, -1, -1):                     # m = 4096 .. 1, N = 256 .. 2^20
        m = 2 ** j
        N = n // m
        r = -(-a // m)
        assert r == N // 128 + 1
        errors = N // 2 - r
        assert errors % 2 == 1                       # odd error sets: rotation by mu_(N/64) acts freely
        ell = 2 ** 14 // m
        assert ell == N // 64
        out.append((N, r, errors, ell, lg_binom(N, errors)))
    return out


def check():
    L = levels()
    assert L[0][:4] == (256, 3, 125, 4) and abs(L[0][4] - 251.57) < 0.01
    for name, rem in REM.items():
        print(f"{name}: remainder 2^{rem}")
        for N, r, errors, ell, lS in L:
            share = -(math.log2(N) - 7)
            target = math.log2(ell) + share + rem      # witness configurations allowed at level N
            for c in (0.0, 8.0):
                j = next(j for j in range(0, 64) if lS / 2 ** j + 2 * c * (1 - 2 ** -j) <= target)
                assert j <= r - 1 and j <= 14 and abs(target - (rem + 1)) < 1e-9, (N, c, j, r)
                if c == 0:
                    assert j == math.ceil(math.log2(lS / (rem + 1))), (N, j)
                if N in (256, 512, 2 ** 20):
                    print(f"  N = {N:7d}: rung {r:4d} ({r - 1} minors), |S| <= 2^{lS:.1f}, allowed 2^{target:.2f}, "
                          f"square roots needed j = {j} (c = {c:.0f})")
        t256 = math.log2(4) - 1 + rem
        c1 = t256 - L[0][4] / 2                        # one square root at level 256: 2^c * 2^(lS/2) <= 2^t256
        both = L[0][4] / 4 + 3 * 0                     # two square roots with c = 0
        print(f"  level 256: one minor suffices iff c <= {c1:.2f}; two minors leave 2^{t256 - both:.1f} room")
    assert abs((math.log2(4) - 1 + REM["BN254"]) - L[0][4] / 2 - 0.15) < 0.01
    assert abs((math.log2(4) - 1 + REM["BLS12-381"]) - L[0][4] / 2 - 1.83) < 0.01
    # (4) sign-layer arithmetic at level 256, BN254
    need = (math.log2(4) - 1 + REM["BN254"]) - L[0][4]
    assert abs(need + 125.63) < 0.01 and need - (-125) < 0.64
    print(f"(4) needed average witness probability per pattern 2^{need:.2f}, smallest nonzero value 2^-s >= 2^-125")


if __name__ == "__main__":
    check()
    print("all claims hold")
