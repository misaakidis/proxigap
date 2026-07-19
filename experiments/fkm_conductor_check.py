#!/usr/bin/env python3
"""Does FKM Prop 1.1 actually apply to the family {K(j x)}?  Conductor check.

Two corrections to conditioned_Rk_route.md sec 8 must be made before assembling.

(A) I wrote "FKM Prop 1.1's distinctness hypothesis holds".  Prop 1.1's actual
    hypothesis (verbatim, lit_sweep16_validation_fkm_fit.md) is
        H^2_c(A^1 x Fbar_p, (x)_i F_i (x) D(G)) = 0,
    NOT pairwise non-isomorphism.  Pairwise distinctness is a ROUTE to that
    (H^2_c != 0 iff the tensor has a trivial quotient; ruling that out is a
    Goursat-Kolchin argument), not the hypothesis.  Sec 8 overstated.

(B) More basic: Prop 1.1's constant depends on the CONDUCTORS of the sheaves.
    Our W(eta,nu) = sum_{r in mu_n} e_p(eta r^2 + nu r) sums over a SUBGROUP.
    Expanding the subgroup indicator into multiplicative characters,
        1_{mu_n}(r) = (1/m) sum_{chi trivial on mu_n} chi(r),   m = (p-1)/n,
    gives W as an average of m ~ p/n Gauss-type sums, each of bounded conductor.
    So W's own sheaf avatar has rank/conductor ~ m ~ sqrt(p) at boundary shape,
    NOT O(1).  If so, "C depends only on k and the conductors" is not an
    absolute constant and Prop 1.1 does not apply directly.

THE TEST.  FKM's conclusion, in the weight-0 normalisation K = W/sqrt(N) with
N = RMS(|W|^2) = n (exact, since sum_nu |W|^2 = p n), would read
    |sum_nu K(nu) conj(K(j nu))| <= C sqrt(p),  C absolute.
From the closed form (sec 8.1) the left side is |p G| / n in tier 2.  So we can
measure C directly and watch its p-dependence.

PREDICTIONS (registered before running):
F1: C := |sum_nu K K_j| / sqrt(p) is NOT bounded -- it grows with p, consistent
    with a conductor ~ (p-1)/n rather than O(1).  Predict growth like p^{1/4} at
    boundary shape (since |G| ~ sqrt(n) ~ p^{1/4} and p|G|/n / sqrt p =
    |G| sqrt(p)/(n sqrt p) * p ... measured directly below).
    FALSIFIED IF C stays bounded -- in which case FKM applies after all and the
    assembly can proceed.
F2: the failure is specifically the SUBGROUP indicator, not the quadratic phase:
    the same statistic for the FULL-group analogue
    V(eta,nu) = sum_{r in F_p^*} e_p(eta r^2 + nu r) should have C = O(1),
    since V is a genuine bounded-conductor (Gauss/Salie-type) object.
    FALSIFIED IF the full-group version also misbehaves.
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


def boundary_prime(n):
    p = n * n
    p += (1 - p) % n
    while not is_prime(p):
        p += n
    return p


def ep(x, p):
    return cmath.exp(2j * math.pi * (x % p) / p)


def main():
    print("=" * 100)
    print("FKM conductor check: is |sum_nu K(nu) conj(K(j nu))| <= C sqrt(p) with C absolute?")
    print("  K = W/sqrt(n)  (exact weight-0 normalisation: sum_nu |W|^2 = p n)")
    print("=" * 100)

    print()
    print("F1 -- SUBGROUP family  W(eta,nu) = sum_{r in mu_n} e_p(eta r^2 + nu r)")
    print(f"{'n':>5} {'p':>7} {'eta':>4} {'j':>3} {'|sum K K_j|':>13} "
          f"{'sqrt p':>9} {'C':>9} {'C/p^0.25':>10}")
    rows = []
    for n in (8, 16, 32, 64):
        p = boundary_prime(n)
        mu = subgroup(n, p)
        muset = set(mu)

        def W(eta, nu):
            return sum(ep(eta * pow(r, 2, p) + nu * r, p) for r in mu)

        # pick a j with lambda = 1/j in mu_n if one exists (tier 2), else any j
        best = None
        for j in range(2, 8):
            lam = pow(j, p - 2, p)
            if lam in muset and lam not in (1, p - 1):
                best = j
                break
        j = best if best else 2
        for eta in (1, 3):
            tot = sum(W(eta, nu) * W(eta, (j * nu) % p).conjugate()
                      for nu in range(p)) / n
            C = abs(tot) / math.sqrt(p)
            rows.append((n, p, C))
            print(f"{n:>5} {p:>7} {eta:>4} {j:>3} {abs(tot):>13.3f} "
                  f"{math.sqrt(p):>9.3f} {C:>9.4f} {C/p**0.25:>10.4f}")

    print()
    print("F2 -- FULL-GROUP analogue  V(eta,nu) = sum_{r in F_p^*} e_p(eta r^2 + nu r)")
    print("     (bounded conductor: a genuine Gauss/Salie-type object)")
    print(f"{'p':>7} {'eta':>4} {'j':>3} {'|sum K K_j|':>13} {'sqrt p':>9} {'C':>9}")
    for n in (8, 16, 32, 64):
        p = boundary_prime(n)
        allr = list(range(1, p))

        def V(eta, nu):
            return sum(ep(eta * pow(r, 2, p) + nu * r, p) for r in allr)

        # exact L2 norm for the full-group object
        nrm = sum(abs(V(1, nu)) ** 2 for nu in range(p)) / p
        for eta in (1,):
            j = 2
            tot = sum(V(eta, nu) * V(eta, (j * nu) % p).conjugate()
                      for nu in range(p)) / nrm
            C = abs(tot) / math.sqrt(p)
            print(f"{p:>7} {eta:>4} {j:>3} {abs(tot):>13.3f} "
                  f"{math.sqrt(p):>9.3f} {C:>9.4f}")

    print()
    print("=" * 100)
    print("VERDICT")
    print("=" * 100)
    cs = [r[2] for r in rows]
    print(f"subgroup family: C ranges {min(cs):.4f} .. {max(cs):.4f} over "
          f"n = 8..64 (p = {rows[0][1]} .. {rows[-1][1]})")
    growth = max(cs) / min(cs)
    print(f"  growth factor across the range: {growth:.2f}x")
    print(f"  F1 {'CONFIRMED (C grows -> conductor not O(1))' if growth > 2 else 'REFUTED (C looks bounded)'}")
    print()
    print("If C grows, the subgroup indicator is the culprit: expanding")
    print("1_{mu_n} into (p-1)/n multiplicative characters gives that many")
    print("bounded-conductor sheaves, and summing over them IS Layer 2 --")
    print("the corpus's known open mixing problem, not a new object.")


if __name__ == "__main__":
    main()
