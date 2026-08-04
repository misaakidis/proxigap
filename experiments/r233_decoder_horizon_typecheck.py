#!/usr/bin/env python3
"""
R233 -- THE TYPE CHECK on the brainstorm's priority candidate:
"the observer is a decoder; the horizon IS the list-decoding radius."

The brief itself says mistype-is-the-result.  This script runs the check
against the corpus's OWN banked decoding statements rather than against
the candidate's shape.

  A. The decoding-radius ladder at the prize's rate, from the survey's
     exact definitions, with the banked q-ary capacity reproduced.
  B. THE AXIS CHECK: on which coordinate does R148's horizon live, and
     on which does the list-decoding radius live?
  C. The brief's section-1 implication: does finite-pullback imply
     rendering-invariance?  R226's own twist measurement answers it.
"""

from math import log2, log, sqrt, comb
from itertools import combinations


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


# ----------------------------------------------------------------- section A
rule("A. THE DECODING-RADIUS LADDER (survey definitions, banked numbers)")

rho = 0.5
print(f"  rate rho = {rho}")
print(f"  minimum distance    delta_min   = 1 - rho (+1/n) = {1-rho:.6f}")
print(f"  UNIQUE decoding     delta_min/2                  = {(1-rho)/2:.6f}")
print(f"  JOHNSON radius      1 - sqrt(rho)                = {1-sqrt(rho):.6f}")
print(f"  CAPACITY (large q)  1 - rho                      = {1-rho:.6f}")


def Hq(x, q):
    """q-ary entropy, natural logs, as the survey defines it."""
    if x <= 0:
        return 0.0
    if x >= 1 - 1.0 / q:
        x = 1 - 1.0 / q
    return (x * log(q - 1) + (-x * log(x) - (1 - x) * log(1 - x))) / log(q)


def invHq(target, q):
    lo, hi = 0.0, 1 - 1.0 / q
    for _ in range(200):
        mid = (lo + hi) / 2
        if Hq(mid, q) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


qq = 2 ** 256
dl = invHq(1 - rho, qq)
print(f"  q-ARY CAPACITY      H_q^-1(1-rho), q = 2^256      = {dl:.6f}")
print(f"    banked figure (CAPACITY.IS.OUR.UPPER.END): 0.496094 -> "
      f"match = {abs(dl-0.496094) < 1e-5}")
print()
print("  SO THE BAND THE PRIZE LIVES IN, from the banked rows:")
print("    OCCUPANCY.PAST.JOHNSON: 'A BOUND THAT PASSES THE JOHNSON RADIUS,")
print("      by replacing the metric hypothesis with a linear one ...")
print("      NO SQUARE ROOT AND NO JOHNSON RADIUS'")
print("    CAPACITY.IS.OUR.UPPER.END: 'THE UPPER END OF OUR BRACKET IS")
print("      EXACTLY THE q-ARY LIST-DECODING CAPACITY'")
print("    the survey: 'delta* = largest delta with worst-case list")
print("      polynomial in n.  Known: 1 - sqrt(rho) = Johnson <= delta* <=")
print("      1 - rho = capacity; pinning it for STRUCTURED L is open.'")
print(f"  -> the prize parameter delta* is BRACKETED in "
      f"[{1-sqrt(rho):.4f}, {dl:.4f}], i.e. it lives in the LIST-DECODING")
print("     band, strictly ABOVE unique decoding.  THAT MUCH THE CANDIDATE")
print("     GETS RIGHT.")

# ----------------------------------------------------------------- section B
rule("B. THE AXIS CHECK -- AND THIS IS WHERE THE CANDIDATE MISTYPES")

print("  R148's horizon, verbatim from the banked claim:")
print("    'THE QUERY BUDGET IS EXPANDABLE AND REACHES ZERO -- MEASURED at")
print("     (16,4,97), Lambda_max by w = 44, 4, 4, 1, 1, 1 for w = 1..6")
print("     (hidden bits 5.46, 2.00, 2.00, 0.00, 0.00, 0.00)'")
print()
lam = [44, 4, 4, 1, 1, 1]
print("    w      Lambda_max   hidden bits = log2 Lambda_max")
for i, L in enumerate(lam, start=1):
    print(f"    {i}      {L:3d}          {log2(L):.2f}")
horizon_w = min(i for i, L in enumerate(lam, start=1) if L == 1)
print(f"  -> R148's horizon = min{{w : Lambda_max(w) = 1}} = w = {horizon_w}")
print()
print("  NOW THE TWO BOUNDARIES, SIDE BY SIDE:")
print("    R148 HORIZON            : the least QUERY BUDGET w at which the")
print("                              list collapses to a SINGLETON")
print("                              -> Lambda = 1, i.e. UNIQUE decoding")
print("                              -> coordinate: w, an OBSERVER RESOURCE")
print("    LIST-DECODING RADIUS    : the largest DISTANCE delta at which the")
print("                              list is still polynomial (delta*)")
print("                              -> Lambda = poly, about to blow up")
print("                              -> coordinate: delta, a WORD-TO-CODE")
print("                                 metric quantity")
print()
print("  TWO MISTYPES, EACH DECISIVE:")
print("   (1) OPPOSITE ENDS OF THE SAME BAND.  R148's horizon is where the")
print("       list becomes SINGLE-VALUED (Lambda = 1, the UNIQUE-decoding")
print("       condition).  The list-decoding radius is the OUTER edge, where")
print("       the list stops being polynomial.  The candidate identifies the")
print("       INNER boundary with the OUTER one.")
print("   (2) DIFFERENT COORDINATES.  w is a QUERY BUDGET (observer-side);")
print("       delta is a DISTANCE (domain-side).  R109 already banked exactly")
print("       this separation: the wall is 'the RESOURCE COST OF THE CHEAP")
print("       PROBE -- a fact about observers, never the domain.'")
print("       An observer-resource threshold and a metric radius are")
print("       different types, and R109 is the row that says so.")

rule("B2. AND WHERE DOES THE SPORADIC SECTOR ACTUALLY SIT?")
print("  The sporadic sector is defined by a BAND CONDITION -- differences")
print("  vanishing on the q syndrome rows 1..q (R226's V5: {aperiodic")
print("  colliding balanced ternary, supp <= 2t} = {distinct sporadic")
print("  differences}).  NO delta APPEARS IN THAT DEFINITION.")
print("  So the sporadic sector does NOT 'sit at the list-decoding radius':")
print("  it is band-defined, not radius-defined.  What DOES sit in the")
print("  Johnson-to-capacity band is the PRIZE PARAMETER delta*, a different")
print("  object from the sporadic set.")
print()
print("  THE ONE GENUINE CONNECTION, STATED EXACTLY: a FIBRE (words sharing")
print("  a band syndrome) IS a list, and Lambda_max IS a list size -- so the")
print("  corpus's Lambda really is the decoder's Lambda.  The decoder frame")
print("  is therefore the corpus's OWN language, not an import.  What fails")
print("  is the specific identification of the HORIZON with the LIST-DECODING")
print("  RADIUS, not the decoder vocabulary itself.")

# ----------------------------------------------------------------- section C
rule("C. SECTION 1's IMPLICATION: does finite-pullback => rendering-invariant?")

print("  The rendering mu_n -> C depends on the choice of primitive root;")
print("  that choice is the UNIT TWIST (R221/R177's torsor).  So a")
print("  rendering-invariant statement must be invariant under r -> r*c.")
print()
print("  R226's sweep measured exactly this, and the answer is NO:")
print("    'the accidental-zero count is WINDOW-RELATIVE, and the twist")
print("     carries the window {1..q} to {c, 2c, ..., qc}.  Measured: 1848 of")
print("     1848 twisted images of the 264 sporadic delta leave the sporadic")
print("     set entirely, and ALL 1848 CHANGE THE COUNT.'")
print()
print("  FIRST, A SELF-CORRECTION MADE BEFORE ANY CONCLUSION IS DRAWN.")
print("  My first proposed mechanism was 'the twist moves the window, so the")
print("  ADDENDS move'.  THAT IS FALSE AND THE MEASUREMENT BELOW SAYS SO:")
print("  at n = 16 with q = 2 the addend multiset is the SAME for every unit,")
print("  because each twisted window still meets shell(16) once and shell(8)")
print("  once.  The mechanism had to be found in the text instead:")
n = 16
window = {1, 2}
from math import gcd
sh = {}
for r in range(n):
    e = n // gcd(r, n) if r else 1
    sh.setdefault(e, []).append(r)
units = [c for c in range(1, n) if gcd(c, n) == 1]
print(f"    n = {n}, window = {sorted(window)}, units = {units}")
print("      c   twisted window   |shell(8) \\ W_c|  |shell(4) \\ W_c|")
for c in units:
    Wc = {(r * c) % n for r in window}
    a8 = len(set(sh[8]) - Wc)
    a4 = len(set(sh[4]) - Wc)
    print(f"     {c:2d}   {sorted(Wc)}          {a8}                {a4}")
print("  -> ADDENDS INVARIANT AT THIS CELL.  My proposed mechanism is refuted")
print("     by my own table.  The real witness is BANKED, in R166c2:")
print()
print("     'a SECOND CAVEAT RECORDED RATHER THAN HIDDEN: the BAND {r < D} is")
print("      NOT relabelling-invariant, since r -> u*r can carry an in-band")
print("      index OUT of the band; translations preserve everything")
print("      including the band. THE REDUNDANCY THAT LEAVES THE ENERGY ALONE")
print("      AND THE ONE THAT LEAVES THE BAND ALONE ARE NOT THE SAME")
print("      SUBGROUP.'")
print()
print("  And R226's sweep measures the consequence: 1848 of 1848 twisted")
print("  images of the sporadic differences LEAVE THE SPORADIC SET, because")
print("  'the accidental-zero count is WINDOW-RELATIVE, and the twist carries")
print("  the window {1..q} to {c, 2c, ..., qc}'.  The twist is a symmetry of")
print("  the (difference, window) PAIR -- it carries a difference colliding on")
print("  W to one colliding on c^-1 W with the SAME count, 320/320 verified --")
print("  but it is NOT a symmetry of a difference AT A FIXED BAND.")
print()
print("  CONCLUSION: FINITE-PULLBACK DOES NOT IMPLY RENDERING-INVARIANCE, and")
print("  the witness is the corpus's most central finite object: THE BAND")
print("  ITSELF IS NOT RELABELLING-INVARIANT (R166c2).  So section 1's")
print("  proposed refinement is a STRICTLY STRONGER and INDEPENDENT criterion,")
print("  not a consequence of R232's limit-axis rule.  It would, however,")
print("  DISQUALIFY THE BAND -- which is why it cannot simply be adopted as a")
print("  contact criterion without deciding whether the band is 'physical'.")

rule("BIT-GAIN 0.0000 -- a vocabulary type-check; no route, no constraint")
