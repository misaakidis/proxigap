"""o026js -- mods everywhere: Pascal's triangle at all moduli, the j-th digit as the j-th octave, and the fractional rows as unfolds
(framework note section 129).  Runtime about 40 s, pure arithmetic.

(1) [P] Integer rows: Lucas (C(n,k) odd iff the bits of k are among those of n: the Sierpinski digit matrix of section 76), Kummer (v_2 C(n,k) =
    number of carries adding k and n - k), both for n < 512; Lucas mod 3 and CRT gluing C(n,k) mod 6 from mod 2 and mod 3.
(2) [P] The second digit (Davis-Webb): for zero carries, C(n,k) = (-1)^N mod 4 with N the number of positions i where (n_i, n_{i+1}) = (1, 1) and
    (k_i, k_{i+1}) in {(0,1), (1,0)}: an interaction of adjacent octaves; one carry gives 2 mod 4, two or more give 0.  Found as the unique
    GF(2)-linear rule on adjacent digit pairs over all n < 2048 (scratch), verified here for n < 512.
(3) [P] Fractional rows (unfolds): v_2(C(2^-j, k)) = s_2(k) - k(j + 1) for j >= 1, so (1 + x)^(1/2^j) converges 2-adically iff v_2(x) >= j + 2
    (the square root iff x = 0 mod 8, section 65's square class; each further unfold costs one octave); for odd d the exponent 1/d lies in Z_2,
    the row C(1/d, k) is 2-integral and the root converges at one tick (unramified).
(4) [P] Rational exponents a/b: for b = 2^j the valuation law s_2(k) - k(j+1) holds for every odd a (the numerator is invisible); for odd b the
    exponent is a 2-adic integer with a periodic binary expansion of period ord_b(2), and Lucas, Kummer and Davis-Webb hold verbatim on those digits
    (alpha = 1/3, 1/5, 2/7, -1/3, 5/3, 1/9, 1/257; periods 2, 4, 3, 6, 16 for 1/257, 64 for 1/641).
"""
from fractions import Fraction as Fr
from math import comb

v2 = lambda a: (a & -a).bit_length() - 1
s2 = lambda k: bin(k).count("1")


def vq(x):
    return None if x == 0 else v2(abs(x.numerator)) - v2(x.denominator)


def genbinom(alpha, k):
    r = Fr(1)
    for m in range(k):
        r *= (alpha - m) / (m + 1)
    return r


def carries(a, b, base=2):
    c, cnt = 0, 0
    while a or b or c:
        s = a % base + b % base + c
        c = 1 if s >= base else 0
        cnt += c
        a //= base
        b //= base
    return cnt


def digits(x, base):
    d = []
    while x:
        d.append(x % base)
        x //= base
    return d


# (1)
for n in range(512):
    for k in range(n + 1):
        c = comb(n, k)
        assert (c % 2 == 1) == (k & ~n == 0)
        assert v2(c) == carries(k, n - k)
        dn, dk = digits(n, 3), digits(k, 3) + [0] * 10
        lucas3 = 1
        for i, d in enumerate(dn):
            lucas3 = lucas3 * comb(d, dk[i]) % 3
        assert c % 3 == lucas3
        assert c % 6 == next(r for r in range(6) if r % 2 == c % 2 and r % 3 == c % 3)
print("(1) Lucas mod 2 and mod 3, Kummer carries, CRT glue mod 6: n < 512")


# (2)
def davis_webb(n, k):
    N = 0
    i = 0
    while (n >> i):
        if (n >> i) & 1 and (n >> (i + 1)) & 1 and ((k >> i) & 1) != ((k >> (i + 1)) & 1):
            N += 1
        i += 1
    return (-1) ** N


for n in range(512):
    for k in range(n + 1):
        c = comb(n, k)
        cc = v2(c) if c else 99
        if cc == 0:
            assert c % 4 == davis_webb(n, k) % 4
        elif cc == 1:
            assert c % 4 == 2
        else:
            assert c % 4 == 0
print("(2) Pascal mod 4: sign from adjacent-octave windows (11 over 01 or 10), 2 for one carry, 0 for two: n < 512")

# (3)
assert all(vq(genbinom(Fr(1, 2 ** j), k)) == s2(k) - k * (j + 1) for j in range(1, 5) for k in range(1, 40))
for j in range(1, 5):
    thr = j + 2
    # terms C x^k with v(x) = thr: valuations s2(k) - k(j+1) + k(j+2) = s2(k) + k -> infinity; with v(x) = thr - 1: s2(k) -> bounded
    assert min(s2(k) - k * (j + 1) + k * thr for k in range(1, 60)) >= 1 and max(s2(k) - k * (j + 1) + k * (thr - 1) for k in range(1, 60)) <= 6
assert all(vq(genbinom(Fr(1, d), k)) >= 0 for d in (3, 5, 7, 9) for k in range(1, 40))
print("(3) v2(C(2^-j, k)) = s2(k) - k(j+1); the j-th unfold converges iff v2(x) >= j + 2; odd roots are 2-integral")

# (4) addendum: rational exponents.  2-power denominators: the odd numerator is invisible; odd denominators: Lucas, Kummer and Davis-Webb on the
# 2-adic digits of alpha, whose expansion is periodic with period ord_b(2).
M = 60


def adic(alpha):
    a, b = alpha.numerator, alpha.denominator
    return (a * pow(b, -1, 2 ** M)) % (2 ** M)


def carries_bits(a, b):
    c, cnt = 0, 0
    for i in range(M):
        s = (a >> i & 1) + (b >> i & 1) + c
        c = 1 if s >= 2 else 0
        cnt += c
    return cnt


def dw_bits(n, k):
    return (-1) ** sum(1 for i in range(M - 1) if (n >> i) & 1 and (n >> (i + 1)) & 1 and ((k >> i) & 1) != ((k >> (i + 1)) & 1))


assert all(vq(genbinom(Fr(a, 2 ** j), k)) == s2(k) - k * (j + 1) for j in range(1, 4) for a in (1, 3, 5, -1, -7, 11) for k in range(1, 30))
for alpha in (Fr(1, 3), Fr(1, 5), Fr(2, 7), Fr(-1, 3), Fr(5, 3), Fr(1, 9), Fr(1, 257)):
    A = adic(alpha)
    for k in range(1, 40):
        c = genbinom(alpha, k)
        v = vq(c)
        ci = (c.numerator * pow(c.denominator, -1, 2 ** M)) % (2 ** M)
        assert v >= 0 and (ci % 2 == 1) == (k & ~A == 0) and v == carries_bits(k, (A - k) % (2 ** M))
        if v == 0:
            assert ci % 4 == dw_bits(A, k) % 4
# period of the 2-adic digits of 1/b equals ord_b(2)
for b in (3, 5, 7, 9, 257, 641):
    bits = adic(Fr(1, b))
    ordb = next(t for t in range(1, 2000) if pow(2, t, b) == 1)
    if ordb < 30:
        assert all(((bits >> i) & 1) == ((bits >> (i + ordb)) & 1) for i in range(4, M - 2 * ordb))   # periodic after the preperiod
    assert ordb == {3: 2, 5: 4, 7: 3, 9: 6, 257: 16, 641: 64}[b]
print("(4) rational exponents: odd numerators invisible for 2-power denominators; Lucas, Kummer, Davis-Webb hold on the 2-adic digits of odd-denominator"
      " exponents (period ord_b(2): 2, 4, 3, 6; 16 for 1/257, 64 for 1/641)")
print("o026js OK")
