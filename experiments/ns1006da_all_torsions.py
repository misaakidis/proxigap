r"""The general pattern behind all the torsions.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 138.
  G1  one classical fact: Phi_n(1) = l if n is a power of the prime l, and 1 otherwise (n > 1); N(1 - zeta_n) = Phi_n(1).  So a chord 1 - zeta has DEPTH only for
      prime-power order, and only at that one prime; for mixed order it is a unit at every place (|1 - zeta_6| = 1: the equilateral triangle)                 [n <= 300]
  G2  depth at its own prime, phase at every other: mod q != l the l-torsion lives in F_(q^f)^x with f = ord_l(q) (unramified: phase);  mod l it is 1 (pure depth).
      Examples: -1 is a sign at every odd prime and depth at 2; omega is a phase at 2 (F_4^x) and depth at 3
  G3  one relation per prime: the regular l-gon 1 + z + ... + z^(l-1) = 0 is the full fibre of the l-fold x -> x^l, and modulo l the fold is Frobenius,
      (1 + xY)^l = 1 + x^l Y^l; carry: l points -> 1 point; carry-free fibre states 2^l - 1
  G4  with three primes the relations are DIFFERENCES of polygons: pentagon - triangle, zeta_5 + zeta_5^2 + zeta_5^3 + zeta_5^4 - omega - omega^2 = 0 (weight 6, order 30)
      -- why the pentagon entered the chord problem only alongside the triangle (section 123)
  G5  where torsion is invisible to the fold: the largest N with u^e = 1 for all units u is 24, 240, 504, 480, 264, 65520 for e = 2, 4, ..., 12, and for e = 2^k it is
      2^(k+2) times the product of the Fermat primes <= 2^k + 1:  24, 240, 480, 16320
"""
import cmath, math
from math import gcd
def phi_at_1(n):
    v = 1.0 + 0j
    for k in range(1, n):
        if gcd(k, n) == 1: v *= 1 - cmath.exp(2j * math.pi * k / n)
    return round(v.real)
def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def carmichael(n):
    l = 1
    for p, a in factor(n).items():
        c = (p - 1) * p ** (a - 1) if p > 2 or a < 3 else 2 ** (a - 2)
        l = l * c // gcd(l, c)
    return l
def main():
    for n in range(2, 301):
        f = factor(n); assert phi_at_1(n) == (list(f)[0] if len(f) == 1 else 1), n
    assert abs(abs(1 - cmath.exp(2j * math.pi / 6)) - 1) < 1e-12
    print("PASS G1  Phi_n(1) = l for n a power of the prime l, and 1 otherwise (n <= 300): chords have depth only at prime-power order, only at that prime")
    for l in (2, 3, 5, 7):
        for q in (2, 3, 5, 7, 11, 13):
            if q == l: continue
            f = 1
            while pow(q, f, l) != 1: f += 1
            assert (q ** f - 1) % l == 0                                       # mu_l sits in F_(q^f)^x: an unramified phase
    assert (2 ** 2 - 1) % 3 == 0 and all((q - 1) % 2 == 0 for q in (3, 5, 7, 11))
    print("PASS G2  mod q != l the l-torsion is a phase in F_(q^f)^x, f = ord_l(q) (omega in F_4, -1 in every F_q, q odd); mod l it is 1")
    for l in (2, 3, 5, 7, 11):
        assert abs(sum(cmath.exp(2j * math.pi * j / l) for j in range(l))) < 1e-9
        assert all(math.comb(l, j) % l == 0 for j in range(1, l))              # (1 + xY)^l = 1 + x^l Y^l mod l
    print("PASS G3  the l-gon vanishes and C(l, j) = 0 mod l for 0 < j < l (the l-fold is Frobenius mod l), l = 2, 3, 5, 7, 11; carry-free fibre states 2^l - 1 = 3, 7, 31, 127, 2047")
    z5 = cmath.exp(2j * math.pi / 5); w = cmath.exp(2j * math.pi / 3)
    assert abs(z5 + z5 ** 2 + z5 ** 3 + z5 ** 4 - w - w * w) < 1e-12
    print("PASS G4  pentagon - triangle: zeta_5 + zeta_5^2 + zeta_5^3 + zeta_5^4 - omega - omega^2 = 0")
    best = {}
    for N in range(2, 70001):
        lam = carmichael(N)
        for e in (2, 4, 6, 8, 10, 12, 16):
            if e % lam == 0: best[e] = N
    assert [best[e] for e in (2, 4, 6, 8, 10, 12)] == [24, 240, 504, 480, 264, 65520]
    assert best[2] == 2 ** 3 * 3 and best[4] == 2 ** 4 * 3 * 5 and best[8] == 2 ** 5 * 3 * 5
    assert best[16] == 2 ** 6 * 3 * 5 * 17
    print(f"PASS G5  largest N killed by the e-th power map: {[best[e] for e in (2, 4, 6, 8, 10, 12)]} for e = 2..12;  e = 2^k: {best[2]}, {best[4]}, {best[8]}, {best[16]} = 2^(k+2) * (Fermat primes <= 2^k + 1)")
if __name__ == "__main__":
    main()
