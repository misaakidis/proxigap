#!/usr/bin/env python3
r"""SETTLING THE KKH SIZE REQUIREMENT, from the source, and instantiating it at the prize.

SOURCE READ VERBATIM: A. Kambire, "Proximity Gaps Conjecture Fails Near Capacity over
Prime Fields", arXiv:2604.09724 (refs/kambire_2604.09724.pdf), which by its own abstract
"flesh[es] out a sketch by Krachun and Kazanin ... making all bounds and parameter choices
explicit".  KKH proper (ePrint 2026/782) is NOT in the repo; Kambire is the explicit
companion and is what is cited here.

THE CONSTRUCTION (Kambire section 2, verbatim structure):
  xi a primitive s-th root of unity, H = <xi> subset D = <omega>, |H| = s, so s | n.
  m = n/s = #cosets of H in D.   r cosets used.   f = X^{rm},  g = X^{(r-1)m}.
  H^{(+r)} = { sum of r DISTINCT elements of H }.
  For each lambda in H^{(+r)}:  X^{rm} - lambda X^{(r-1)m} agrees with a poly of degree
  <= (r-2)m on H_1 u ... u H_r, a set of size rm = (1-delta)n.  So f + lambda*g is
  delta-close.  Correlated agreement fails because |D'| = rm > k = (r-2)m.
  Parameters:  k = (r-2)m,  rho = (r-2)/s,  delta = 1 - r/s,  so
      eta := (1-rho) - delta = 2/s      <-- THE RADIUS IS EXACTLY 2/s BELOW CAPACITY
  The count is  a := |H^{(+r)}| = C(s/2, r) >= (s/2r)^r,  and Theorem 1 asks a >= n^C.

SO THE SIZE REQUIREMENT IS:  a COUNT OF SCALARS z, polynomial in n (n^C for arbitrary
constant C) -- NOT a codeword family, NOT 2^128.  My ACC.DIVLATTICE section 4 bar was
wrong IN FORM and that section is void as an argument about ACC.PHASE.

BUT FOR THE PRIZE THE BAR IS SHARP AND DIFFERENT.  The prize demands eps_mca <= eps* =
2^-128.  A KKH-type failure with `a` bad scalars on a line through F_p forces
      eps_mca >= a / p ,
so TO BREAK THE PRIZE ONE NEEDS   a > p * 2^-128 = 2^(log2 p - 128).
At the flagship that is a > 2^124.15.  THAT is the real size requirement, and it is a
bar on the SCALAR COUNT, not on a codeword family.

TWO STRUCTURAL LIMITS, both read off the source:
  (L1) r <= s/2 is required for C(s/2, r) to be nonzero, and r = rho*s + 2, so
       rho <= 1/2 - 2/s.  KKH IS STRUCTURALLY INAPPLICABLE AT rho = 1/2.
       (Kambire states rho in (0, 1/2), an OPEN interval, for exactly this reason.)
  (L2) s | n.  At a smooth domain n = 2^v the admissible s are POWERS OF TWO ONLY --
       a divisor-lattice condition, and the sparsest possible ladder.
"""
from math import comb, log2

N, LOG2P, SEC = 1 << 20, 252.15, 128


def lg(x):
    return log2(x) if x > 0 else float("-inf")


def main():
    print(f"n = 2^20, log2 p = {LOG2P}, eps* = 2^-{SEC}")
    print(f"BAR TO BREAK THE PRIZE:  a > p*2^-128 = 2^{LOG2P - SEC:.2f} scalars\n")
    print(f"  {'rho':>7} {'s':>6} {'r':>6} {'gap b=2n/s':>11} {'log2 a':>9} "
          f"{'log2(a/p)':>10} {'beats eps*':>11} {'p>s^s?':>7}")
    best = {}
    for rho in [0.5, 0.25, 0.125, 0.0625]:
        for al in range(2, 21):
            s = 1 << al
            if (rho * s) % 1:
                continue
            r = int(rho * s) + 2
            if r > s // 2:                      # (L1) structural
                continue
            a = comb(s // 2, r)
            gap = 2 * N // s
            eps = lg(a) - LOG2P
            ok = eps > -SEC
            distinct = s * log2(s) < LOG2P      # p > s^s guarantees no sum collisions
            if ok:
                best.setdefault(rho, (gap, s, eps))
                if gap > best[rho][0]:
                    best[rho] = (gap, s, eps)
            if al >= 5 and (ok or al <= 9):
                print(f"  {rho:>7.4f} {s:>6} {r:>6} {gap:>11} {lg(a):>9.1f} "
                      f"{eps:>10.2f} {str(ok):>11} {str(distinct):>7}")
        print()

    print("=== BEST KKH-TEMPLATE GAP THAT ALSO CLEARS eps* , vs ACC.PHASE ===")
    banked = {0.5: (4096, 4157), 0.25: (4096, 3394),
              0.125: (4096, 2285), 0.0625: (2048, 1424)}
    print(f"  {'rho':>7} {'KKH gap':>9} {'at s':>6} {'log2 eps_mca':>13} "
          f"{'crystal':>8} {'gas':>6} {'binding mechanism':>19}")
    for rho in [0.5, 0.25, 0.125, 0.0625]:
        cry, gas = banked[rho]
        if rho not in best:
            print(f"  {rho:>7.4f} {'--':>9} {'--':>6} {'--':>13} "
                  f"{cry:>8} {gas:>6} {'(KKH unavailable)':>19}")
            continue
        g, s, e = best[rho]
        who = ("KKH" if g > max(cry, gas) else
               "CRYSTAL" if cry > gas else "GAS")
        print(f"  {rho:>7.4f} {g:>9} {s:>6} {e:>13.2f} {cry:>8} {gas:>6} {who:>19}")

    print("\n=== (L1) WHY rho = 1/2 IS STRUCTURALLY EXEMPT ===")
    for s in [64, 256, 1024, 4096]:
        r = int(0.5 * s) + 2
        print(f"  s = {s:>5}: r = rho*s + 2 = {r}, s/2 = {s//2}  -> "
              f"r > s/2, C(s/2, r) = {comb(s//2, r) if r <= s//2 else 0}")
    print("  rho <= 1/2 - 2/s ALWAYS, so the flagship rate 1/2 is out of scope for KKH.")


def ladder_penalty():
    r"""WHAT THE DIVISOR LATTICE BUYS: the continuum optimum vs the dyadic ladder.

    The attacker wants the LARGEST gap b = 2n/s, so the SMALLEST s that still clears
    a = C(s/2, rho*s + 2) > p * 2^-128.  In the continuum s* is that smallest real s.
    A smooth domain offers only s = 2^j, so the attacker must round UP to the next
    power of two -- and the gap is halved for every octave of rounding.
    THAT ROUNDING IS EXACTLY WHAT SMOOTHNESS COSTS THE ATTACKER.
    """
    print("\n=== THE LADDER PENALTY: continuum optimum vs the dyadic rungs ===")
    bar = LOG2P - SEC
    print(f"  bar: log2 a > {bar:.2f}\n")
    print(f"  {'rho':>7} {'s* (continuum)':>15} {'ideal gap':>10} "
          f"{'dyadic s':>9} {'actual gap':>11} {'penalty':>8} {'miss at 2^j below':>18}")
    for rho in [0.25, 0.125, 0.0625]:
        # continuum s*: smallest even s with log2 C(s/2, rho*s+2) > bar
        sstar = None
        for s2 in range(4, 4000, 2):
            r = rho * s2 + 2
            if r != int(r) or int(r) > s2 // 2:
                continue
            if lg(comb(s2 // 2, int(r))) > bar:
                sstar = s2
                break
        # dyadic: smallest power of two clearing the bar
        dy = None
        for al in range(2, 21):
            s = 1 << al
            if (rho * s) % 1:
                continue
            r = int(rho * s) + 2
            if r > s // 2:
                continue
            if lg(comb(s // 2, r)) > bar:
                dy = s
                break
        prev = dy // 2
        r_prev = int(rho * prev) + 2
        miss = (bar - lg(comb(prev // 2, r_prev))) if r_prev <= prev // 2 else float("nan")
        print(f"  {rho:>7.4f} {sstar:>15} {2*N//sstar:>10} {dy:>9} "
              f"{2*N//dy:>11} {(2*N//sstar)/(2*N//dy):>7.2f}x "
              f"{f'{miss:+.2f} bits at s={prev}':>18}")
    print("\n  -> the attacker's ideal s* sits just ABOVE a power of two, so the dyadic")
    print("     ladder forces a round-up to the next rung and HALVES the break gap.")
    print("  -> SMOOTHNESS IS A QUANTIFIED DEFENCE against the KKH template, and at the")
    print("     flagship the margin at rho = 1/4 is a fraction of a bit of field size.")


if __name__ == "__main__":
    main()
    ladder_penalty()
