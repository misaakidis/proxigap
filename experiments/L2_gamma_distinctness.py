#!/usr/bin/env python3
r"""ATTACK ON L2 -- the gamma-distinctness input of the coset ladder.

WHAT L2 NEEDS.  The ladder (notes/THEOREM_B_norm_descent_20260812.md section 3) gives
    eps_mca(C, delta_N) >= |{ gamma_B : B subset mu_N, |B| = r }| / q,   gamma_B = -sum_{b in B} b,
with r = rho*N + 1 and delta_N = 1 - rho - 1/N.  The rung FIRES iff that image exceeds
eps* * q = q * 2^-128.  [KKH26] Lemma 1 supplies injectivity but only under p > (N/2)^(N/4),
i.e. only for N <= 128 -- and every N = 128 rung is safe.  So the ladder's biting rung
(N = 256, or 512 at rho = 1/16) has no proof.  THIS SCRIPT SUPPLIES ONE, FOR ALMOST ALL p.

THE ARGUMENT (averaging over the field, not over the family).

  Coordinates.  Phi_N(x) = x^{N/2} + 1, so {zeta^beta}_{beta < d} (d := N/2) is a Z-basis of
  Z[zeta_N], and for B subset mu_N,
        sum_{b in B} b  =  Psi(eps_B),   eps_B(beta) := 1_B(beta) - 1_B(beta + d) in {-1,0,1},
  where Psi : Z^d -> F_p is the ring reduction zeta -> w.  Two subsets share a gamma iff their
  eps's differ by an element of ker Psi.  So

        |image|  >=  |E| / (1 + K_p),     K_p := #{ eta in D \ {0} : Psi(eta) = 0 },

  E := the achievable eps's, D := E - E the difference set.

  Counting bad primes.  For eta != 0 the element x_eta = sum_beta eta_beta zeta^beta is NONZERO
  in Z[zeta_N] (Z-basis), and Psi(eta) = 0 forces p | N(x_eta).  Lemma B2 bounds the norm:
        |N(x_eta)| <= (||eta||_2^2)^{d/2},
  so x_eta has at most (d/2)*log2||eta||^2 / (B-1) prime divisors above 2^{B-1}.  Hence

        #{ (eta, p) : p admissible in (2^{B-1}, 2^B),  Psi_p(eta) = 0 }  <=  |D| * nu_max,

  and dividing by the number P of admissible primes bounds the AVERAGE K_p.  This beats the
  pointwise norm bound because it never asks any single norm to be smaller than p -- it only
  asks that the SAME prime cannot divide too many of the 3^d norms at once.

TWO FAMILIES.
  BOX   E = {eps in {0,1}^d}: the maximal family whose differences stay in {-1,0,1}^d.
        Smallest |D| (3^d), so the strongest averaging -- but |E| is capped by wt(eps) <= r,
        which bites at low rate.
  FULL  E = all achievable eps in {-1,0,1}^d: largest |E|, but D grows to {-2,...,2}^d.

Requirement (worst case p < 2^B):   log2|image|  >  B - 128.
"""
import math
from math import comb, log2


def log2_sum_binoms(d, wmax, parity):
    """log2 of sum_{w <= wmax, w = parity mod 2} C(d, w)."""
    tot = sum(comb(d, w) for w in range(parity % 2, min(wmax, d) + 1, 2))
    return log2(tot) if tot else float("-inf")


def log2_sum_signed(d, smax, parity):
    """log2 of sum_{s <= smax, s = parity mod 2} C(d,s) * 2^s  (eps in {-1,0,1}^d, s nonzeros)."""
    tot = sum(comb(d, s) * 2 ** s for s in range(parity % 2, min(smax, d) + 1, 2))
    return log2(tot) if tot else float("-inf")


def n_admissible_primes(B, nbits_domain=20):
    """log2 #{p prime in (2^{B-1}, 2^B) : 2^nbits_domain | p-1}, via pi(x;q,1) ~ x/(phi(q) ln x)."""
    lo, hi = 2 ** (B - 1), 2 ** B
    phi = 2 ** (nbits_domain - 1)
    cnt = hi / (phi * math.log(hi)) - lo / (phi * math.log(lo))
    return log2(cnt)


def analyse(rho, N, B, family, eps_star_exp=128, nbits_domain=20):
    d, r = N // 2, int(rho * N) + 1
    smax = min(r, 2 * d - r, d)
    if family == "BOX":
        logE = log2_sum_binoms(d, smax, r % 2)
        logD = d * log2(3)                       # {-1,0,1}^d
        Wmax = d                                 # ||eta||^2 <= d
    else:
        logE = log2_sum_signed(d, smax, r % 2)
        logD = min(d * log2(5),                  # {-2,...,2}^d
                   log2(sum(comb(d, t) * 4 ** t
                            for t in range(0, min(d, 2 * smax) + 1))))
        Wmax = min(4 * smax, 4 * d)
    nu = max(1.0, (d / 2) * log2(Wmax) / (B - 1))
    logP = n_admissible_primes(B, nbits_domain)
    logK = logD + log2(nu) - logP                # log2 of the AVERAGE kernel size per prime
    return dict(d=d, r=r, smax=smax, logE=logE, logD=logD, Wmax=Wmax, nu=nu,
                logP=logP, logK=logK)


def main():
    NBITS = 20
    print("=" * 108)
    print("L2 -- gamma-DISTINCTNESS OF THE COSET LADDER, BY AVERAGING OVER THE FIELD")
    print("=" * 108)
    print("  rung fires for a (1 - 2^-t) fraction of admissible primes iff")
    print("      log2|E| - log2(1 + 2^(logK + t))   >   B - 128        [worst case p < 2^B]\n")

    RUNGS = [(0.5, 256), (0.25, 256), (0.125, 256), (0.0625, 512)]
    for B in (253, 254, 255):
        print(f"  {'':2}FIELD RANGE p in (2^{B-1}, 2^{B}),  2^{NBITS} | p-1,"
              f"  need log2|image| > {B - 128}")
        print(f"    {'rho':>7} {'N':>5} {'fam':>5} {'r':>4} {'log2|E|':>9} {'log2|D|':>9}"
              f" {'nu':>5} {'log2 P':>8} {'log2 K':>9} {'log2 image':>11}"
              f" {'need':>6} {'MARGIN':>8}  verdict")
        for rho, N in RUNGS:
            for family in ("BOX", "FULL"):
                a = analyse(rho, N, B, family, nbits_domain=NBITS)
                t = 10.0                                   # 1 - 2^-10 of primes
                K = 2 ** (a["logK"] + t)
                logimg = a["logE"] - log2(1 + K)
                need = B - 128
                margin = logimg - need
                verdict = "FIRES" if margin > 0 else "short"
                print(f"    {rho:>7.4f} {N:>5} {family:>5} {a['r']:>4} {a['logE']:>9.1f}"
                      f" {a['logD']:>9.1f} {a['nu']:>5.2f} {a['logP']:>8.1f}"
                      f" {a['logK']:>9.1f} {logimg:>11.1f} {need:>6} {margin:>8.1f}"
                      f"  {verdict}")
        print()

    print("=" * 108)
    print("THE DECIDING CELLS, SPELLED OUT")
    print("=" * 108)
    for rho, N, B in ((0.5, 256, 253), (0.25, 256, 253)):
        a = analyse(rho, N, B, "BOX", nbits_domain=NBITS)
        print(f"\n  rho = {rho}, rung N = {N}, p in (2^{B-1}, 2^{B}):")
        print(f"    d = N/2 = {a['d']},  r = rho*N+1 = {a['r']}")
        print(f"    E = {{eps in {{0,1}}^{a['d']} : wt = {a['r']%2} mod 2, wt <= {a['smax']}}},"
              f"  |E| = 2^{a['logE']:.2f}")
        print(f"    D = E - E subset {{-1,0,1}}^{a['d']},  |D| < 3^{a['d']} = 2^{a['logD']:.1f},"
              f"  ||eta||^2 <= {a['Wmax']}")
        print(f"    |N(x_eta)| <= {a['Wmax']}^{a['d']//2} = 2^{(a['d']/2)*log2(a['Wmax']):.0f}"
              f"  ==>  at most {a['nu']:.2f} prime divisors above 2^{B-1}")
        print(f"    bad (eta, p) pairs <= 2^{a['logD'] + log2(a['nu']):.1f};"
              f"  admissible primes P = 2^{a['logP']:.1f}")
        print(f"    ==> fraction of primes with ANY kernel element <= 2^{a['logK']:.1f}")
        print(f"    ==> for >= 1 - 2^{a['logK']:.0f} of admissible p, Psi is INJECTIVE on"
              f" {{-1,0,1}}^{a['d']}, so")
        print(f"        |image| = |E| = 2^{a['logE']:.2f}  and  eps_mca >="
              f" 2^{a['logE']:.2f}/2^{B} = 2^{a['logE'] - B:.2f}  >  2^-128"
              f"   [margin {a['logE'] - B + 128:.2f} bits]")

    print("\n" + "=" * 108)
    print("HOW FAR ARE THE LOW RATES?  (optimizing the family shape)")
    print("=" * 108)
    print("  Interpolate: fix a sign pattern sigma, let u coordinates be sign-FREE.")
    print("    u = 0   -> the BOX  (differences in {-1,0,1}^d, smallest |D|, smallest |E|)")
    print("    u = d   -> the FULL family (differences in {-2,..,2}^d)")
    print("  |E| grows with u, |D| grows faster; the optimum is where K crosses 1.\n")
    print(f"    {'B':>4} {'rho':>7} {'N':>5} {'best u':>7} {'log2|E|':>9} {'log2|D|':>9}"
          f" {'log2 K':>8} {'log2 image':>11} {'need':>6} {'BEST MARGIN':>12}")
    for B in (253, 255, 256):
      logP = n_admissible_primes(B, NBITS)
      for rho, N in RUNGS:
        d, r = N // 2, int(rho * N) + 1
        smax = min(r, 2 * d - r, d)
        best = None
        for u in range(0, d + 1, 1):
            # |E_u| : s nonzeros, i of them inside U (2 sign choices), s-i outside (1 choice)
            E = sum(comb(u, i) * 2 ** i * comb(d - u, s - i)
                    for s in range(r % 2, smax + 1, 2) for i in range(0, min(u, s) + 1))
            if E == 0:
                continue
            # |D_u| : a coords in U with any of 4 nonzero values, b outside with any of 2
            D = sum(comb(u, a) * 4 ** a * comb(d - u, b) * 2 ** b
                    for a in range(0, u + 1)
                    for b in range(0, min(d - u, 2 * smax - a) + 1))
            W = min(4 * smax, 4 * d)
            nu = max(1.0, (d / 2) * log2(W) / (B - 1))
            logK = log2(D) + log2(nu) - logP
            logimg = log2(E) - log2(1 + 2 ** min(logK + 10, 400))
            if best is None or logimg > best[1]:
                best = (u, logimg, log2(E), log2(D), logK)
        u, logimg, logE, logD, logK = best
        margin = logimg - (B - 128)
        print(f"    {B:>4} {rho:>7.4f} {N:>5} {u:>7} {logE:>9.1f} {logD:>9.1f}"
              f" {logK:>8.1f} {logimg:>11.1f} {B - 128:>6} {margin:>12.1f}"
              f"  {'FIRES' if margin > 0 else 'short'}")
      print()

    print("\n" + "=" * 108)
    print("IS IT CHECKABLE FOR A CONCRETE FIELD?")
    print("=" * 108)
    d = 128
    for B in (253, 255):
        print(f"  p ~ 2^{B}:  expected #kernel vectors in the box = 3^{d}/p ="
              f" 2^{d * log2(3) - B:.1f}   -> empty, comfortably")
    print("  NOTE: the Gaussian-heuristic lambda_1 ~ sqrt(d/2*pi*e)*p^(1/d) ="
          f" {math.sqrt(d / (2 * math.pi * math.e)) * 2 ** (253 / d):.1f} is CLOSE to the box's")
    print("  circumradius sqrt(d) = %.1f, but that comparison is not the right test -- the"
          % math.sqrt(d))
    print("  Euclidean ball of that radius has vastly more volume than the 3^d box.  The count")
    print("  3^d/p above is the right test, and it is the one the averaging theorem makes rigorous.")
    print("  Practically: deciding 'does ker Psi meet {-1,0,1}^128' is an SVP-flavoured problem in")
    print("  dimension 128, squarely in BKZ range -- so for a CONCRETE prime the hypothesis is")
    print("  checkable, not merely almost-always true.")


if __name__ == "__main__":
    main()
