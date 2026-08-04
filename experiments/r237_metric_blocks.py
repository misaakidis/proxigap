#!/usr/bin/env python3
"""
R237 -- THE METRIC'S COLORED BLOCKS vs THE CRYSTAL'S PARTS.

Mostly an adjudication; the one real computation is the section-4
type-check.  What this script records is the CONSULT, because four of the
brief's cited seats do not say what the brief says they say.

  A. FOUR CONSULT-BACKWARDS CATCHES against R194 and R172, quoted.
  B. THE SECTION-4 CANDIDATE TYPE-CHECKED: is the product formula a
     substitute for the signature's FUNCTION?  Decisive test -- a
     signature SELECTS a null cone (a special subset of vectors); the
     product formula holds for EVERY element.  A universal identity
     cannot play a selecting role.  Verified numerically.
"""

from math import log
from fractions import Fraction


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


# ----------------------------------------------------------------- section A
rule("A. FOUR CONSULT-BACKWARDS CATCHES -- THE BRIEF'S SEATS, RE-READ")

print("  CATCH 1 -- THE RED BLOCK IS **NOT** A BANKED SEAT.  The brief:")
print("    'RED / LAPSE -> BANKED SEAT: lapse = REMAINING BUDGET v - k")
print("     (R194 section 3)'.")
print("  R194 ITEM (6), VERBATIM:")
print("    'THE RENDERING-MAP LAW APPLIED, AND BOTH OBSERVATION-TOUCHING")
print("     PLACEMENTS DECLINED.  LAPSE <-> BUDGET: the lapse is a metric")
print("     component of a spacetime RENDERING and the budget is an in-model")
print("     quantity, with NO RENDERING MAP between them ... so the placement")
print("     is DECLINED AS A PHYSICAL IDENTIFICATION and kept only as the")
print("     in-model statement that the budget is exhausted at the boundary.'")
print("  -> DECLINED, NOT BANKED.  What survives is the IN-MODEL sentence")
print("     alone: the budget is exhausted at the boundary.")
print()
print("  CATCH 2 -- THE SIGNATURE HAS **TWO** INDEPENDENT CAUSES, NOT ONE.")
print("  The brief: 'banked absent-with-reason (R194: no indefinite form,")
print("  \"lightlike has NO REFERENT,\" ONE CAUSE R62)'.")
print("  R194 ITEM (5), VERBATIM:")
print("    'SO THE SIGNATURE IS NOT MERELY ABSENT -- IT IS NOT DEFINABLE, FOR")
print("     TWO INDEPENDENT REASONS: no canonical self-pairing, and no")
print("     ordering on the value group.  THAT IS SHARPER THAN R62's ABSENCE,")
print("     WHICH IS ABOUT THE GROUP; THIS ONE IS ABOUT THE PAIRING, AND THE")
print("     TWO ARE INDEPENDENT.'")
print("  -> NOT-DEFINABLE (stronger than absent), and the PAIRING-side cause")
print("     is SHARPER than R62.  'One cause R62' understates the banked row.")
print()
print("  CATCH 3 -- THE NO-HAIR INVENTORY IS **DECLINED**, NOT KEPT.")
print("  The brief: 'the banked Kerr-shaped no-hair inventory (R194 section 4:")
print("  mass + spin, no charge)' and 'the model keeps Kerr's INVENTORY'.")
print("  R194 ITEM (6), VERBATIM:")
print("    'THE NO-HAIR INVENTORY: \"mass = weight\" and \"spin = filtered")
print("     residue\" place OBSERVED quantities onto in-model ones with no map")
print("     exhibited, so BOTH ARE DECLINED and kept as VOCABULARY; THE CHARGE")
print("     SLOT BEING STRUCTURALLY EMPTY SURVIVES, being an in-model")
print("     statement that needs no map.'")
print("  -> ONLY THE CHARGE-SLOT-EMPTY SURVIVES.  Mass and spin are")
print("     VOCABULARY.  So 'the model keeps Kerr's inventory while refusing")
print("     Kerr's mixing' overstates by two thirds of the inventory.")
print()
print("  CATCH 4 -- R172 DID **NOT** RE-ATTACH GW.  The brief's blue-block")
print("  consistency check: 'R172 re-attached GW as RADIATED ANGULAR CONTENT")
print("  -- the one dynamical claim the model makes about this block lands in")
print("  the right block'.")
print("  R172's BANKED ROW IS TITLED:")
print("    'THE.GW.RE.ATTACHMENT.FAILS.ON.DIRECTION.THE.FOLD.HALVES.WHERE.THE")
print("     .WAVE.DOUBLES.SO.THE.LIABILITY.STANDS'")
print("  and R172's own verdict rule: 'ANY LEG FAILS => the liability stands")
print("  unsoftened and the failure is the result'.  What banked is the")
print("  SEPARATE row 'the radiation is made of angular momentum', which")
print("  R172's companion states 'BANKS INDEPENDENTLY OF THE FAILED")
print("  GRAVITATIONAL-WAVE RE-ATTACHMENT'.")
print("  -> THE GW LIABILITY STANDS UNSOFTENED; there is no re-attachment to")
print("     use as a consistency check for the blue block.")

# ----------------------------------------------------------------- section B
rule("B. SECTION 4's SIGNATURE-SUBSTITUTE CANDIDATE -- TYPE-CHECKED")

print("  THE CANDIDATE: 'the crystal's substitute for the signature is")
print("  CANCELLATION BETWEEN PLACES (the product formula), not between")
print("  DIRECTIONS (a quadratic form)'.")
print()
print("  THE DECISIVE TEST IS SELECTION.  A signature's FUNCTION is to SELECT")
print("  a null cone: given a quadratic form, SOME vectors have Q(x) = 0 and")
print("  most do not -- the null set is special and measure-zero.  If the")
print("  product formula is to play that function it must likewise SELECT.")
print()
print("  IT DOES NOT.  The product formula sum_v log|x|_v = 0 holds for EVERY")
print("  nonzero rational, not for a special subset.  Verified:")
print()


def places_sum(fr):
    """sum over places of log|x|_v for a nonzero rational."""
    num, den = abs(fr.numerator), fr.denominator
    s = log(num / den)                     # archimedean
    # p-adic contributions
    primes = set()
    for m in (num, den):
        mm, p = m, 2
        while p * p <= mm:
            while mm % p == 0:
                primes.add(p)
                mm //= p
            p += 1
        if mm > 1:
            primes.add(mm)
    for p in sorted(primes):
        e = 0
        m = num
        while m % p == 0:
            e += 1
            m //= p
        m = den
        while m % p == 0:
            e -= 1
            m //= p
        s += -e * log(p)                   # |x|_p = p^{-v_p(x)}
    return s


for fr in (Fraction(3), Fraction(6), Fraction(7, 5), Fraction(2, 3),
           Fraction(360, 49), Fraction(1, 1)):
    print(f"    x = {str(fr):10s}  sum_v log|x|_v = {places_sum(fr):+.12f}")
print()
print("  EVERY x GIVES ZERO.  A universal identity cannot perform a SELECTING")
print("  function: if all elements are 'null' then none is.  THE CANDIDATE")
print("  MISTYPES -- the product formula is a NORMALISATION (it says the")
print("  places are calibrated against each other), not a CAUSAL SELECTOR.")
print()
print("  AND R194 ALREADY BLOCKS THE STRONGER READING: the signature is NOT")
print("  DEFINABLE here (no canonical self-pairing, no ordering on the value")
print("  group), so there is no FUNCTION left needing a substitute -- one")
print("  cannot relocate the role of a structure that has no referent.  The")
print("  brief's own fence ('it must not re-mint a null direction') is")
print("  therefore satisfied only by DROPPING the candidate, not by moving it")
print("  to the places axis.")
print()
print("  WHAT SURVIVES, SMALLER: the two-places opposition is REAL and banked")
print("  (R174 expansive archimedeanly / contractive 2-adically; R211's")
print("  product formula), and it is a genuine structural feature -- it is")
print("  simply NOT the signature's substitute.  It is a normalisation across")
print("  places, and the signature's absence has its own two banked causes.")

rule("BIT-GAIN 0.0000 -- a per-block table, three fences, one refused candidate")
