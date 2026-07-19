#!/usr/bin/env python3
"""The (V)-side crossover IS the audited reserve -- exactly, not approximately.

SELF-CORRECTION to `dictionary_m_w_delta_rho.md` sec 3-4.  There I derived the
diagonal/gas crossover as
    capacity - delta_x = c(rho)/ln q,   c(rho) = rho(1 - ln rho),
and reported that it "reproduces H_2(rho)/log_2 q to within 2% at rho = 1/8,
ratio -> 1 as rho -> 0".  The residual discrepancy was MY APPROXIMATION, not a
real gap.

WHERE IT CAME FROM.  I computed N/D with the TUPLE count n^kappa/kappa!.  The
object the prize actually counts is m-SUBSETS: the average fiber of E_w is
    A = C(n,m) / p^w,
and gas <=> A > 1.  For m a constant FRACTION of n (which is the prize regime,
m = (1-delta)n), C(n,m) and n^m/m! differ by exactly
    log2 C(n,m) = n H_2(m/n)   vs   log2(n^m/m!) = n[alpha log2(1/alpha) + alpha log2 e],
i.e. by n[(1-alpha)log2(1/(1-alpha)) - 1.4427 alpha] with alpha = m/n -- which is
precisely the H_2(rho) vs rho(1-ln rho)/ln2 gap I observed.  It vanishes as
alpha -> 0, which is why the ratio tended to 1.

THE EXACT STATEMENT.  Using the exact binomial:
    gas  <=>  C(n,m) > p^w
         <=>  n H_2(1-delta) > (capacity - delta) n log_2 q
         <=>  capacity - delta  <  H_2(1-delta)/log_2 q,
so the crossover is
    ** capacity - delta_x  =  H_2(1 - delta_x) / log_2 q **
and since delta_x -> capacity gives 1 - delta_x -> rho,
    ** capacity - delta_x  ~  H_2(rho)/log_2 q  =  THE RESERVE, EXACTLY. **

AND THE LINTER ALREADY COMPUTES IT.  `linter/stark_lint.py::mint_margin` is
    log2binom(n,m) + budget_bits - (w + ext) * log2(p),   w = m - k,
so `unsafe_floor_agreement` at budget_bits = 0, ext = 0 is EXACTLY the gas/
diagonal crossover.  The audited unsafe floor is the same locus with the
list-budget and extension-degree terms restored.

** So the (V)/moment side and the audited list-budget side are not merely
   "corroborating"; at budget 0 they are THE SAME INEQUALITY. **

PREDICTIONS (registered before running):
R1: solving C(n,m) = p^w exactly for delta_x reproduces H_2(rho)/log_2 q with
    ratio -> 1 as n grows, at EVERY rho -- including rho = 1/2 where my Stirling
    version was 22% off.  FALSIFIED IF a systematic gap survives at rho = 1/2.
R2: delta_x from the exact binomial equals the linter's unsafe_floor_agreement
    at budget_bits = 0, ext = 0, to within one lattice step in m.
    FALSIFIED IF they differ by more than 1.
R3: the audited floor (budget_bits, ext as deployed) is STRICTLY BELOW the
    crossover -- the budget makes the break easier, so the audited floor sits at
    smaller delta.  Report the separation in absolute delta.
"""

import math
import sys
from fractions import Fraction

sys.path.insert(0, "linter")


def log2binom(n, m):
    if m < 0 or m > n:
        return float("-inf")
    return (math.lgamma(n + 1) - math.lgamma(m + 1) - math.lgamma(n - m + 1)) / math.log(2)


def H2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * math.log2(x) - (1 - x) * math.log2(1 - x)


def crossover_m(n, k, p, budget_bits=0, ext=0):
    """largest m with log2C(n,m) + budget - (m-k+ext) log2 p > 0."""
    l2p = math.log2(p)

    def margin(m):
        return log2binom(n, m) + budget_bits - (m - k + ext) * l2p

    lo, hi = k, n
    if margin(lo) <= 0:
        return None
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if margin(mid) > 0:
            lo = mid
        else:
            hi = mid - 1
    return lo


def main():
    print("=" * 104)
    print("R1 -- exact binomial crossover vs the reserve H_2(rho)/log_2 q")
    print("=" * 104)
    print(f"{'n':>10} {'log2 p':>7} {'rho':>7} {'delta_x':>9} {'cap-d_x':>10} "
          f"{'H2(rho)/log2q':>14} {'ratio':>8}")
    for log2n in (12, 16, 20, 24):
        n = 2 ** log2n
        for log2p in (31, 64):
            p = 2 ** log2p
            for rho in (0.5, 0.25, 0.125):
                k = int(rho * n)
                m = crossover_m(n, k, p)
                if m is None:
                    print(f"{n:>10} {log2p:>7} {rho:>7.3f} {'none':>9}")
                    continue
                dx = 1 - m / n
                gap = (1 - rho) - dx
                res = H2(rho) / log2p
                print(f"{n:>10} {log2p:>7} {rho:>7.3f} {dx:>9.5f} {gap:>10.6f} "
                      f"{res:>14.6f} {gap/res:>8.4f}")
        print()

    print("=" * 104)
    print("R2 -- does it agree with the linter's unsafe_floor_agreement?")
    print("=" * 104)
    try:
        from stark_lint import unsafe_floor_agreement
        ok = True
        print(f"{'n':>10} {'rho':>6} {'p':>12} {'mine':>10} {'linter':>10} {'diff':>6}")
        for log2n in (16, 20):
            n = 2 ** log2n
            for rho in (0.5, 0.25):
                k = int(rho * n)
                for p in (2 ** 31 - 2 ** 24 + 1, 2 ** 31 - 1):
                    a = crossover_m(n, k, p, 0, 0)
                    b = unsafe_floor_agreement(n, k, p, 0, 0)
                    d = (a - b) if (a is not None and b is not None) else None
                    ok &= (d is not None and abs(d) <= 1)
                    print(f"{n:>10} {rho:>6.3f} {p:>12} {str(a):>10} {str(b):>10} "
                          f"{str(d):>6}")
        print(f"\nR2: {'CONFIRMED' if ok else 'REFUTED'} -- same locus "
              f"(<=1 lattice step).")
    except Exception as e:                                   # noqa: BLE001
        print(f"  could not import linter: {e}")

    print()
    print("=" * 104)
    print("R3 -- audited floor (deployed budget/ext) vs the budget-0 crossover")
    print("=" * 104)
    p = 2 ** 31 - 2 ** 24 + 1
    n = 2 ** 21
    print(f"KoalaBear p = {p}, n = 2^21")
    print(f"{'rho':>7} {'ext':>4} {'budget':>7} {'delta_x(0)':>11} "
          f"{'delta_floor':>12} {'separation':>11}")
    for rho in (0.5, 0.25, 0.125):
        k = int(rho * n)
        m0 = crossover_m(n, k, p, 0, 0)
        for ext, bud in ((1, 0), (4, 100), (5, 128)):
            mf = crossover_m(n, k, p, bud, ext)
            if m0 is None or mf is None:
                continue
            d0, df = 1 - m0 / n, 1 - mf / n
            print(f"{rho:>7.3f} {ext:>4} {bud:>7} {d0:>11.6f} {df:>12.6f} "
                  f"{df-d0:>+11.6f}")
    print()
    print("Positive separation = audited floor sits ABOVE the crossover in delta")
    print("(harder to break); negative = below (easier).  Either way the two are")
    print("the same inequality with different budget terms.")


if __name__ == "__main__":
    main()
