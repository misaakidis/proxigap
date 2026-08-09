#!/usr/bin/env python3
"""Arithmetic for the road-to-publication reasoning round.

Everything derived here, nothing carried:
  1. the answer-as-formula: delta*_class as a STEP FUNCTION of log2|F| inside
     the prize card (|F| < 2^256, eps* = 2^-128, rho = 1/2, n = 2^20);
  2. the conservation law lambda(p) * 2^{margin(p)} = const across a step;
  3. the Poisson heuristic for exceptional primes (assumptions printed);
  4. the lattice-hardness of *finding* a sporadic at n' = 256.
"""

from math import comb, log2, exp, factorial, pi, e as E

RHO_NUM, RHO_DEN = 1, 2
EPS_BITS = 128            # eps* = 2^-128
CARD_TOP = 256            # |F| < 2^256


def lam_u(u):
    return comb(u // 2 - 1, u * RHO_NUM // (2 * RHO_DEN))


def poisson_tail(lam, t):
    """P(Poisson(lam) >= t)."""
    if lam <= 0:
        return 0.0
    s = sum(lam ** k / factorial(k) for k in range(t))
    return max(0.0, 1.0 - exp(-lam) * s)


print("=" * 76)
print("1. THE ANSWER IS A STEP FUNCTION OF log2|F|  (class-family value)")
print("=" * 76)
print("   u* = largest dyadic u with C(u/2-1, rho*u/2) <= eps*|F|;")
print("   delta*_class = 1 - rho - 1/u*.\n")
print(f"{'u*':>6} {'needs log2|F| >=':>17} {'until log2|F| <':>16} "
      f"{'delta*_class':>14}")
prev = None
for v in range(4, 11):
    u = 1 << v
    lo = EPS_BITS + log2(lam_u(u))
    hi = EPS_BITS + log2(lam_u(2 * u))
    if lo >= CARD_TOP:
        break
    mark = "  <-- prize card top step" if hi > CARD_TOP else ""
    print(f"{u:>6} {lo:>17.2f} {min(hi, CARD_TOP):>16.2f} "
          f"{1 - RHO_NUM/RHO_DEN - 1/u:>14.9f}{mark}")

print()
print("=" * 76)
print("2. THE CONSERVATION LAW ON THE TOP STEP")
print("=" * 76)
lam_const = 2 ** (CARD_TOP - EPS_BITS - log2(lam_u(256)))
print(f"   lambda(p) := 2^256/p  (annealed # non-antipodal zero-sum subsets,")
print(f"   the corpus's banked model);  m(p) := log2(eps*p) - log2 C(127,64)")
print(f"   (margin in bits).  Then  lambda(p) * 2^m(p) = 2^256 * eps*/C(127,64)")
print(f"   = 2^{log2(lam_const):.2f} = {lam_const:.1f},  independent of p.")
print(f"   ABUNDANCE x MARGIN = THE STIRLING DEFECT, everywhere on the step.\n")

print("=" * 76)
print("3. POISSON HEURISTIC: fraction of primes where the clean value fails")
print("=" * 76)
print("   MODEL (all flagged, none proved): sporadic subsets ~ Poisson(lambda);")
print("   each independent sporadic ~doubles the extremal fibre; t sporadics")
print("   break the budget iff t > m(p).\n")
print(f"{'log2 p':>8} {'margin m':>9} {'lambda':>9} {'need t >=':>9} "
      f"{'P(fail)':>12} {'log2 #primes':>13} {'log2 #exceptional':>18}")
# primes p < 2^b, p = 1 mod 2^20:  ~ 2^b / (ln(2^b) * 2^19)
for lp in (256, 255.5, 255, 254.5, 254, 253, 252, 251.5):
    m = lp - EPS_BITS - log2(lam_u(256))
    lam = 2 ** (CARD_TOP - lp)
    t = int(m) + 1
    pf = poisson_tail(lam, t)
    nprimes = lp - log2(lp * 0.6931) - 19
    exc = nprimes + (log2(pf) if pf > 0 else float("-inf"))
    print(f"{lp:>8.1f} {m:>9.2f} {lam:>9.2f} {t:>9} {pf:>12.2e} "
          f"{nprimes:>13.1f} {exc:>18.1f}")
print()
print("   Reading: at the very top of the card (log2 p ~ 256) the clean value")
print("   delta* = 1/2 - 1/256 holds for all but ~1 in 2^8 primes; by")
print("   log2 p ~ 254.5 the Poisson model says MOST primes carry enough")
print("   sporadics to fail it, and the true delta*_C drops one grid step.")

print()
print("=" * 76)
print("4. FINDING a sporadic at n'=256 is a hard lattice problem")
print("=" * 76)
# relation lattice L_p = {v in Z^256 : sum v_i zeta^i = 0 mod p}, det = p
n = 256
gh = (n / (2 * pi * E)) ** 0.5 * 2 ** (256 / n)   # det^{1/n} = p^{1/256} ~ 2
print(f"   L_p = {{v in Z^256 : sum v_i zeta^i = 0 mod p}}, det = p, dim 256.")
print(f"   Gaussian-heuristic radius: sqrt(256/2 pi e) * p^(1/256) "
      f"= {gh:.2f}.")
# expected shortest NON-ANTIPODAL: least w with C(256,w) 2^w >= p
for lp in (256,):
    w = 1
    while log2(comb(256, w)) + w < lp:
        w += 1
    print(f"   antipodal sublattice has minima of norm sqrt(2) (dense, useless);")
    print(f"   expected shortest NON-antipodal vector: weight w ~ {w}, norm ~ "
          f"{w ** 0.5:.1f},")
    print(f"   i.e. ~{w ** 0.5 / gh:.1f}x the Gaussian heuristic in dimension 255,")
    print(f"   with a rank-128 dense sublattice to avoid. That is an SVP-variant")
    print(f"   at the cryptographic hardness frontier: even at EXCEPTIONAL")
    print(f"   primes, exhibiting the refuting family is ~as hard as 256-dim SVP.")
