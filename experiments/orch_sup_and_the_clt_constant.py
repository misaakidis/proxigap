#!/usr/bin/env python3
"""Two exact checks prompted by the sup/inf + Stirling-via-Poisson links.

A. WELL-POSEDNESS.  Lambda(C, delta) = N(floor(delta*n)) is a step function on
   the 1/n grid, so the admissible set {delta : N(floor(delta n)) <= B} is the
   HALF-OPEN interval [0, (j*+1)/n).  Consequences are printed exactly: no
   largest admissible delta exists, and no single value satisfies both halves
   of the paper's own resolution criterion.

B. THE CONSERVATION CONSTANT IS A LOCAL-CLT POINT MASS.  Last round's numerical
   observation lambda(p) * 2^{m(p)} = 2^4.83 is upgraded to an identity:

       lambda(p) * 2^{m(p)}  =  2^B / C(B-1, B/2)
                             =  2 / P[Bin(B, 1/2) = B/2]
                             ~  sqrt(2 pi B)

   with p cancelling identically (abundance ~ 1/p, budget ~ p).  B = block
   count.  No Stirling approximation is used in the identity; the sqrt(2 pi B)
   is only the asymptotic, and both are printed side by side.
"""

from math import comb, log2, pi, sqrt

N_BITS = 20
N = 1 << N_BITS
JSTAR = 520192          # largest radius with class value under budget
BUDGET_BITS = 128


def part_a():
    print("=" * 74)
    print("A. THE SUPREMUM IS NOT ATTAINED, AND NEITHER CANDIDATE RESOLVES")
    print("=" * 74)
    print(f"   n = 2^{N_BITS}; suppose j* = {JSTAR} is the largest radius with")
    print(f"   N(j) <= eps*|F|.  Lambda(C, delta) = N(floor(delta*n)), so:\n")
    lo, hi = JSTAR / N, (JSTAR + 1) / N
    mid = (JSTAR + 0.5) / N
    print(f"   admissible set = [0, {hi:.12f})   (half-open)")
    print(f"   sup            = {hi:.12f} = (j*+1)/n")
    print(f"   corpus's stated delta* = {lo:.12f} = j*/n\n")
    for name, d in (("j*/n          ", lo),
                    ("(j*+0.5)/n    ", mid),
                    ("(j*+1)/n = sup", hi)):
        fl = int(d * N)
        adm = fl <= JSTAR
        # does 'for all delta > d, inadmissible' hold?
        allabove = (d >= hi)
        print(f"   delta = {name} = {d:.12f}: floor(delta n) = {fl:>7}, "
              f"admissible = {str(adm):>5}, "
              f"'all delta > this are inadmissible' = {allabove}")
    print()
    print("   => j*/n IS admissible but NOT largest: (j*+0.5)/n is admissible too.")
    print("   => sup IS the least upper bound but is NOT admissible.")
    print("   => NO delta satisfies both 'admissible' and 'everything above")
    print("      is inadmissible'.  The two halves of the paper's resolution")
    print("      criterion cannot be met by the same real number, for the")
    print("      trivial reason that Lambda is constant on [j/n, (j+1)/n).")
    print("   The well-posed object is the INTEGER j*, or the sup with the")
    print("   inequality stated strictly.")


def part_b():
    print()
    print("=" * 74)
    print("B. THE CONSERVATION CONSTANT IS A CENTRAL BINOMIAL POINT MASS")
    print("=" * 74)
    print("   lambda(p) := 2^256 / p            (annealed sporadic abundance)")
    print("   2^m(p)    := eps*|F| / C(127,64)  (margin factor)")
    print("   product   = 2^256/p * p/(2^128 C(127,64)) = 2^128 / C(127,64)")
    print("             -- p cancels IDENTICALLY, which is why it is conserved.\n")
    prod = 2 ** BUDGET_BITS / comb(127, 64)
    P = comb(128, 64) / 2 ** 128
    print(f"   2^128 / C(127,64)              = {prod:.6f}  = 2^{log2(prod):.4f}")
    print(f"   2 / P[Bin(128,1/2) = 64]       = {2/P:.6f}")
    print(f"   sqrt(2 pi B) at B = 128        = {sqrt(2*pi*128):.6f}   (asymptotic)")
    print(f"   identity exact?  {abs(prod - 2/P) < 1e-9}\n")
    print("   General B (block count), exact vs the local-CLT asymptotic:")
    print(f"   {'B':>6} {'2^B/C(B-1,B/2)':>18} {'sqrt(2 pi B)':>14} {'ratio':>10}")
    for B in (8, 16, 32, 64, 128, 256, 512):
        ex = 2 ** B / comb(B - 1, B // 2)
        ap = sqrt(2 * pi * B)
        print(f"   {B:>6} {ex:>18.6f} {ap:>14.6f} {ex/ap:>10.6f}")
    print()
    print("   => ABUNDANCE x MARGIN = sqrt(2 pi B), the Stirling/local-CLT")
    print("      constant, exactly 2/P(central binomial).  The 4.83-bit margin")
    print("      and the Poisson abundance are the SAME normalisation seen")
    print("      from two sides; that is why the product is p-independent.")


if __name__ == "__main__":
    part_a()
    part_b()
