#!/usr/bin/env python3
"""Can the coherent-sheaf package reach Lambda_max?  Three exact checks.

1. FINITE-DIMENSIONALITY IS TRUE AND USELESS.  pi_* O_X is a coherent sheaf on
   A^1 of finite LENGTH C(s,m); Lambda_max is its maximal stalk length.  The
   finiteness theorem therefore gives Lambda_max <= C(s,m).  Priced in bits.

2. THE WEIL / RIEMANN-ROCH DEFICIT.  open_problem.md's interior bound needs
   s > w*sqrt(p).  Computed at BOTH the full prize instance and the reduced
   comb instance, to see whether the comb reduction moves it.

3. THE SPECTRUM OF THE GROUP ALGEBRA IS THE FOLD TOWER.  Z[X]/(X^s - 1)
   factors as prod over d | s of Phi_d, so Spec has one component per level of
   the tower; the relation module is the principal ideal (Phi_s).  Printed with
   ranks, as the module-theoretic packaging of the comb reduction.
"""

from math import comb, log2

P_BITS = 256
BUDGET = 128                      # log2(eps*|F|)

print("=" * 72)
print("1. FINITE-DIMENSIONALITY: TRUE, AND 123 BITS TOO WEAK")
print("=" * 72)
for lab, s, m in (("reduced comb instance (256,129,1)", 256, 129),):
    tot = comb(s, m)
    lam = comb(s // 2 - 1, s // 4)
    print(f"  {lab}")
    print(f"    length of pi_* O_X = C({s},{m})   = 2^{log2(tot):.2f}")
    print(f"    true Lambda_max    = C({s//2-1},{s//4}) = 2^{log2(lam):.2f}")
    print(f"    budget eps*|F|                      = 2^{BUDGET}")
    print(f"    finiteness bound is weaker than the budget by "
          f"{log2(tot)-BUDGET:.2f} bits")
    print(f"    ... and weaker than the TRUTH by {log2(tot)-log2(lam):.2f} bits")

print()
print("=" * 72)
print("2. THE WEIL / RIEMANN-ROCH DEFICIT, both instances")
print("=" * 72)
print("   interior bound applies when  s > w*sqrt(p)  (open_problem.md)")
print(f"{'instance':>34} {'log2 s':>8} {'log2 w':>8} "
      f"{'log2(w sqrt p)':>15} {'deficit (bits)':>15}")
for lab, s_bits, w_bits in (("full prize  (n=2^20, q=4096)", 20, 12),
                            ("reduced comb (s=256, w=1)", 8, 0)):
    need = w_bits + P_BITS / 2
    print(f"{lab:>34} {s_bits:>8} {w_bits:>8} {need:>15.1f} "
          f"{need - s_bits:>15.1f}")
print()
print("   The two deficits are EQUAL: the comb reduction preserves the Weil")
print("   deficit exactly, so it does not move the cohomological route.")

print()
print("=" * 72)
print("3. Spec Z[X]/(X^s - 1) IS THE FOLD TOWER")
print("=" * 72)
s = 256
print(f"   X^{s} - 1 = prod over d | {s} of Phi_d ; one component per tower level")
print(f"   {'d':>6} {'deg Phi_d = phi(d)':>20} {'tower level':>13}")
acc = 0
d = 1
lvl = 0
while d <= s:
    ph = 1 if d == 1 else d // 2   # phi(2^j) = 2^{j-1}, phi(1) = 1
    acc += ph
    print(f"   {d:>6} {ph:>20} {lvl:>13}")
    d *= 2
    lvl += 1
print(f"   {'total':>6} {acc:>20}   (= s = {s}, check: {acc == s})")
print()
print(f"   relation module Rel = (Phi_{s}) = ideal gen by X^{s//2} + 1,")
print(f"   free of rank {s//2} -- the antipodal pairs, as a PRINCIPAL IDEAL.")
print(f"   Its support is the single top component; the fold deletes it.")
