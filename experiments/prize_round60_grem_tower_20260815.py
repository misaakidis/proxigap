#!/usr/bin/env python3
"""
ROUND 60 -- the universality class: the code crystal is a GREM whose hierarchy is the fold tower.

THE PATTERN the user names -- determinate, then a band of uncertainty, then explosion -- is the
three-phase structure of a constrained random system near freezing.  The question is WHICH such
system, because the known solutions differ completely by class.

DIAGNOSIS (from what this programme has already proved):
  * transition order            FIRST (corpus PHASE.DIAGRAM.IS.ONE.BOUNDARY: phase coexistence,
                                latent heat 4.829 bits, critical nucleus d0 = 8192)
  * where the disorder lives    the BOUNDARY CONDITION (the received word), not the couplings
                                (corpus DISORDER.IS.BOUNDARY.NOT.COUPLINGS)
  * the counting structure       Maxwell / isostatic (R59): unique decoding, Elias, delta* are
                                three pricings of one count
  * the scale that fails         PREFACTOR, not exponent (corpus DEEP.BIRTHDAY.PREFACTOR)
  * hierarchy                    the 2-adic fold tower mu_2 < mu_4 < ... < mu_n -- 21 levels

That combination is not a spin glass (no coupling disorder, no RSB).  It is Derrida's
**GENERALIZED RANDOM ENERGY MODEL**:

    REM   =  independent energies, NO hierarchy        <->  RANDOM evaluation domain
    GREM  =  energies on a TREE, one level per scale   <->  SMOOTH domain (the fold tower)

and the GREM was solved exactly by Derrida & Gardner (1986): the free energy is the concave
envelope of the level (entropy, energy) pairs, and the system freezes LEVEL BY LEVEL, at the level
whose own entropy first fails to cover the demand.  Transposed:

    * a random domain has one level (the whole domain) and reaches CAPACITY   -- [AGL24], and
      [GG25] Thm 4.15 for MCA;
    * a smooth domain has log2(n) levels and freezes at the BINDING LEVEL: the smallest subgroup
      G <= mu_n whose own family entropy covers the budget eps*|F| = 2^127.

THE PREDICTION, computed below: the binding level s_min is the least power of two with
log2 C(s-1, rho*s) >= 127, and

    delta*(smooth)  <=  1 - rho - 1/s_min      [one tower level below capacity]

against the REM/Elias value H_q(delta) = 1 - rho.  This reproduces the banked value at rho = 1/2
and predicts a strictly deeper attack at the other three rates.
"""
import math


def log2binom(a, b):
    if b < 0 or b > a or a < 0:
        return float("-inf")
    return (math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)) / math.log(2)


def Hq(x, logq):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    q = 2.0 ** logq
    return (x * math.log(q - 1) - x * math.log(x) - (1 - x) * math.log(1 - x)) / math.log(q)


def solve(fn, target, lo=1e-12, hi=1 - 1e-12):
    for _ in range(300):
        mid = (lo + hi) / 2
        if fn(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def main():
    logn, logq, budget = 20, 255.0, 127.0
    n = 1 << logn
    print("=" * 100)
    print("§1  the GREM level table: each tower level's own entropy, and where it covers 2^127")
    print("=" * 100)
    for den in (2, 4, 8, 16):
        rho = 1 / den
        print(f"\n  rho = 1/{den}   (budget = 2^{budget:.0f} = eps*|F|)")
        print(f"    {'level j':>8} {'s = 2^j':>9} {'rho*s':>9} {'level entropy log2 C(s-1,rho s)':>32} "
              f"{'covers budget?':>15} {'radius 1-rho-1/s':>18}")
        smin = None
        for j in range(1, logn + 1):
            s = 1 << j
            r = rho * s
            if r != int(r):
                continue
            e = log2binom(s - 1, int(r))
            ok = e >= budget
            if ok and smin is None:
                smin = s
            if j >= 5 and j <= 12:
                print(f"    {j:>8} {s:>9} {int(r):>9} {e:>32.2f} {str(ok):>15} "
                      f"{1-rho-1/s:>18.9f}")
        print(f"    -> BINDING LEVEL s_min = {smin},  GREM freezing radius = "
              f"{1-rho-1/smin:.9f}")

    print()
    print("=" * 100)
    print("§2  GREM (smooth) vs REM (random domain): the hierarchy costs exactly one level")
    print("=" * 100)
    print(f"  {'rho':>6} {'s_min':>7} | {'GREM 1-rho-1/s_min':>19} {'REM/Elias H_q=1-rho':>21} "
          f"{'capacity':>10} | which binds?")
    for den in (2, 4, 8, 16):
        rho = 1 / den
        smin = None
        for j in range(1, logn + 1):
            s = 1 << j
            r = rho * s
            if r != int(r):
                continue
            if log2binom(s - 1, int(r)) >= budget:
                smin = s
                break
        grem = 1 - rho - 1 / smin
        elias = solve(lambda d: Hq(d, logq), 1 - rho)
        binds = "GREM (construction)" if grem < elias else "REM/Elias (counting)"
        print(f"  1/{den:<4} {smin:>7} | {grem:>19.9f} {elias:>21.9f} {1-rho:>10.7f} "
              f"| {binds}  (gap {abs(grem-elias):.2e})")

    print()
    print("=" * 100)
    print("§3  the freezing rule read as Derrida's concave envelope over the tower")
    print("=" * 100)
    print("  Derrida-Gardner: order the levels by (cumulative entropy, cumulative energy) and take")
    print("  the concave hull; the model freezes at the first vertex where the demand exceeds the")
    print("  available entropy.  Here the demand is the fixed budget 127 bits and the entropy of")
    print("  level j is s*H_2(rho) with s = 2^j, so the hull is a single crossing:")
    print()
    print(f"    {'rho':>6} {'H_2(rho)':>10} {'127/H_2(rho)':>14} {'next power of two':>19} "
          f"{'Stirling-corrected s_min':>25}")
    for den in (2, 4, 8, 16):
        rho = 1 / den
        H = -rho * math.log2(rho) - (1 - rho) * math.log2(1 - rho)
        raw = budget / H
        nxt = 1 << math.ceil(math.log2(raw))
        smin = None
        for j in range(1, logn + 1):
            s = 1 << j
            r = rho * s
            if r == int(r) and log2binom(s - 1, int(r)) >= budget:
                smin = s
                break
        print(f"    1/{den:<4} {H:>10.4f} {raw:>14.2f} {nxt:>19} {smin:>25}"
              f"{'   (Stirling costs one doubling)' if smin != nxt else ''}")


if __name__ == "__main__":
    main()
