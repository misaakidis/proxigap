#!/usr/bin/env python3
"""General n: the threshold theorem still holds, the n=20 anomaly is the SMALL-w regime, and the
other lane's B = -A type-I stratum is a cyclotomic divisibility in this language.

THREE THINGS, DERIVED THEN MEASURED.

1. THE THEOREM GENERALISES OFF POWERS OF TWO.  For any d | n the condition Phi_d | F frees exactly
   those r with n/gcd(r,n) = d, i.e. r = (n/d) s with gcd(s,d) = 1, so

        c_d = #{r <= w : gcd(r,n) = n/d}  ~  w phi(d) / n ,      cost = deg Phi_d = phi(d) .

   Hence frac_S = sum_{d in S} c_d / w ~ sum phi(d)/n  and  deg Phi_S = sum phi(d) = n frac_S --
   EXACTLY, for every n, not just n = 2^v.  The long-division bound needs only Phi_S | X^n - 1 and
   Phi_S(0) = +-1 (true: Phi_d(0) = 1 for d >= 2, Phi_1(0) = -1), so

        N_S <= 3^{n - deg Phi_S} = 3^{n(1 - frac_S)}    and    gamma_S <= gamma_gen

   for every n.  Equality iff Phi_S = (X^n - 1)/(X^m - 1) for some m | n -- i.e. S = {d | n : d does
   not divide m} -- whose shifts have disjoint supports.  That is the coset family at every n.

2. SO WHY IS n = 20 p-DEPENDENT?  Because w = 2 is not asymptotic.  c_d ~ w phi(d)/n needs w large:
   at n = 20, w = 2 the stratum Phi_10 | F frees r = 2, so c_10 = 1 and frac = 1/2, while
   phi(10)/n = 4/20 = 0.2.  The stratum buys HALF the conditions for a FIFTH of the entropy, ratio
   (1 - 0.2)/(1 - 0.5) = 1.6 > 1.  At small w the strata really do beat generic -- which is exactly
   the p-dependence measured (D(4) = 10, 50, 50 and D(5) = 216, 146, 76 at p = 401, 421, 461) -- and
   asymptotically they cannot, because c_d/w -> phi(d)/n.  Both facts, one formula.

3. THE DICTIONARY TO THE OTHER LANE.  Negation is i -> i + n/2 on mu_n.  For delta = 1_A - 1_B,
   B = -A means delta_{i+n/2} = -delta_i, i.e. (X^{n/2} + 1) | F, i.e. Phi_d | F for every d | n with
   d not dividing n/2.  At n = 20 that is d in {4, 20}, and phi(4) + phi(20) = 2 + 8 = 10 = deg.
   Those d are exactly the ones with gcd(r,n) in {5,1}, which includes r = 1.  So

        the other lane's type-I stratum  B = -A <=> e_1 = 0  IS  the cyclotomic stratum
        Phi_{n/2-free part} | F,  i.e. "f_1 vanishes identically in Z[zeta_n]".

   Their Theorem K bounds that stratum by O(n^2) unconditionally; in this language that is a bound
   on the codimension-(w-1) piece.  Handing it over with the dictionary made explicit.

WHAT IS MEASURED: which stratum the n = 20 solutions actually occupy -- the same norm test that
identified PTE.VANISHING.STRATUM at n = 32.

Usage:  python3 experiments/general_n_strata_and_typeI.py
"""

import itertools
import math
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from pte_on_mu_n import primitive_root  # noqa: E402


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def cyclotomic(m):
    """Phi_m(X) as an integer coefficient list, low degree first."""
    num = [-1] + [0] * (m - 1) + [1]          # X^m - 1
    for d in range(1, m):
        if m % d == 0:
            num = polydiv(num, cyclotomic(d))
    return num


def polydiv(a, b):
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1] // b[-1]
        q[i] = c
        if c:
            for j, x in enumerate(b):
                a[i + j] -= c * x
    return q


def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def divides(F, D):
    """Does D divide F in Z[X]?  (D monic-ish with leading +-1.)"""
    F = F[:]
    for i in range(len(F) - len(D), -1, -1):
        c = F[i + len(D) - 1]
        if c % D[-1]:
            return False
        c //= D[-1]
        if c:
            for j, d in enumerate(D):
                F[i + j] -= c * d
    return not any(F)


def part1():
    print("=" * 100)
    print("PART 1.  deg Phi_S = n * frac_S  for general n  (the identity the theorem rests on)")
    print("=" * 100)
    print(f"{'n':>5} {'d':>5} {'phi(d)':>7} {'phi(d)/n':>9} {'c_d/w at w=n/4':>15} "
          f"{'c_d/w at w=n':>13}")
    for n in (12, 20, 24, 32, 36):
        dv = [x for x in range(2, n + 1) if n % x == 0]
        for d in dv:
            ph = sum(1 for t in range(1, d + 1) if math.gcd(t, d) == 1)
            c_small = sum(1 for r in range(1, n // 4 + 1)
                          if n // math.gcd(r, n) == d) / (n // 4)
            c_big = sum(1 for r in range(1, n + 1) if n // math.gcd(r, n) == d) / n
            print(f"{n:>5} {d:>5} {ph:>7} {ph/n:>9.4f} {c_small:>15.4f} {c_big:>13.4f}")
        tot_phi = sum(sum(1 for t in range(1, d + 1) if math.gcd(t, d) == 1) for d in dv)
        print(f"      sum over d>1 of phi(d) = {tot_phi} = n - 1 = {n-1}  "
              f"(so the strata exhaust all but the d=1 coordinate)")
        print()


def part2():
    print("=" * 100)
    print("PART 2.  Which stratum do the n = 20, w = 2 solutions occupy?")
    print("Phi_d | F  <=>  f_r == 0 identically for every r with n/gcd(r,n) = d.")
    print("=" * 100)
    n, w = 20, 2
    ps = [q for q in range(n * n, 4 * n * n) if isprime(q) and (q - 1) % n == 0][:3]
    divs = [d for d in range(1, n + 1) if n % d == 0]
    Phi = {d: cyclotomic(d) for d in divs}
    for p in ps:
        g = primitive_root(p)
        h = pow(g, (p - 1) // n, p)
        mus = [pow(h, t, p) for t in range(n)]
        for m in (4, 5):
            syn = defaultdict(list)
            for A in itertools.combinations(range(n), m):
                key = tuple(sum(pow(mus[i], r, p) for i in A) % p for r in (1, 2))
                syn[key].append(set(A))
            prof = defaultdict(int)
            tot = 0
            for v in syn.values():
                for i in range(len(v)):
                    for j in range(i + 1, len(v)):
                        if v[i] & v[j]:
                            continue
                        tot += 1
                        F = [0] * n
                        for k in v[i]:
                            F[k] += 1
                        for k in v[j]:
                            F[k] -= 1
                        S = tuple(d for d in divs if d > 1 and divides(F, Phi[d]))
                        prof[S] += 1
            top = sorted(prof.items(), key=lambda kv: -kv[1])[:4]
            print(f"  p={p:>4} m={m}: {tot:>4} disjoint pairs;  strata (divisors d with Phi_d | F): "
                  + ", ".join(f"{list(k) if k else 'none'}:{v}" for k, v in top))
            sys.stdout.flush()
    print()
    print("  Reference: negation B = -A corresponds to (X^{n/2}+1) | F, i.e. Phi_d | F for every")
    print("  d | n with d not dividing n/2 -- at n = 20 that is d in {4, 20}.")


if __name__ == "__main__":
    part1()
    part2()
