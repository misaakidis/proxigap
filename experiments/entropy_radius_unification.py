#!/usr/bin/env python3
r"""THE UNIFICATION CHECK: is the banked attack envelope just the q-ary entropy radius,
and is the comb-period conjecture that same radius evaluated at the phase boundary?

Two claims to test numerically:

  (A) The banked C-S proved-fail column {0.4950, 0.7459, 0.8722, 0.9358} at the witness
      family (log2 p ~ 199.9, n = 2^41) is EXACTLY the entropy radius
          delta_E :  H_q(delta_E) = 1 - rho - 128/(n log2 q),
      i.e. the radius at which the annealed count of near words on a line crosses
      2^-128 * q  (CS25 Lemma 1 upper bound  q^{H_q(delta) n - n + k}).

  (B) At the prize cell (n = 2^20, log2 q -> 256 = u*), the rho = 1/2 entropy radius is
      1/2 - 1/256 - O(1/n)  --  the corpus's conjectured comb period.  If (A) and (B)
      both hold, the apparent contradiction "comb 0.4961 > proved-fail 0.4950" dissolves:
      the two numbers live at different cells, and gas and crystal agree at the boundary.

H_q(d) = d log_q(q-1) - d log_q d - (1-d) log_q(1-d) = d + H2(d)/log2 q  up to 2^-L terms.
"""
from math import log2

def H2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * log2(x) - (1 - x) * log2(1 - x)

def Hq(d, L):
    # log_q(q-1) = 1 - O(2^-L): below double precision for L >= 60
    return d + H2(d) / L

def entropy_radius(rho, L, n, lam=128.0):
    target = 1.0 - rho - lam / (n * L)
    lo, hi = 1e-9, 1.0 - 1e-9
    for _ in range(200):
        mid = (lo + hi) / 2
        if Hq(mid, L) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

def main():
    print("=== (A) THE BANKED WITNESS CELL: log2 p = 199.9, n = 2^41 ===")
    banked = {0.5: 0.4950, 0.25: 0.7459, 0.125: 0.8722, 0.0625: 0.9358}
    print(f"  {'rho':>7} {'entropy radius':>15} {'banked C-S':>11} {'match?':>7}")
    for rho, b in banked.items():
        dE = entropy_radius(rho, 199.9, 2**41)
        print(f"  {rho:>7} {dE:>15.4f} {b:>11.4f} "
              f"{'YES' if abs(dE - b) < 5e-4 else 'NO':>7}")

    print("\n=== (B) THE PRIZE CELL: n = 2^20, log2 q in {254, 255, 256} ===")
    print(f"  {'rho':>7} {'L=254':>9} {'L=255':>9} {'L=256':>9}")
    for rho in (0.5, 0.25, 0.125, 0.0625):
        row = [entropy_radius(rho, L, 2**20) for L in (254, 255, 256)]
        print(f"  {rho:>7} " + " ".join(f"{d:>9.5f}" for d in row))

    print("\n=== (C) THE COMB COMPARISON at rho = 1/2 ===")
    n = 2**20
    comb = 0.5 - 1/256 - 1/n
    dE = entropy_radius(0.5, 256.0, n)
    print(f"  comb-period conjecture 1/2 - 1/256 - 1/n = {comb:.7f}")
    print(f"  entropy radius at the boundary L = 256   = {dE:.7f}")
    print(f"  difference = {dE - comb:+.2e}   (the conjecture's -1/n is a finite-size")
    print(f"  correction below the leading entropy solve; the 128/(nL) term is "
          f"{128/(n*256):.2e})")

if __name__ == "__main__":
    main()
