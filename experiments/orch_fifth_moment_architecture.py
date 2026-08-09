#!/usr/bin/env python3
"""The fifth-moment architecture: Holder + first moment over the prime family
+ cyclotomic gcd repulsion.  Every constant of the proof skeleton, exactly.

Objects (reduced instance s = 256, m = 129, one condition):
  classes  = distinct char-0 sums sigma in Z[zeta_256]; fibre sizes f_c from
             the comb profile: for odd t, C(128,t) 2^t classes of size
             C(128-t, (129-t)/2).
  moments  M_k(0) = sum f_c^k  (char 0);  ell1 = sum f_c = C(256,129).
  primes   P = {p in [2^255, 2^256] : p = 1 mod 2^20}.

The chain:
  (1) Lambda_max(p) <= M_5(p)^{1/5}                      [Holder, one-sided]
  (2) M_5(p) = M_5(0) + excess(p),  excess >= 0          [collisions only add]
  (3) E_p[excess] = sum over class-tuples of Pr[mutual 𝔭-congruence]
  (4) two-distinct-class patterns: RIGOROUS via the divisor bound
      (a nonzero delta = sigma - sigma' has |N(delta)| <= 258^128, hence at
      most floor(log2 N / 255) admissible prime factors)
  (5) r >= 3 distinct classes: needs the GCD REPULSION LEMMA (open);
      printed under the independence heuristic Pr ~ p^{-(r-1)} for comparison.
  (6) Markov at threshold 2^640 = budget^5.
"""

from math import comb, log2, log

S, M, BUD = 256, 129, 128
H = S // 2


def profile():
    out = []
    for t in range(1, M + 1, 2):
        if H - t < 0:
            break
        f = comb(H - t, (M - t) // 2)
        if f:
            out.append((comb(H, t) * 2 ** t, f))
    return out


prof = profile()
ell1 = sum(mult * f for mult, f in prof)
Mk = {k: sum(mult * f ** k for mult, f in prof) for k in range(1, 6)}

# ---- the prime family and the divisor bound
LO, HI = 255, 256                       # dyadic window log2 p in [255,256]
nprimes_log = LO - log2(LO * log(2)) - 19          # 2^255/(ln 2^256 * 2^19), one dyad
delta_norm_log = 128 * log2(2 * M)      # |N(sigma - sigma')| <= (2*129)^128
omega = int(delta_norm_log // LO)       # max admissible prime divisors

print(f"classes: ell1 = C(256,129) = 2^{log2(ell1):.2f}")
for k in range(2, 6):
    print(f"  M_{k}(0) = 2^{log2(Mk[k]):.2f}")
print(f"primes: |P| ~ 2^{nprimes_log:.1f}  (p in [2^{LO}, 2^{HI}], p = 1 mod 2^20)")
print(f"divisor bound: |N(delta)| <= 258^128 = 2^{delta_norm_log:.1f}  "
      f"=> omega_admissible <= {omega}")
print()

print("=" * 74)
print("E_p[excess of M_5] by collision pattern  (log2 of the contribution)")
print("=" * 74)
print(f"{'pattern':>12} {'#distinct':>10} {'tuple mass (log2)':>18} "
      f"{'rigorous?':>10} {'bound (log2)':>13} {'heuristic (log2)':>17}")

rows = []
# pattern (a1 >= a2 >= ...): multiset of multiplicities summing to 5
pats = [((4, 1), 5), ((3, 2), 10), ((3, 1, 1), 20), ((2, 2, 1), 30),
        ((2, 1, 1, 1), 60), ((1, 1, 1, 1, 1), 120)]
# multinomial counts of ordered position-assignments per pattern
for pat, mult in pats:
    r = len(pat)
    mass = log2(mult)
    for a in pat:
        mass += log2(Mk[a] if a > 1 else ell1)
    rig = (r == 2)
    bound = mass + log2(omega) - nprimes_log if rig else float("nan")
    heur = mass + log2(omega) - nprimes_log - (r - 2) * LO
    rows.append((pat, r, mass, rig, bound, heur))
    print(f"{str(pat):>12} {r:>10} {mass:>18.1f} "
          f"{'YES' if rig else 'OPEN':>10} "
          f"{'' if not rig else f'{bound:13.1f}':>13} {heur:>17.1f}")

rig_total = log2(sum(2 ** b for _, r, _, rig, b, _ in rows if rig))
heur_total = log2(sum(2 ** h for *_, h in rows))
print()
print(f"  rigorous-today total (2-distinct-class patterns): 2^{rig_total:.1f}")
print(f"  M_5(0) = 2^{log2(Mk[5]):.2f}; rigorous excess is "
      f"{log2(Mk[5]) - rig_total:.1f} bits BELOW the char-0 value")
print(f"  heuristic total (with p^-(r-1) independence):      2^{heur_total:.1f}")
print()

print("=" * 74)
print("MARKOV at threshold budget^5 = 2^640")
print("=" * 74)
gap = 5 * BUD - log2(Mk[5])
print(f"  char-0 slack: 640 - {log2(Mk[5]):.2f} = {gap:.2f} bits")
thresh = log2(2 ** (5 * BUD) - Mk[5])
print(f"  need excess(p) <= 2^640 - M_5(0) = 2^{thresh:.2f}")
print(f"  IF total E[excess] = 2^{rig_total:.1f} (i.e. r>=3 controlled at the")
print(f"  rigorous 2-class level or below), Markov gives")
print(f"  Pr_p[ M_5(p) > 2^640 ] <= 2^{rig_total - thresh:.1f}")
print(f"  => Lambda_max(reduced, p) <= 2^128 for all but a 2^{rig_total - thresh:.0f}")
print(f"     fraction of admissible primes in the dyad.")
print()
print("  The single open obligation: r-wise GCD REPULSION for r = 3,4,5 --")
print("  beat the trivial one-divisor bound by ~2^(r-2)x255 bits on the")
print("  r-distinct-class patterns.  Its measured small-scale instance is the")
print("  session's ideal-norm ledger / same-place obstruction.")
print()
print("  Numerological check, stated because it is NOT a coincidence:")
print(f"  k* = 5 = ceil(margin / 1 bit-per-sporadic-doubling) and the ~5")
print(f"  independent sporadics that break the budget are the same ceiling")
print(f"  of the same 4.83 = log2(2^128/C(127,64)).")
