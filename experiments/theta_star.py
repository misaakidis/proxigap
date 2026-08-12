#!/usr/bin/env python3
"""Discharging Theta* -- or finding out what it really is.

The theta counting bound used by ACC.THETA (2^37.8) and by Thms 185/186'/187:

  #(L_p ∩ rB)  <=  e^{pi r^2/s^2} * (s^m / det L_p) * Theta_{L_p*}(s),
  Theta_{L*}(s) := sum_{y in L*} e^{-pi s^2 |y|^2},   s := p^{1/m}  (so s^m/det = 1).

L_p = {v in Z^m : <v, w> = 0 mod p},  w = (1, omega, ..., omega^{m-1}) mod p.
Its dual is L_p* = Z^m + Z*(w/p).  So

  Theta* - 1  =  [Z^m tail]  +  sum_{j=1}^{p-1} e^{-pi s^2 d_j^2} (1 + ...),
  d_j := dist(j*w/p, Z^m) = || (j*omega^i mod± p) ||_2 / p.

This script asks: what does Theta* <= 1 + eps actually REQUIRE, and is that a
free fact, a computable fact, or another instance of the program's own problem?
"""
from math import log, log2, exp, pi, sqrt, lgamma

M = 128
L2P = 252.15


def log2_ball_vol(m, r):
    """log2 vol of the m-ball of radius r."""
    return (m / 2) * log2(pi) + m * log2(r) - lgamma(m / 2 + 1) / log(2)


def main():
    p = 2.0 ** L2P
    s = 2.0 ** (L2P / M)
    s2 = s * s
    print(f"m = {M}, log2 p = {L2P}, s = p^(1/m) = {s:.4f}, s^2 = {s2:.4f}")
    print(f"  (s^m/det L_p = 1 exactly by the choice of s)\n")

    print("PART 1 -- what the Z^m part of the dual contributes")
    tail = 2 * M * exp(-pi * s2)
    print(f"  2m*e^{{-pi s^2}} = {tail:.3e}   -> the Z^m part is 1 + {tail:.1e}: FREE\n")

    print("PART 2 -- what the p-1 nontrivial cosets require")
    for eps in (0.016, 0.1, 1.0):
        d_crit = sqrt(log(1 / eps) / (pi * s2)) if eps < 1 else 0.0
        print(f"  to keep sum_j e^{{-pi s^2 d_j^2}} < {eps:5.3f}: need every d_j > "
              f"{d_crit:.4f}")
        if d_crit > 0:
            # how many j are expected below that, by the Gaussian heuristic?
            lg = log2(p) + log2_ball_vol(M, d_crit)
            print(f"      expected #{{j : d_j <= {d_crit:.4f}}} = p * vol(ball) = "
                  f"2^{lg:.1f}")
    print()

    print("PART 3 -- lambda_1(L_p*) and the resulting Theta*, by the Gaussian heuristic")
    # solve p * vol(ball radius r) = 1
    lo, hi = 1e-3, 5.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if log2(p) + log2_ball_vol(M, mid) > 0:
            hi = mid
        else:
            lo = mid
    lam = lo
    print(f"  lambda_1(L_p*) ~ {lam:.4f}   (covol(L_p*) = 1/p)")
    contrib = 2 * M * exp(-pi * s2 * lam * lam)
    print(f"  Theta* - 1 ~ 2m*e^{{-pi s^2 lambda_1^2}} = {contrib:.3e}")
    print(f"  -> heuristically Theta* = 1 + {contrib:.1e}, against the 0.016 needed"
          f" by Thm 185: {log2(0.016/contrib):.0f} bits of margin\n")

    print("PART 4 -- THE CATCH: what a violating j would be")
    d_crit = sqrt(log(1 / 0.016) / (pi * s2))
    coord = d_crit / sqrt(M)
    print(f"  a single j with d_j < {d_crit:.4f} breaks Thm 185's shell count.")
    print(f"  d_j < {d_crit:.4f} means || (j, j*omega, ..., j*omega^127) mod± p ||_2 "
          f"< {d_crit:.4f} p,")
    print(f"  i.e. ALL 128 coordinates within ~{100*coord:.2f}% of a multiple of p:")
    print(f"  a SIMULTANEOUS DIOPHANTINE APPROXIMATION to the geometric progression.")
    print(f"  Expected count over all j: 2^{log2(p) + log2_ball_vol(M, d_crit):.1f}"
          f"  -- i.e. certainly none, HEURISTICALLY.")
    print()
    print("  But 'no j in an exponentially large range makes a 128-dimensional")
    print("  simultaneous approximation exceptionally good' is a MAX-over-one-modulus")
    print("  statement with mean far below proof -- the SAME genre as the wall itself,")
    print("  transposed to the dual lattice.")
    print()

    print("PART 5 -- unconditional fallbacks, priced")
    lam1_L = 2.0 ** (L2P / M)
    print(f"  (a) sparsity floor: |N(v)| <= ||v||^m and p | N(v) => "
          f"lambda_1(L_p) >= p^(1/m) = {lam1_L:.3f} (||x||^2 >= 16). UNCONDITIONAL.")
    r = sqrt(M)
    pack = M * log2(1 + 2 * r / lam1_L)
    print(f"  (b) packing bound #(L∩rB) <= (1+2r/lambda_1)^m at r=sqrt(m): "
          f"2^{pack:.1f} -- worse than trivial 3^m = 2^{M*log2(3):.1f}.")
    for q in (16, 27):
        pk = M * log2(1 + 2 * sqrt(q) / lam1_L)
        print(f"  (c) packing at the shell ||x||^2 <= {q}: 2^{pk:.1f} "
              f"(need < 2^8 for the orbit argument) -- USELESS.")
    print("  -> no unconditional route to the shell counts. Theta* is load-bearing.")

    print()
    print("PART 6 -- WHAT IS AND IS NOT AFFECTED")
    print("  Theta*-FREE (unaffected):")
    print("    * the GAS side / flagship refutation (CS25 Thm 4.18: pure counting)")
    print("    * the coset CONSTRUCTIONS (lower bounds; explicit families)")
    print("    * the rung-ladder identity and rung refutations (constructions only)")
    print("    * lambda_1(L_p)^2 >= 16, the sparsity floor")
    print("    * the quenched/annealed measurement (empirical)")
    print("  Theta*-CONDITIONAL (fenced):")
    print("    * Thm 185 (lambda_1^2 >= 28), Thm 186' (harith closure),")
    print("      Thm 187 (crystal-phase upper side), ACC.THETA's 2^37.8")


if __name__ == "__main__":
    main()
