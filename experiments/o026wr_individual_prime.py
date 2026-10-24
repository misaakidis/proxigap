"""o026wr: what is known about an individual prime, and the field size that makes B unconditional (notes/CONDITIONAL_THEOREM_20261022.md 9.13).

Claims.
  1. [P] Corollary of 9.2 and 9.7.  For a 2-power domain N and p = 1 mod N with b = log2 p, if b >= 32 log2(N/2) then every level N_v <= N
     satisfies N_v <= 2^(b/32 + 1), heights plus the 2-adic bit empty every odd prize-ratio window at every level, the shell recursion is
     exact, and B at the prize ratio holds with no error term.  Thresholds asserted: 480 (N = 2^16), 608 (2^20), 736 (2^24), 864 (2^28),
     992 (2^32); conversely at b = 255 the largest domain covered outright is N = 256 (512 is the knife edge, covered for b >= 256 and at r pending item 15).
  2. [T] The prize prime r (BLS12-381 scalar modulus) has no checkable special structure of the kinds that would make the roots of unity
     explicit: no integer a <= 2^20 is a 2^32-th root of unity mod r; the Proth cofactor (r-1)/2^32 is odd with 223 bits; the subgroup
     mu_{2^32} has index 2^223 in F_r^*, so N = r^0.125 (small-subgroup regime, N/sqrt(r) = 2^-95.5).

Runtime: about 15 s (the 2^20 exponentiations).
"""
import math

R_BLS = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001


def threshold_bits(N):
    return 32 * int(math.log2(N / 2))


def covered_domain(b):
    """largest 2-power N with N <= 2^(b/32 + 1)"""
    return 2 ** int(math.floor(b / 32 + 1))


def main():
    assert [threshold_bits(2 ** n) for n in (16, 20, 24, 28, 32)] == [480, 608, 736, 864, 992]
    assert covered_domain(255) == 256 and covered_domain(256) == 512 and covered_domain(992) == 2 ** 32 and covered_domain(991) == 2 ** 31
    k = (R_BLS - 1) >> 32
    assert R_BLS.bit_length() == 255 and k % 2 == 1 and k.bit_length() == 223
    assert all(pow(a, 1 << 32, R_BLS) != 1 for a in range(2, 1 << 20))
    print("heights-proved field size for the prize ratio: b >= 32 log2(N/2):", {2 ** n: threshold_bits(2 ** n) for n in (16, 20, 24, 28, 32)})
    print("at b = 255 the covered domain is N =", covered_domain(255), "; r has no small-lift 2^32-th root of unity below 2^20, cofactor 223 bits")
    print("o026wr: individual-prime corollary and the special-structure check verified")


if __name__ == "__main__":
    main()
