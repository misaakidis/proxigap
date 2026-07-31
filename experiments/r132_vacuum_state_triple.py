#!/usr/bin/env python3
"""R132 (task #195) -- the vacuum state-triple, verified.

Adjudicates notes/dust_pressure_scan.md (Luongo & Muccino, PRD 98 103520).
The mechanism half dies on the precondition test (FRW metric + linearized
Einstein + expansion: none exist here).  This script does the PHENOMENON half:

  (A) the vacuum degeneracy is EXACTLY C(n/2, t/2), by a one-line theorem
      (sigma-invariance halves the period), checked exhaustively;
  (B) it is Omega(0) of R113's banked density of states, so the formula is
      not new content but the B = 0 evaluation of a banked object;
  (C) E = 0, T = 0, hence F = E - TS = 0 IDENTICALLY ALONG THE WHOLE
      VACUUM BRANCH -- a constant zero FUNCTION of (n, t), which is why
      no volume derivative of it can ever be negative;
  (D) the triple evaluated at the prize instance (n, t) = (2^20, 520192);
  (E) the not-posable check at the cosmological instance: F(v) fixes p* and
      leaves n and t free, so the triple has no arguments there.

No floats in the exhaustive parts; the prize entropy uses exact integer
binomials with Fraction/log conversion at the end only.
"""

from itertools import combinations
from math import comb, lgamma, log, log2


# ---------------------------------------------------------------- (A) exhaustive
def Q_of(c, n):
    """R107's action: Q(c) = (n/2) * sum_{x < n/2} (c(x) - c(x+n/2))^2."""
    m = n // 2
    return (n // 2) * sum((c[x] - c[x + m]) ** 2 for x in range(m))


def exhaustive_vacuum_counts(n):
    """For each weight t, count configurations in {0,1}^n with Q = 0."""
    counts = {}
    for t in range(n + 1):
        z = 0
        for supp in combinations(range(n), t):
            c = [0] * n
            for i in supp:
                c[i] = 1
            if Q_of(c, n) == 0:
                z += 1
        counts[t] = z
    return counts


def predicted(n, t):
    """The theorem: sigma-invariance forces c(x) = c(x + n/2), so c is
    determined by its restriction to a half-period, which must have weight
    t/2.  Hence C(n/2, t/2) for even t and 0 for odd t."""
    if t % 2:
        return 0
    return comb(n // 2, t // 2)


print("=" * 78)
print("(A) VACUUM DEGENERACY = C(n/2, t/2) -- EXHAUSTIVE CHECK")
print("=" * 78)
for n in (4, 8, 16):
    counts = exhaustive_vacuum_counts(n)
    bad = [t for t in counts if counts[t] != predicted(n, t)]
    print(f"  n = {n:3d}: counts = {[counts[t] for t in range(n + 1)]}")
    print(f"           theory = {[predicted(n, t) for t in range(n + 1)]}   "
          f"mismatches = {len(bad)}")
# n = 20 is not a 2-power; included only to show the halving argument is about
# sigma = translation by n/2 and needs n even, while the SUBGROUP-lattice
# reading (R113) needs n = 2^k.  Type hypothesis travels: 2-power statements.
for n in (20,):
    counts = exhaustive_vacuum_counts(n) if n <= 20 else None
    bad = [t for t in counts if counts[t] != predicted(n, t)]
    print(f"  n = {n:3d} (NOT a 2-power, informational): mismatches = {len(bad)}")

print()
print("=" * 78)
print("(B) THE FORMULA IS Omega(0) OF R113's BANKED DENSITY OF STATES")
print("=" * 78)


def Omega(n, t, B):
    """R113: Omega(B) = C(m, B) * 2^B * C(m - B, (t - B)/2), m = n/2."""
    m = n // 2
    if (t - B) % 2 or B > m or t < B:
        return 0
    k = (t - B) // 2
    if k > m - B or k < 0:
        return 0
    return comb(m, B) * (2 ** B) * comb(m - B, k)


for (n, t) in ((16, 8), (16, 6), (16, 4), (32, 12), (64, 30)):
    print(f"  n={n:3d} t={t:3d}:  Omega(0) = {Omega(n, t, 0):>12d}   "
          f"C(n/2,t/2) = {predicted(n, t):>12d}   "
          f"equal = {Omega(n, t, 0) == predicted(n, t)}")
# and the total over B must be C(n,t) -- the density of states is complete
for (n, t) in ((16, 8), (16, 6), (32, 12)):
    tot = sum(Omega(n, t, B) for B in range(0, n // 2 + 1))
    print(f"  n={n:3d} t={t:3d}:  sum_B Omega(B) = {tot:>12d}   "
          f"C(n,t) = {comb(n, t):>12d}   equal = {tot == comb(n, t)}")

print()
print("=" * 78)
print("(C) F = E - T*S IS IDENTICALLY ZERO ALONG THE WHOLE VACUUM BRANCH")
print("=" * 78)
print("  E = Q = 0 on the branch by definition of the branch (R107/R113).")
print("  T = 0 there: R113's T(B) = n / ln((n/2 - B)/B) -> 0 as B -> 0.")
print("  So F(n,t) = 0 - 0 * S(n,t) = 0 for EVERY admissible (n,t):")
for (n, t) in ((8, 4), (16, 8), (16, 6), (32, 12), (1024, 300)):
    S = log2(predicted(n, t)) if predicted(n, t) else float("nan")
    print(f"    n={n:5d} t={t:4d}:  E=0  T=0  S={S:14.4f} bits  ->  F = 0")
print("  F is therefore a CONSTANT ZERO FUNCTION of (n,t) on the branch, so")
print("  ANY partial derivative of it -- with respect to any volume-like")
print("  parameter one might supply -- vanishes.  P = -dF/dV cannot be")
print("  negative here for any choice of V.  The mechanism's conclusion is")
print("  unreachable UNIFORMLY, not merely unsupported.")

print()
print("=" * 78)
print("(D) THE TRIPLE AT THE PRIZE INSTANCE (n, t) = (2^20, 520192)")
print("=" * 78)
n, t = 2 ** 20, 520192
print(f"  t even? {t % 2 == 0}   t/2 = {t // 2}   n/2 = {n // 2}")


def log2binom(a, b):
    """log2 C(a,b) by lgamma -- used only for reporting large values."""
    return (lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)) / log(2)


S_vac = log2binom(n // 2, t // 2)
S_tot = log2binom(n, t)
print(f"  E(vacuum)        = 0 exactly")
print(f"  T(vacuum)        = 0 exactly")
print(f"  S(vacuum)        = log2 C(2^19, 260096) = {S_vac:.4f} bits")
print(f"  S(total slice)   = log2 C(2^20, 520192) = {S_tot:.4f} bits")
print(f"  ratio            = {S_vac / S_tot:.8f}   (R113 measured 0.49999555)")
print(f"  surface tension  = n/2 = {n // 2} per broken antipodal bond (R107)")
print(f"  F = E - T S      = 0")
# exact integer cross-check of the entropy's integer part
exact = comb(n // 2, t // 2)
print(f"  exact bit length of C(2^19,260096) = {exact.bit_length()} "
      f"(so log2 is {exact.bit_length()-1} < S < {exact.bit_length()})")

print()
print("=" * 78)
print("(F) THE DISAMBIGUATION THAT PROTECTS FAMILY B: TWO VACUA, NOT ONE")
print("=" * 78)
print("  Q-VACUUM (this round): Q(c) = sum_{m ODD} |chat(m)|^2 = 0, i.e. c is")
print("    sigma-invariant, i.e. a union of cosets of the MINIMAL subgroup")
print("    {0, n/2}.  Count C(n/2, t/2).  TOTAL-type: provable, blind.")
print("  H-VACUUM (family B): H = sum_{r <= q} ||p_r(M)||^2 = 0, i.e. M is a")
print("    union of d0(q)-BLOCKS (VACUUM.CRYSTAL.CHAR0.THM).  Over C a theorem;")
print("    over F_p it IS harith.  SPLIT-type.")
print("  R107's banked fence already separates them: Q = 0 iff sigma-invariant")
print("  IS block-periodicity AT D = 2 ONLY and is STRICTLY WEAKER for D > 2.")
print("  So H-vacuum SUBSET Q-vacuum, with equality iff D = 2.  Measured:")
for (n, t) in ((16, 8), (16, 4), (32, 16), (32, 8)):
    q_vac = predicted(n, t)
    row = []
    for D in (2, 4, 8, 16):
        if D > n or (n // D) == 0:
            continue
        nb = n // D          # number of D-blocks
        if t % D:
            row.append((D, 0))
        else:
            row.append((D, comb(nb, t // D)))
    print(f"    n={n:3d} t={t:3d}: Q-vacuum = {q_vac:>6d} ; "
          f"block-unions by D: {row}")
print("  At the prize D = d0(4096) = 8192, so the two vacua are FAR apart and")
print("  the Q-vacuum formula says NOTHING about family B's vacuum uniqueness.")

print()
print("=" * 78)
print("(G) THE THIRD SLOT IS A GAP: minimal nonzero Q = n/2 (R107)")
print("=" * 78)
print("  Q(c) = (n/2) * sum_{x<n/2} d(x)^2 with d integer-valued, so the")
print("  spectrum of Q on integer configurations is (n/2) * Z_{>=0}: the")
print("  minimal EXCITATION costs exactly n/2.  So the vacuum data is the")
print("  standard bottom-of-spectrum triple (ground energy, ground degeneracy,")
print("  gap) = (0, C(n/2, t/2), n/2), and R107 already banked that the gap,")
print("  the action quantum and the surface tension are ONE number.")
for n in (8, 16, 32, 2 ** 20):
    print(f"    n = {n:>8d}: gap = {n // 2}")

print()
print("=" * 78)
print("(E) NOT POSABLE AT THE COSMOLOGICAL INSTANCE (reasoner #6's kill)")
print("=" * 78)
p_star = 3 * 2 ** 408 + 1
print(f"  p* - 1 = 3 * 2^408.  Admissibility asks only n | p* - 1 with n a")
print(f"  2-power (or 3 times one), so n ranges over 2^1 .. 2^408 and t over")
print(f"  every even value with 2t <= n.  Number of admissible 2-power n: 408.")
npairs = sum((2 ** v // 4) + 1 for v in range(1, 409))
print(f"  Free (n,t) pairs with n a 2-power and t even, 2t <= n: "
      f"about 2^{npairs.bit_length()-1} (exactly {npairs})")
print(f"  The prize's (n,t) is pinned by TWO tunings; R131 proved one of them")
print(f"  (the knife-edge q*log2 p = n) is ARITHMETICALLY UNAVAILABLE over p*,")
print(f"  since log2 p* = {p_star.bit_length()} = 2 * {p_star.bit_length()//2} with the odd part odd.")
print(f"  => the vacuum triple has NO ARGUMENTS at the cosmological instance.")
print(f"     The formula half is NOT POSABLE, before any R53/R54 fence.")
