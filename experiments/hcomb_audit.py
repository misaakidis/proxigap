#!/usr/bin/env python3
"""The (H-COMB) audit: exact numbers for the three levels.

L1: the budgeted object is the harith max-fibre Lambda_max at (256,129,1),
    not the list; the damage-theta bound re-founds Thm 186 as
    Lambda_max <= C(127,64) * (1 + 2^-8.66)   [mod Theta*].
L2: pigeonhole image bound => the MCA upper side at the flagship:
    #distinct bad gamma >= C(256,129)/Lambda_max > eps* p  for all p < 2^256.
L3: the annealed crossover: the corpus safe point (agreement k + 4097) vs
    the largest agreement gap a with E[#codewords near a random word] <= 2^-128.
"""
from math import lgamma, log, log2

n, k = 2**20, 2**19
LN2 = log(2)


def l2C(a, b):
    return (lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)) / LN2


def main():
    l2_f1 = l2C(127, 64)
    l2_sub = l2C(256, 129)
    infl = 2.0 ** (114.54 - l2_f1)            # damage-theta / f_1 at worst p
    l2_lmax = l2_f1 + log2(1 + infl)

    print("LEVEL 1 -- the harith closure (mod Theta*)")
    print(f"  log2 C(127,64) = {l2_f1:.4f};  damage-theta = 2^114.54 (weighted_wall.py)")
    print(f"  Lambda_max <= C(127,64)*(1 + 2^{log2(infl):.2f}) = 2^{l2_lmax:.4f}")
    print(f"  corpus target Lambda_max <= eps*p: needs log2 p >= {l2_lmax + 128:.3f}"
          f"  (entropy threshold is {l2_f1 + 128:.3f}) -> closed above it")
    print(f"  the wall N <= 1023 is BYPASSED: no bound on N is used anywhere.\n")

    print("LEVEL 2 -- the MCA upper side at the flagship")
    print(f"  log2 C(256,129) = {l2_sub:.4f}")
    l2_img = l2_sub - l2_lmax
    print(f"  image >= C(256,129)/Lambda_max = 2^{l2_img:.4f} distinct bad gamma")
    print(f"  vs eps*p < 2^128 for all p < 2^256:  MARGIN = {l2_img - 128:.3f} bits")
    print(f"  (uniform pricing N<=1023 gives fibre <= 2*f1, image >= "
          f"2^{l2_sub - l2_f1 - 1:.2f} < 2^128 -> uniform pricing FAILS for large p)\n")

    print("LEVEL 3 -- the annealed crossover vs the corpus safe point")
    print("  E[#codewords agreeing >= k+a with a random word] ~ C(n,k+a)*p^-a * p^k-ish")
    print(f"  {'log2 p':>8} {'a* (E=2^-128)':>14} {'delta_ann grid j':>17} "
          f"{'corpus j':>9} {'gap (grid pts)':>14} {'E at corpus pt (bits)':>21}")
    for l2p in (251.171, 252.15, 254.0, 255.0, 255.95, 256.0):
        # a* = smallest a with l2C(n, k+a) - a*l2p <= -128
        lo, hi = 1, 8000
        while lo < hi:
            mid = (lo + hi) // 2
            if l2C(n, k + mid) - mid * l2p <= -128:
                hi = mid
            else:
                lo = mid + 1
        astar = lo
        j_ann = n - k - astar
        Ecorpus = l2C(n, k + 4097) - 4097 * l2p
        print(f"  {l2p:8.3f} {astar:14d} {j_ann:17d} {520191:>9} "
              f"{520191 - j_ann:14d} {Ecorpus:21.1f}")
    print()
    print("  identity check: a* ~ (n + 128)/log2 p -> 1/2 - delta_ann ~ 1/log2|F|,")
    print("  continuous, no dyadic quantization. The construction (1/256) and the")
    print("  annealed bound (1/log2 p) MEET at log2 p = (l2C(n,k+4097)+128)/4097 =",
          f"{(l2C(n, k + 4097) + 128) / 4097:.3f}")
    print("  -> above that field size the corpus safe point is annealed-safe;")
    print("     below it the conjecture REQUIRES condensation (quenched << annealed),")
    print("     by up to", f"{l2C(n, k + 4097) - 4097 * 252.15:.0f}", "bits at the critical rung.")


if __name__ == "__main__":
    main()
