"""o026ws: Fermat primes as the characteristic-zero primes of the tower, and the coprimality structure of a failure's cofactor
(notes/CONDITIONAL_THEOREM_20261022.md 9.14).

Claims.
  1. [P] Let p = 2^(2^k) + 1 be prime and N = 2^(k+1), so mu_N = {+-2^i : i < 2^k}.  For every nonzero pair-free ternary T and every odd m,
     sum_x T(x) x^m = 2 sum_i t_i 2^(im) is nonzero mod p: for odd m, i -> im mod 2^k is a bijection and 2^(im) = (-1)^floor(im/2^k) 2^(im mod 2^k),
     so the sum is a signed binary number with distinct positions below 2^k, of absolute value < p, and a signed binary sum with distinct
     positions vanishes only trivially (its lowest nonzero digit would be even).  Hence nu_p(T) = 0: (U) holds with no accidents at every level.
     Checked exhaustively at p = 257, N = 16 (all 3^8 - 1 vectors, 8 odd frequencies: 0 zeros) and by the inequality sum 2^i < p plus a
     seeded sample at p = 65537, N = 32.
  2. [T] The prize prime r: 2^(2^32) != 1 mod r; the order of 2 mod r has 2-adic valuation 28 and a nontrivial odd part, so 2 is not a
     2-power root of unity mod r (no Fermat structure).
  3. [P]/[T] Cofactor support at conductor 1024.  A failure has (T) = a_W b with N(b) <= 2^264, so every prime of b has norm l^f <= 2^264,
     f = ord_1024(l): 3, 5, 7, 11, 13 (residue degrees 256, 256, 128, 256, 256) are excluded, 17 (f = 64, 261.6 bits), 31, 97, 191, 193
     are admissible; 579 odd primes below 10^5 are admissible in all, 282 of them with residue degree >= 16.

Runtime: about 3 s.
"""
import itertools, math, random

R_BLS = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001


def odd_zeros(p, N, t):
    a, d = 2, N // 2
    return sum(1 for k in range(1, N, 2) if sum(te * pow(a, k * e, p) for e, te in enumerate(t)) % p == 0)


def order(l, m):
    o, x = 1, l % m
    while x != 1:
        x = x * l % m; o += 1
    return o


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def main():
    # 1. Fermat primes
    assert pow(2, 8, 257) == 256 and pow(2, 16, 65537) == 65536
    assert sum(odd_zeros(257, 16, t) for t in itertools.product((-1, 0, 1), repeat=8) if any(t)) == 0
    assert sum(2 ** i for i in range(16)) < 65537
    rng = random.Random(1)
    assert sum(odd_zeros(65537, 32, [rng.choice((-1, 0, 1)) for _ in range(16)]) for _ in range(2000)) == 0
    # 2. the prize prime has no Fermat structure
    assert pow(2, 1 << 32, R_BLS) != 1
    j = 0
    while pow(2, (R_BLS - 1) >> (j + 1), R_BLS) == 1:
        j += 1
    assert 32 - j == 28
    # 3. cofactor support at conductor 1024
    assert [order(l, 1024) for l in (3, 5, 7, 11, 13)] == [256, 256, 128, 256, 256]
    assert all(order(l, 1024) * math.log2(l) > 264 for l in (3, 5, 7, 11, 13))
    adm = [(l, order(l, 1024)) for l in range(3, 100000, 2) if is_prime(l) and order(l, 1024) * math.log2(l) <= 264]
    assert len(adm) == 579 and len([x for x in adm if x[1] >= 16]) == 282, len(adm)
    assert (17, 64) in adm and (31, 32) in adm and (97, 32) in adm and (193, 16) in adm
    assert abs(64 * math.log2(17) - 261.6) < 0.1
    print("Fermat primes 257, 65537: no odd-frequency zero for any pair-free ternary vector; 2 has 2-adic order valuation 28 mod r (not in mu_{2^32})")
    print("cofactor at conductor 1024: 3,5,7,11,13 excluded; admissible odd primes below 1e5:", len(adm), "e.g.", adm[:6])
    print("o026ws: Fermat exactness and cofactor support verified")


if __name__ == "__main__":
    main()
