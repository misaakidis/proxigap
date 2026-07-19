"""Route 1: is R_3(mu_s) a characteristic-zero count plus a sporadic excess?

Observation driving this (route1_character_expansion.py + scans): for fixed s,
R_3(mu_s subset F_p) takes one value for almost all p, with sporadic LARGER
values at finitely many p.

STRUCTURAL CLAIM.  mu_s(F_p) is the reduction of mu_s(C) (injective when s | p-1),
so every characteristic-0 solution of

    sum a_i = sum b_i,  sum a_i^2 = sum b_i^2      (a,b in mu_s^3)

reduces to a solution mod p.  Hence

    R_3(F_p) >= R_3(C)        for every p = 1 mod s,

with equality unless p divides one of the finitely many nonzero algebraic numbers
(sum a_i - sum b_i, sum a_i^2 - sum b_i^2) arising from NON-solutions.  So:

    R_3(F_p) = R_3(C) for all but finitely many p (depending on s),
    R_3(C)   = min_p R_3(F_p).

This matters for B2_assemble because R_3(C) is a pure roots-of-unity count -- the
"annealed" term -- and if it is asymptotically D_3 = 6s^3, then the ENTIRE
difficulty of B2_assemble at the prize point s ~ sqrt(p) is the sporadic excess.

Part 1 verifies the claim (min over p, and >= always).
Part 2 walks the PRIZE DIAGONAL p ~ s^2 and measures the excess there, which is
the quantity that actually has to be controlled.
"""

from collections import defaultdict

from sympy import isprime


def find_gen(p):
    x, fac, q = p - 1, [], 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, (p - 1) // pr, p) != 1 for pr in fac):
            return g
    raise ValueError


def R3(p, s):
    g = find_gen(p)
    zeta = pow(g, (p - 1) // s, p)
    mu = [pow(zeta, i, p) for i in range(s)]
    c = defaultdict(int)
    for a1 in mu:
        for a2 in mu:
            s12, q12 = a1 + a2, (a1 * a1 + a2 * a2) % p
            for a3 in mu:
                c[((s12 + a3) % p, (q12 + a3 * a3) % p)] += 1
    return sum(v * v for v in c.values())


def primes_for(s, lo, count):
    out, p = [], max(lo, s + 1)
    while len(out) < count:
        if p % s == 1 and isprime(p):
            out.append(p)
        p += 1
    return out


def char0_value(s, ntest=25):
    """R_3(C) = min over many p (excess is always >= 0)."""
    ps = primes_for(s, 4 * s * s, ntest)
    return min(R3(p, s) for p in ps), ps


def diagonal_prime(s):
    """smallest prime p >= s^2 with p = 1 mod s  (prize point s ~ sqrt p)."""
    p = s * s
    while True:
        if p % s == 1 and isprime(p):
            return p
        p += 1


if __name__ == "__main__":
    print("PART 1 -- excess is nonnegative, and R_3(C) = min_p R_3(F_p)")
    print(f"{'s':>4}{'R3(C)':>10}{'6s^3':>10}{'R3(C)/6s^3':>12}   min-excess over 25 large p")
    c0 = {}
    for s in [8, 10, 12, 14, 16, 18, 20]:
        v, ps = char0_value(s)
        c0[s] = v
        exc = sorted({R3(p, s) - v for p in ps})
        neg = [e for e in exc if e < 0]
        print(f"{s:>4}{v:>10}{6*s**3:>10}{v/(6*s**3):>12.4f}   "
              f"excesses={exc[:4]}{'...' if len(exc)>4 else ''}  negative={neg}")

    print("\nPART 2 -- the PRIZE DIAGONAL p ~ s^2: how big is the excess there?")
    print(f"{'s':>4}{'p':>7}{'p/s^2':>7}{'R3(F_p)':>10}{'R3(C)':>10}"
          f"{'excess':>9}{'exc/R3':>9}{'R3/6s^3':>9}")
    for s in [8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 36, 40]:
        p = diagonal_prime(s)
        v0 = c0.get(s) or char0_value(s)[0]
        c0[s] = v0
        r = R3(p, s)
        print(f"{s:>4}{p:>7}{p/s**2:>7.3f}{r:>10}{v0:>10}{r-v0:>9}"
              f"{(r-v0)/r:>9.4f}{r/(6*s**3):>9.4f}")
