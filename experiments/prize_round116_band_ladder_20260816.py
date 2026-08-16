#!/usr/bin/env python3
"""ROUND 116 -- the prize band as the subgroup lattice of Z/n.

Pontryagin lemma.  For S subset mu_n and H = mu_d <= mu_n:
    S is a union of H-cosets  <=>  1_S-hat is supported on H^perp = {chi_j : d | j}
                              <=>  p_j(S) = 0 for every j with d not dividing j.
So a mu_d-periodic set satisfies the first d-1 "pinning" conditions p_1..p_{d-1}
IDENTICALLY -- the rungs of the attack ladder are the subgroups of Z/n, and
Pontryagin duality is what makes the pinnings free.

R83's rung t (delta = 1 - rho - t/n) needs q = t-2 pinned conditions, a family of
r = rho*n - 1 + t subsets, and a subgroup d with d >= t-1, d | n, d | r.
Taking d = t-1 a power of two makes r = rho*n + d, so d | r automatically:
the ladder is exactly  t = d+1  for d | n, and the family is C(n/d, r/d).
"""
from math import comb, log2, log, pi, sqrt

n, rho, lam = 256, 0.5, 128
logF = 255.0                       # log2 |F|
need = logF - lam                  # log2( eps* |F| ) = 127

print("=" * 96)
print("116. THE BAND IS THE SUBGROUP LATTICE OF Z/n")
print("=" * 96)
print(f"  n = {n}, rho = {rho}, log2|F| = {logF}, eps* = 2^-{lam}"
      f"  =>  a family must have >= 2^{need:.0f} members")
print()
print(f"{'d':>5} {'t = d+1':>8} {'delta = 1-rho-t/n':>18} {'family C(n/d, r/d)':>22}"
      f" {'log2':>9} {'>= 2^127?':>10}")
best = None
for j in range(0, 9):
    d = 2 ** j
    t = d + 1
    r = int(rho * n) - 1 + t       # R83's indexing: r = 127 + t
    if r % d:
        print(f"{d:5d} {t:8d} {1-rho-t/n:18.7f} {'d does not divide r':>22} {'--':>9} {'--':>10}")
        continue
    fam = comb(n // d, r // d)
    lg = log2(fam) if fam > 0 else -1
    ok = lg >= need
    if ok and best is None:
        best = (d, t, 1 - rho - t / n)
    print(f"{d:5d} {t:8d} {1-rho-t/n:18.7f} {('C(%d,%d)' % (n//d, r//d)):>22}"
          f" {lg:9.2f} {str(ok):>10}")
print()
print("  EVEN rungs have no crystal at all: t even => r = 127+t is odd, so gcd(n,r)=1.")
for t in (4, 6, 8):
    r = 127 + t
    print(f"    t={t}: r={r} is odd, gcd({n},{r}) = 1  ->  no subgroup available")
print()
print(f"  => the deepest attackable rung is d = {best[0]}, t = {best[1]},"
      f"  delta* <= {best[2]:.7f} = 1 - rho - 2/n")
d2 = comb(128, 65)
print(f"  and the NEXT rung (d=2) has C(128,65) = 2^{log2(d2):.2f}, short of 2^{need:.0f}"
      f" by {need - log2(d2):.2f} bits.")

print()
print("=" * 96)
print("  THE AVAILABILITY LAW:  family ~ 2^{n/d} / sqrt(pi n /(4d)),  need >= 2^{log2(eps*|F|)}")
print("=" * 96)
print(f"  d <= n / log2(eps*|F|) = {n/need:.3f}   -- so d = 1 and (barely) d = 2 only.")
print("  Writing the d=2 condition exactly:")
print("     n/2 - (1/2)log2(pi n/4) >= log2|F| - lambda")
lhs = n / 2 - 0.5 * log2(pi * n / 4)
print(f"     {lhs:.2f} >= {need:.0f}  ?   ->  FALSE, short by {need - lhs:.2f} bits")
nthr = 2 * need + log2(pi * n / 4)
print(f"  the threshold in n is  n >= 2(log2|F| - lambda) + log2(pi n/4) = {nthr:.2f}")
print(f"  the prize has n = {n}: short by {nthr - n:.2f} in n.  The next power of two is 512,")
print(f"  where the d=2 rung opens wide (C(256,129) = 2^{log2(comb(256,129)):.1f}).")
print(f"  => n = 256 is the LAST power of two at which delta* = 1 - rho - 2/n.")

print()
print("=" * 96)
print("  AGREEMENT WITH [CS25]'s REPAIRED CONJECTURE 3 (MCA, prime fields)")
print("=" * 96)
def Hq(delta, q_bits):
    q = 2.0 ** q_bits
    h = -delta*log2(delta) - (1-delta)*log2(1-delta)
    return delta * log2(q - 1) / q_bits + h / q_bits
for delta, name in ((1 - rho - 2/n, "the rung-2 attack"), (1 - rho - 3/n, "the rung-3 rung")):
    lhs = Hq(delta, logF)
    rhs = 1 - 1/n - rho
    print(f"  delta = {delta:.7f} ({name}):  H_q(delta) = {lhs:.7f}"
          f"   vs  1 - 1/n - rho = {rhs:.7f}   ->  "
          f"{'OUTSIDE the conjectured safe region' if lhs > rhs else 'inside'}"
          f"  (by {abs(lhs-rhs):.2e})")
print()
print("  The two agree to five decimals because  1/n + 1/log2|F| ~ 2/n  exactly when")
print(f"  log2|F| ~ n, and the prize has log2|F| = {logF:.0f} against n = {n}.")

print()
print("=" * 96)
print("  WHAT CHANGES IF THE DOMAIN IS NOT A 2-POWER")
print("=" * 96)
print("  The ladder is the subgroup lattice.  For n prime there are NO proper subgroups,")
print("  so no pinning is ever free and only the t = 2 rung exists:")
print("    2-power domain  : rungs at t = d+1 for every d | n  (a full chain, 9 rungs)")
print("    prime domain    : one rung; the adversary loses the whole ladder")
print("  FRI forces 2-power domains, so the deployed setting is the worst abelian group")
print("  for this problem -- and it is worst by exactly one usable rung.")
