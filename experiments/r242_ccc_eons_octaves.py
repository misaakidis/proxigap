#!/usr/bin/env python3
"""
R242 -- CONFORMAL CYCLIC COSMOLOGY ON THE CRYSTAL.

Three things need measuring rather than asserting:

  A. THE STRONG LEG's TYPE CHECK.  "fold(c) on mu_n IS a configuration on
     mu_{n/2}" -- is the glue TYPE-PRESERVING?  CCC's cycle needs the
     same kind of object to recur.  Measured: the value type BROADENS
     every step (0/1 -> 0/1/2 -> ...), so the tower is conformally
     NESTED, not conformally CYCLIC.
  B. THE SELF-SIMILARITY that the glue rides on (R160), and what
     "forgets how big it is" does and does not say.
  C. TWO PROSE-PICTURE CLAUSES: "energy = the spectrum's invariant
     power" (the flat sum is CONSTANT by Parseval, hence carries no
     information) and "sporadics = configurations" (they are
     DIFFERENCES).
"""

from itertools import combinations
from math import comb
import cmath


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def fold_vec(v):
    m = len(v)
    h = m // 2
    return tuple(v[x] + v[x + h] for x in range(h))


# ----------------------------------------------------------------- section A
rule("A. THE GLUE'S TYPE CHECK -- IS THE TOWER CYCLIC OR NESTED?")

n, t = 16, 6
c0 = (0, 1, 3, 6, 10, 13)
vec = tuple(1 if i in set(c0) else 0 for i in range(n))
print(f"  start: a t-subset of Z/{n}, t = {t}: {c0}")
print(f"         indicator {vec}")
print()
print("  folding, with the value set at each level:")
cur, m, k = vec, n, 0
while m >= 1:
    vals = sorted(set(cur))
    print(f"    level {k}: domain Z/{m:<3d} weight {sum(cur):2d}  "
          f"value set {vals}  {'(0/1 = a SUBSET)' if vals <= [0, 1] else '(NOT a subset -- a multiset)'}")
    if m == 1:
        break
    cur = fold_vec(cur)
    m //= 2
    k += 1
print()
print("  MEASURED OVER ALL CONFIGURATIONS: does level 1 stay 0/1?")
subs = list(combinations(range(n), t))
stay = 0
for c in subs:
    v = tuple(1 if i in set(c) else 0 for i in range(n))
    if set(fold_vec(v)) <= {0, 1}:
        stay += 1
print(f"    {stay} of {len(subs)} configurations fold to a 0/1 vector "
      f"({100*stay/len(subs):.2f}%)")
print()
print("  SELF-CORRECTION, MADE BY THIS SCRIPT'S OWN MEASUREMENT.  My first")
print("  guess was that the type-preserving set is R225's DARK set (the")
print("  (n/2)-periodic, B = 0 configurations).  THAT IS EXACTLY BACKWARDS.")
print("    fold(c)(y) = c(y) + c(y+n/2) is 0/1 iff NO antipodal pair is")
print("    DOUBLY occupied, i.e. iff every occupied pair is BROKEN: B = t.")
print("    THOSE ARE THE MAXIMALLY BRIGHT CONFIGURATIONS, not the dark ones.")
bright = comb(n // 2, t) * (2 ** t)
print(f"    count = C(n/2, t) * 2^t = C({n//2},{t}) * 2^{t} = {bright}"
      f"   measured {stay}: match = {stay == bright}")
darkc = comb(n // 2, t // 2)
dvals = set()
for c in combinations(range(n), t):
    s = set(c)
    if all((x in s) == ((x + n // 2) % n in s) for x in range(n)):
        v = tuple(1 if i in s else 0 for i in range(n))
        dvals |= set(fold_vec(v))
print(f"    and R225's DARK set (B = 0, size C(n/2,t/2) = {darkc}) folds to")
print(f"    value set {sorted(dvals)} -- TWICE a subset of the half-crystal,")
print(f"    which is R225's 'pullback image' characterisation seen forward.")
print("  SO BOTH EXTREMES FAIL TO RECUR AS THE SAME TYPE, FOR OPPOSITE")
print("  REASONS: the bright end stays 0/1 (it is the ONLY type-preserving")
print("  set) and the dark end doubles.  The generic configuration does")
print("  neither.")
print()
print("  SO THE GLUE IS EXACT BUT **NOT TYPE-PRESERVING**: the value type")
print("  BROADENS every step (0/1 -> 0/1/2 -> ...), and the only set that")
print("  survives as a subset is the B = t bright end, which is not preserved")
print("  either -- it is preserved for ONE step and then broadens.  CCC's")
print("  cycle needs THE SAME KIND OF")
print("  OBJECT TO RECUR -- that is what makes it CYCLIC.  Here the domain")
print("  shrinks and the value type broadens, monotonically, and the tower")
print("  TERMINATES.  THE HONEST WORD IS NESTED, NOT CYCLIC.")

# ----------------------------------------------------------------- section B
rule("B. THE SELF-SIMILARITY THE GLUE RIDES ON, AND WHAT IT DOES NOT SAY")

print("  R160 banks the self-similar tree: 'the geometry is identical at every")
print("  level'.  That is what makes the RESCALING a rescaling -- the glue map")
print("  (squaring on mu_n = doubling on Z/n) lands on a space of the same")
print("  SHAPE, one octave down.  So the STRUCTURAL half of CCC's gluing is")
print("  real and banked, and only the TYPE half fails (section A).")
print()
print("  PENROSE'S 'IT FORGETS HOW BIG IT IS' [OK] -- what it maps to, and")
print("  what it must NOT be merged with.  In-model the corresponding fact is")
print("  SELF-SIMILARITY: no internal datum records the absolute level, because")
print("  every level looks like every other.  THE BANKED DEPTH-UNREADABILITY")
print("  (R205's I(meter;k) = 0; R231's fold-invariant C(k)) IS CONSONANT WITH")
print("  THIS AND IS A DIFFERENT STATEMENT: R205 is a theorem about what METERS")
print("  can read, proved from fold-invariance; self-similarity is a property")
print("  of the SPACE.  One could imagine a self-similar space with a readable")
print("  level marker, and a non-self-similar space whose meters still could")
print("  not read depth.  CITED AS CONSONANCE, NOT MERGED.")

# ----------------------------------------------------------------- section C
rule("C. TWO PROSE-PICTURE CLAUSES, CHECKED")

print("  CLAUSE: 'energy = the spectrum's invariant power'.")
print("  THE FULL SPECTRAL POWER IS CONSTANT, hence carries NO information:")
for (nn, tt) in ((8, 3), (16, 6), (16, 8)):
    subs2 = list(combinations(range(nn), tt))[:400]
    tot = None
    ok = True
    for c in subs2:
        s = 0.0
        for r in range(nn):
            v = sum(cmath.exp(-2j * cmath.pi * r * x / nn) for x in c)
            s += abs(v) ** 2
        if tot is None:
            tot = s
        elif abs(s - tot) > 1e-6:
            ok = False
    print(f"    (n={nn:2d},t={tt}): sum_r |sigma_r|^2 = {tot:.4f} = n*t = "
          f"{nn*tt}  constant across configurations? {ok}")
print("  -> By Parseval the flat sum is n*t for EVERY configuration, so it")
print("     separates nothing.  R220 measured exactly this ('the full flat sum")
print("     is CONSTANT at n*t = 80 by Parseval').  THE BANKED ENERGY IS")
print("     Q = (n/2)*B (R113/R132), the broken-antipodal-pair count -- a")
print("     quantity that VARIES.  SO THE CLAUSE NAMES THE ONE SPECTRAL")
print("     QUANTITY THAT CANNOT BE THE ENERGY.  CORRECTION REQUIRED.")
print()
print("  CLAUSE: 'sporadics = configurations dark across the low band'.")
print("  R226's V5 identity, verbatim: '{aperiodic colliding balanced ternary,")
print("  supp <= 2t} = {distinct sporadic differences}'.  A SPORADIC IS A")
print("  DIFFERENCE OF TWO CONFIGURATIONS IN ONE FIBRE -- a PAIR object, not a")
print("  configuration.  AND 'dark' collides with R225's banked dark object")
print("  (the B = 0 configurations, |dark| = C(n/2,t/2)), which is a DIFFERENT")
print("  SET OF A DIFFERENT TYPE -- measured in section A as the "
      f"{comb(8,3)} configurations")
print("  that fold to a subset.  TWO CORRECTIONS IN ONE CLAUSE.")

rule("BIT-GAIN 0.0000 -- a naming, an inversion, and a correction list")
