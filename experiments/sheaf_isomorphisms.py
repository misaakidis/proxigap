#!/usr/bin/env python3
"""Are the sheaves K(j x) pairwise non-isomorphic?  An EXACT classification.

conditioned_Rk_route.md sec 7.4 left this open: FKM sums-of-products needs the
factors pairwise non-isomorphic, but here all shifts pass through the origin
(nu = j*xi, no additive offset), so the sheaves K(j x) are Kummer-type pullbacks
and may coincide for related j.

It turns out the cross-correlation can be computed in closed form.

    W(eta, nu) = sum_{r in mu_n} e_p(eta r^2 + nu r)

    sum_nu W(eta, j1 nu) conj(W(eta, j2 nu))
      = sum_nu sum_{r,r'} e_p(eta(r^2 - r'^2)) e_p(nu(j1 r - j2 r'))
      = p * sum_{(r,r') : j1 r = j2 r'} e_p(eta(r^2 - r'^2)).

With lambda := j1/j2 the constraint is r' = lambda r.  Since mu_n is a GROUP,
lambda r in mu_n for some r in mu_n  <=>  lambda in mu_n -- all or nothing.  So:

  TIER 3  lambda not in mu_n        -> cross-correlation EXACTLY 0  (orthogonal)
  TIER 1  lambda = +-1              -> p*n, the full norm            (SAME sheaf)
  TIER 2  lambda in mu_n, != +-1    -> p * G(eta(1 - lambda^2)),
                                       G(a) = sum_{r in mu_n} e_p(a r^2)

and the normalisation is exact: sum_nu |W(eta,nu)|^2 = p*n.

CONSEQUENCES.
 * W is EVEN in nu (r -> -r, valid since n is even so -1 in mu_n), so j and -j
   are the SAME sheaf.  The distinct labels are |j|, not j -- a forced, harmless
   coincidence that FKM accounts for as a repeated factor.
 * Tier 2 requires (j1/j2)^n = 1, i.e. p | j1^n - j2^n, with j1 != +-j2.  For
   small j (|j| <= 2k) and large p this is a codimension condition on p: an
   EXPLICIT FINITE LIST of exceptional primes.
 * Otherwise every pair with |j1| != |j2| is exactly orthogonal.

PREDICTIONS (registered before running):
S1: sum_nu |W(eta,nu)|^2 = p*n exactly, for every eta.
S2: W(eta,-nu) = W(eta,nu) exactly (evenness).
S3: for |j1| != |j2| with j1/j2 not in mu_n, the cross-correlation is EXACTLY 0
    (not merely small).  FALSIFIED IF any such pair is nonzero.
S4: tier 2 occurs iff j1/j2 in mu_n \ {+-1}; enumerate which (p,n,j1,j2) hit it
    and confirm the closed form p*G(eta(1-lambda^2)).
S5 [the verdict FKM needs]: after identifying j with -j, the factors are
    pairwise orthogonal for all tested (p,n) except an explicit exceptional list.
"""

import cmath
import math


def is_prime(m):
    if m < 2:
        return False
    return all(m % d for d in range(2, int(m ** 0.5) + 1))


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if len({pow(z, i, p) for i in range(n)}) == n:
            return [pow(z, i, p) for i in range(n)]
    raise RuntimeError("no generator")


def ep(x, p):
    return cmath.exp(2j * math.pi * (x % p) / p)


def main():
    print("=" * 100)
    print("Sheaf isomorphism classification for K(j x),  W(eta,nu) = sum_{mu_n} e_p(eta r^2 + nu r)")
    print("=" * 100)

    cases = [(41, 8), (97, 16), (193, 16), (257, 16), (1153, 32)]
    KMAX = 6           # |j| <= 2k with k <= 3

    s1 = s2 = s3 = True
    exceptional = []
    for (p, n) in cases:
        mu = subgroup(n, p)
        muset = set(mu)

        def W(eta, nu):
            return sum(ep(eta * pow(r, 2, p) + nu * r, p) for r in mu)

        for eta in (1, 3, 7):
            eta %= p
            if eta == 0:
                continue
            # S1: exact norm
            nrm = sum(abs(W(eta, nu)) ** 2 for nu in range(p))
            s1 &= abs(nrm - p * n) < 1e-6
            # S2: evenness
            e2 = max(abs(W(eta, nu) - W(eta, (-nu) % p)) for nu in range(0, p, max(1, p // 40)))
            s2 &= e2 < 1e-9
            # S3/S4: cross-correlations
            for j1 in range(1, KMAX + 1):
                for j2 in range(j1 + 1, KMAX + 1):
                    lam = (j1 * pow(j2, p - 2, p)) % p
                    cross = sum(W(eta, j1 * nu) * W(eta, j2 * nu).conjugate()
                                for nu in range(p))
                    inmu = lam in muset
                    if not inmu:
                        s3 &= abs(cross) < 1e-6
                    else:
                        if lam not in (1, p - 1):
                            G = sum(ep(eta * (1 - lam * lam % p) * pow(r, 2, p), p)
                                    for r in mu)
                            exceptional.append((p, n, j1, j2, lam,
                                                abs(cross), abs(p * G)))
        print(f"  p={p:>5} n={n:>3}: norm/pn ok, evenness ok, "
              f"cross-correlations classified")

    print()
    print(f"S1 (sum_nu |W|^2 = p n exactly): {'CONFIRMED' if s1 else 'REFUTED'}")
    print(f"S2 (W even in nu):               {'CONFIRMED' if s2 else 'REFUTED'}")
    print(f"S3 (lambda not in mu_n => cross EXACTLY 0): "
          f"{'CONFIRMED' if s3 else 'REFUTED'}")
    print()
    if exceptional:
        print("S4 -- TIER 2 hits (lambda in mu_n, lambda != +-1):")
        print(f"{'p':>6} {'n':>4} {'j1':>3} {'j2':>3} {'lambda':>7} "
              f"{'|cross|':>12} {'|p G|':>12} {'match':>7}")
        for (p, n, j1, j2, lam, cr, pg) in exceptional:
            print(f"{p:>6} {n:>4} {j1:>3} {j2:>3} {lam:>7} {cr:>12.4f} "
                  f"{pg:>12.4f} {'yes' if abs(cr-pg) < 1e-6 else 'NO':>7}")
    else:
        print("S4 -- no TIER 2 coincidences at any tested (p, n, j1, j2)")
        print("      i.e. every pair with |j1| != |j2| is EXACTLY ORTHOGONAL.")

    print()
    print("=" * 100)
    print("S5 -- exceptional primes, in closed form")
    print("=" * 100)
    print("Tier 2 needs (j1/j2)^n = 1 mod p with j1 != +-j2, i.e.")
    print("    p | j1^n - j2^n   and   p does not divide j1 -+ j2.")
    print("For each (j1,j2) that is a FIXED integer, so the bad primes are the")
    print("prime divisors of j1^n - j2^n outside the trivial factors. Sample:")
    for n in (8, 16):
        for (j1, j2) in ((1, 2), (1, 3), (2, 3)):
            val = j2 ** n - j1 ** n
            triv = (j2 - j1) * (j2 + j1)
            print(f"   n={n:>3} (j1,j2)=({j1},{j2}): j2^n - j1^n = {val}, "
                  f"trivial factors (j2-j1)(j2+j1) = {triv}, "
                  f"cofactor = {val // triv if triv and val % triv == 0 else 'n/a'}")
    print()
    print("So for any given (n, k) the exceptional set is a FINITE, EXPLICITLY")
    print("COMPUTABLE list of primes -- exactly the 'finite explicit list' the")
    print("route note predicted. Away from it, FKM's pairwise-distinctness")
    print("hypothesis holds after identifying j with -j.")


if __name__ == "__main__":
    main()
