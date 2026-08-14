#!/usr/bin/env python3
r"""RESOLVING THE C-C TENSION: where does KKH's attack actually land at prize
parameters and matched eps* = 2^-128?

The lit review (LITREVIEW_20260814_claims_CA_to_CF.md) flags: KKH (2026/782)
Thm 1 breaks PG/CA on smooth 2-power domains at eta = Theta_rho(1/log n) --
naively 1/20 at n = 2^20, an order of magnitude wider than delta_comb's
1/log2 p = 1/255 -- so delta_comb cannot be the largest safe radius... UNLESS
the constants, evaluated at the PRIZE'S OWN budget, land KKH's reach below
delta_comb.  KKH's constants are explicit:

  eta = c(delta*) / (tau log2 n),   #bad lambdas a = 2^(c/eta) = n^tau,
  p = Theta(n^beta) with beta > max(tau+1, 12/5)  [TZ24, unconditional],
  attack radius = delta* - 2 eta,   delta* ~ 1 - rho.
  c: Prop 1 gives c = rho' + (1/2) H2(2 rho') (rho' = 1-delta*, delta* >= 1/2);
     Prop 3 gives c = H2(rho').  We take the smaller (smaller c => smaller eta
     at fixed tau => deeper reach): the attack's BEST case.

At the prize: log2 n = 20, log2 p <= 255 so beta <= 255/20 = 12.75; the eps*
budget needs a/p >= 2^-128, i.e. (beta - tau) * 20 <= 128; and beta > tau+1.
Maximizing tau: tau_max = 12.75 - 1 = 11.75, with eps_ca = 2^-20 >> 2^-128.
Then the deepest KKH reach is  delta_att = 1 - rho - 2c/(20 * 11.75).

CAVEATS (printed): the (1+o(1)) in eta and the Theta in p = Theta(n^beta) are
ignored (unknown at n = 2^20); KKH is 'infinitely many n', not every n.  This
is a constants-level placement, not a theorem.
"""
import math


def H2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * math.log2(x) - (1 - x) * math.log2(1 - x)


def main():
    lgn, b = 20.0, 255.0
    beta_max = b / lgn                       # 12.75
    tau = beta_max - 1.0                     # need beta > tau + 1
    eps_bits = (beta_max - tau) * lgn        # -log2 of achieved eps_ca
    print("KKH reach at prize parameters (n = 2^20, p < 2^256,"
          " eps* = 2^-128), best explicit constants:")
    print(f"  beta_max = {beta_max}, tau = {tau}, achieved eps_ca ="
          f" 2^-{eps_bits:.0f}  (>> 2^-128: budget satisfied with room)")
    print(f"\n  {'rho':>7} {'c (Prop1)':>10} {'c (Prop3)':>10} {'c best':>8}"
          f" {'eta':>10} {'KKH reach':>10} {'delta_comb':>11}"
          f" {'comb - KKH':>11} {'grid steps':>11}")
    for rho in (0.5, 0.25, 0.125, 0.0625):
        rp = rho                              # rho' = 1 - delta* ~ rho
        c1 = rp + 0.5 * H2(min(2 * rp, 1.0))
        c3 = H2(rp)
        c = min(c1, c3)
        eta = c / (tau * lgn)
        reach = 1 - rho - 2 * eta
        dcomb = 1 - rho - 1 / b
        gap = dcomb - reach
        print(f"  {rho:>7.4f} {c1:>10.4f} {c3:>10.4f} {c:>8.4f}"
              f" {eta:>10.6f} {reach:>10.6f} {dcomb:>11.6f}"
              f" {gap:>+11.6f} {gap * 2 ** 20:>11.0f}")
    print("\n  READING: at rho = 1/2, 1/4, 1/8 the deepest constants-level"
          " KKH reach lands BELOW delta_comb (by 350-2600 grid")
    print("  steps): the published 1/log n failure and the model's 1/log2 p"
          " crossover are CONSISTENT at matched budget there,")
    print("  and delta_comb survives as the candidate answer with KKH as its"
          " approaching floor.  AT rho = 1/16 THE SIGN FLIPS:")
    print("  KKH's reach CROSSES delta_comb by ~1129 grid steps -- c(delta*)"
          " shrinks at low rate while 1/log2 p does not, and")
    print("  the crossing condition is c < tau*log2(n)/(2*log2 p) = 0.4608."
          "  At the constants level, delta_comb is REFUTED as")
    print("  the answer at rho = 1/16; the true delta* there is at most"
          " KKH's reach.  Boundary rate: where c(rho) = 0.46,")
    print("  between rho = 1/8 (c = 0.53) and 1/16 (c = 0.33).")
    print("\n  CAVEATS: (1+o(1)) factors and Theta-constants ignored; KKH is"
          " an infinitely-many-n statement; a sharpened KKH")
    print("  with c/(tau log2 n) constants < ~0.55 of these would cross"
          " delta_comb at rho = 1/2 -- the number to watch.")


if __name__ == "__main__":
    main()
