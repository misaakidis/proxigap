"""o026iv -- the smooth constants and the prize prime: reciprocity, the product formula and the polar form across mod bases (framework
section 106).

The smooth clock is e^(2 pi i k / 2n); its relation x^n + 1 = 0 is Euler's identity at the half turn.  The chord basis at 2 reads the same
circle as depths (pi = zeta - 1, one chord = one digit, 2 = pi^n up to a unit = one turn), and the prize prime p reads it as the cyclic group
mu_2n of F_p (present iff 2n | p - 1).  Two bridges join the smooth and the discrete readings, and the polar form of a unit is the common
language: modulus (depth), discrete angle (corner) and continuous angle (log).
Claims.
  (1) [P] reciprocity: the fold sign (2/a)^m of section 95 at rate a = p is the Legendre symbol (2^m / p) (15 primes, m = 1..6), and the
          Landsberg-Schaar identity (1/sqrt p) sum_{x mod p} e(x^2 2^m / p) = e^(i pi/4) / sqrt(2^(m+1)) sum_{x mod 2^(m+1)} e(-x^2 p / 2^(m+2))
          holds to 1e-9, its clock side being G(-p, 2^(m+2)) / 2 of section 95; the constant is the hole zeta_8.  tau(chi_2)^2 = p for
          p = 1 mod 4: the Gauss sum is the discrete Gamma(1/2) = sqrt pi.
  (2) [P]/[T] product formula: N(G) = prod of the conjugates of the certificate is a nonzero integer with v_2(N(G)) = v_pi(G) exactly (the
          chord depth is the number of 2s in the norm; 11 certificates at levels 32 and 64), and its odd primes are the snapshots where G
          vanishes in F_{p^f}, f the order of p mod 2n: f = 1 is the prize's accident in F_p.  Named at level 64: (17, 33, 45, 53, 57) has
          odd part 257^8 (f = 1) 5023^8 (f = 4); (13, 25, 73, 81, 85, 105, 109) has 31^8 127^8 193^8 (f = 4, 2, 2) 641^8 (f = 1).
  (3) [T] one essential accident costs p^8: in F_257 and F_641 exactly 8 of the 64 odd frequencies j have G(w^j) = 0, one orbit under
          j -> -j (reality) and j -> j + n/2 (the quarter turn: G(i zeta) = -G(zeta) because the wound counts sit on harmonics 2 mod 4);
          257: {3, 29} + {0, 32, 64, 96} and their negatives; 641: {11, 21} likewise.
  (4) [P] polar form across mod bases: a 2-adic unit is u = (sign) 5^s with s = log u / log 5 in Z_2; u mod 2^m is equivalent to
          (sign, s mod 2^(m-2)), the discrete log base 5 mod 2^m is the truncated 2-adic log, and squaring doubles s (m = 4..12): the angle's
          clock is two bits below the number's clock, the two bits being the hole square.  On mu_2n in F_p the angle is the discrete log
          divided by (p - 1) / 2n, a residue mod 2n with no shift (p = 257, 641, 97).
Runtime: about 5 s.
"""
import itertools
import random
import sys
import time
from cmath import exp, pi
from fractions import Fraction
from math import log2, sqrt

import sympy

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hd_quadratic_defect import random_configs  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def leg2(a):
    return 1 if a % 8 in (1, 7) else -1


def e_(t):
    return exp(2j * pi * t)


def primitive_root(p):
    fac = sympy.factorint(p - 1)
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in fac))


def norm(C, G):
    n = C.n
    N = C.mono(0)
    for a in range(1, 2 * n, 2):
        y = [0] * n
        for i, c in enumerate(G):
            if c:
                j = (a * i) % (2 * n)
                if j < n:
                    y[j] += c
                else:
                    y[j - n] -= c
        N = C.mul(N, y)
    assert all(c == 0 for c in N[1:])
    return N[0]


def odd_primes(x, bound=200000):
    fac = {}
    for p in sympy.primerange(3, bound):
        while x % p == 0:
            fac[p] = fac.get(p, 0) + 1
            x //= p
    if x > 1 and sympy.isprime(x):
        fac[x] = fac.get(x, 0) + 1
        x = 1
    return fac, x


def log2adic(u, terms=200):
    x = Fraction(u - 1)
    s, xk = Fraction(0), Fraction(1)
    for k in range(1, terms):
        xk *= x
        s += Fraction((-1) ** (k + 1), k) * xk
    return s


def frac_mod(q, bits):
    return (q.numerator * pow(q.denominator, -1, 1 << bits)) % (1 << bits)


if __name__ == "__main__":
    t0 = time.time()
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 97, 193, 257):
        for m in range(1, 7):
            q = 2 ** m
            assert leg2(p) ** m == int(sympy.legendre_symbol(q % p, p)), ("claim 1 legendre", p, m)
            lhs = sum(e_(x * x * q / p) for x in range(p)) / sqrt(p)
            rhs = exp(1j * pi / 4) / sqrt(2 * q) * sum(e_(-x * x * p / (4 * q)) for x in range(2 * q))
            assert abs(lhs - rhs) < 1e-9, ("claim 1 landsberg-schaar", p, m)
            a = (-p) % (4 * q)
            closed = 2 ** ((m + 2) / 2) * (1 + 1j ** a) * leg2(a) ** (m + 2) / 2
            assert abs(sum(e_(a * x * x / (4 * q)) for x in range(2 * q)) - closed) < 1e-9, ("claim 1 section 95 side", p, m)
    for p in (5, 13, 17, 29):
        tau = sum(int(sympy.legendre_symbol(x, p)) * e_(x / p) for x in range(1, p))
        assert abs(tau * tau - p) < 1e-9
    print("(1) fold sign (2/p)^m = (2^m / p); Landsberg-Schaar with the section-95 clock side; tau^2 = p for p = 1 mod 4")
    named = {}
    count = 0
    for n, N, cnt, seed in ((32, 5, 4, 11), (32, 7, 3, 12), (64, 5, 2, 13), (64, 7, 2, 14)):
        C = Cyc(n)
        for ks in random_configs(n, N, cnt, seed):
            G = C.G(list(ks))
            NG = norm(C, G)
            assert NG != 0 and v2(abs(NG)) == C.val(G), ("claim 2 depth", ks)
            fac, rest = odd_primes(abs(NG) >> C.val(G))
            assert rest == 1, ("claim 2 cofactor", ks, rest)
            named[tuple(ks)] = {p: (a, int(sympy.n_order(p, 2 * n))) for p, a in fac.items()}
            count += 1
    assert count == 11
    assert named[(17, 33, 45, 53, 57)] == {257: (8, 1), 5023: (8, 4)}, named[(17, 33, 45, 53, 57)]
    assert named[(13, 25, 73, 81, 85, 105, 109)] == {31: (8, 4), 127: (8, 2), 193: (8, 2), 641: (8, 1)}
    print(f"(2) v_2(N(G)) = v(G) on {count} certificates; odd primes are snapshots by residue degree; named 257^8 5023^8 and 31^8 127^8 193^8 "
          f"641^8 [{time.time() - t0:.0f} s]")
    C = Cyc(64)
    n = 64
    for ks, p, base in (((17, 33, 45, 53, 57), 257, {3, 29}), ((13, 25, 73, 81, 85, 105, 109), 641, {11, 21})):
        G = C.G(list(ks))
        assert all(e % 4 == 2 for e, c in enumerate(G) if c)
        w = pow(primitive_root(p), (p - 1) // (2 * n), p)
        zeros = {j for j in range(1, 2 * n, 2) if sum(c * pow(w, i * j, p) for i, c in enumerate(G)) % p == 0}
        expect = {(s * b + 32 * t) % 128 for b in base for s in (1, -1) for t in range(4)}
        assert zeros == expect and len(zeros) == 8, (p, sorted(zeros))
    print("(3) F_257 and F_641: 8 vanishing snapshots each, one orbit of {j, -j, j + 32k}: reality times the hole square")
    L5 = log2adic(5)
    assert v2(L5.numerator) - v2(L5.denominator) == 2
    random.seed(5)
    for m in (4, 6, 8, 10, 12):
        for _ in range(30):
            u = random.randrange(1, 1 << m, 2)
            sign = 1 if u % 4 == 1 else -1
            s = frac_mod(log2adic(sign * u) / L5, m - 2)
            assert (sign * pow(5, s, 1 << m)) % (1 << m) == u, ("claim 4 polar", m, u)
            assert s == next(t for t in range(1 << (m - 2)) if (sign * pow(5, t, 1 << m)) % (1 << m) == u)
            s2 = frac_mod(log2adic((u * u) % (1 << (m + 2))) / L5, m)
            assert s2 == (2 * frac_mod(log2adic(sign * u) / L5, m)) % (1 << m)
    for p, n in ((257, 64), (641, 64), (97, 16)):
        g = primitive_root(p)
        w = pow(g, (p - 1) // (2 * n), p)
        dlog = {pow(g, t, p): t for t in range(p - 1)}
        for k in range(2 * n):
            assert (dlog[pow(w, k, p)] // ((p - 1) // (2 * n))) % (2 * n) == k and dlog[pow(w, k, p)] % ((p - 1) // (2 * n)) == 0
    print("(4) u mod 2^m <-> (sign, s mod 2^(m-2)), s = log u / log 5; squaring doubles s; F_p angle = dlog / ((p-1)/2n) exactly")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
