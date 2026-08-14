#!/usr/bin/env python3
r"""WHAT HAPPENS AT THE THEORETICAL LIMIT: two competing mechanisms, and
which one fixes delta* at the prize's domain and rates.

The literature (fetched 2026-08-14) settles the qualitative picture:

 [CS25]  Crites-Stewart, "On Reed-Solomon Proximity Gaps Conjectures",
         eprint 2025/2046.  DISPROVES the correlated-agreement up-to-capacity
         conjecture of BCIKS, the MUTUAL correlated agreement up-to-capacity
         conjecture of WHIR (our exact object), and DEEP-FRI's
         list-decodability up-to-capacity.  Proposes replacements up to the
         LIST-DECODING CAPACITY bound 1 - H_q(rho).
 [Kam26] Kambire, arXiv 2604.09724, and eprint 2026/782 "Failure of
         proximity gaps close to capacity": for RS over a MULTIPLICATIVE
         SUBGROUP of a prime field -- exactly the prize's smooth domain --
         proximity gaps fail at radii O(1/log n) below capacity, via an
         additive-combinatorics lemma on SUMS OF ROOTS OF UNITY.  At gap
         eta the construction puts 2^{Omega_rho(1/eta)} close points on one
         affine line.

So delta* is set by whichever mechanism first pushes eps_mca above
eps* = 2^-128:

  (A) ENTROPY / q-ary GV.  eps ~ C(n,t) q^{-s}: unsafe once the surplus
      cannot pay the entropy of the erasure pattern.  Gap below capacity
      eta_A = H2(rho)/log2 q.   [our banked formula = CS25's 1 - H_q(rho)]
  (B) ROOTS OF UNITY.  n^{c_rho} close points on a line at eta = Theta(1/log n).
      Breaches 2^-128 iff n^{c_rho} > q*2^-128 = 2^127, i.e.
      c_rho > 127 / log2 n.

This script computes both, per rate and per block length, and reports which
binds.  The whole two-sided determination the prize asks for is the
comparison of these two numbers.
"""
import math

B_BITS = 255          # log2 |F|, |F| < 2^256
SEC = 128
RATES = [0.5, 0.25, 0.125, 0.0625]


def H2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * math.log2(x) - (1 - x) * math.log2(1 - x)


def main():
    print("THE THEORETICAL LIMIT: two mechanisms, one delta*\n")
    print(f"  |F| < 2^256 (b = {B_BITS}), eps* = 2^-{SEC}\n")

    print("  (A) entropy / q-ary GV threshold: eta_A = H2(rho)/b")
    print("      rho     H2(rho)    eta_A        delta*_A = 1-rho-eta_A")
    for r in RATES:
        eA = H2(r) / B_BITS
        print(f"     {r:6.4f}  {H2(r):7.5f}  {eA:.7f}     {1 - r - eA:.7f}")

    print("\n  (B) roots-of-unity failure: n^{c_rho} close points at"
          " eta = Theta(1/log n)")
    print("      breaches eps* iff  c_rho > c_crit := "
          f"{SEC - 1}/log2(n)")
    print("      log2 n     n          c_crit   comment")
    for ln in (20, 24, 28, 32, 36, 40, 41):
        c = (SEC - 1) / ln
        note = "prize instance" if ln == 20 else (
            "top of allowed range (k <= 2^40)" if ln in (40, 41) else "")
        print(f"      {ln:6d}  2^{ln:<8d}  {c:7.3f}   {note}")

    print("\n  WHICH BINDS?  (B) fixes delta* only if its construction")
    print("  reaches down to eta_A; at eta = Theta(1/log n) it sits far")
    print("  ABOVE eta_A, so at the prize instance it kills the CONJECTURE")
    print("  without breaching the PRIZE.  Quantitatively, at n = 2^20:")
    ln = 20
    for r in RATES:
        eA = H2(r) / B_BITS
        # points the construction yields at the entropy gap, if it extended
        # there: 2^{a/eta} with a the (unknown) constant.  Report the value
        # of a at which the two thresholds coincide.
        a_cross = (SEC - 1) * eA
        print(f"     rho={r:6.4f}:  eta_A = {eA:.6f};  the two mechanisms"
              f" coincide at constant a_rho = {a_cross:.4f}")
    print("\n     i.e. (B) determines delta* iff its constant a_rho exceeds"
          " ~H2(rho)/2,")
    print("     since a_cross = 127*H2(rho)/255 = 0.498*H2(rho).")

    print("\n  MARGIN AGAINST (B) SHRINKS WITH n:")
    print("      c_crit = 127/log2(n) falls from 6.35 at n=2^20 to 3.10 at")
    print("      n=2^41, so the largest instances the prize allows are the")
    print("      ones where the roots-of-unity exponent has least room.")

    print("\n  STATUS OF THE FOUR PRIZE RATES under the corrected picture:")
    print("      rho     delta*_A (= 1 - H_q(rho), CS25's proposed bound)")
    for r in RATES:
        print(f"     {r:6.4f}  {1 - r - H2(r) / B_BITS:.6f}")


if __name__ == "__main__":
    main()
