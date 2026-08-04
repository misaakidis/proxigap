#!/usr/bin/env python3
"""R211 -- the ergodic round.  Axiom A / ergodic theory / Ornstein."""
from fractions import Fraction
from math import log

print("="*74); print("R211 -- THE ERGODIC ROUND"); print("="*74)

# ---------------------------------------------------------------- (c) Birkhoff
print("""
(c) BIRKHOFF AT FINITE v -- THE ORBIT IS ABSORBING, SO THE AVERAGES
    CANNOT AGREE, AND THE FAILURE IS TRIVIAL RATHER THAN INFORMATIVE.
""")
print("     n     orbit of a generic point under a -> 2a          terminal")
print("     " + "-"*62)
for v in (3,4,5):
    n = 1<<v; a = 1; orb=[a]
    for _ in range(v+2):
        a = (2*a) % n; orb.append(a)
    print(f"     {n:<5} {str(orb):<45} {orb[-1]}")
print("""
    EVERY orbit reaches 0 in at most v steps and stays: the map is
    EVENTUALLY CONSTANT (R174's banked precondition failure).  So the
    Birkhoff time average of any f is f(0) for EVERY starting point,
    while the space average is the mean of f over mu_n.  THEY AGREE ONLY
    IF f HAPPENS TO HAVE MEAN f(0).  TIME-AVERAGE = SPACE-AVERAGE FAILS,
    AND IT FAILS FOR A DEGENERATE REASON -- not because the system is
    non-ergodic in any informative sense, but because it is ABSORBING.
    A theorem whose hypothesis (measure-preserving, on a probability
    space, with the transformation ergodic) is violated this crudely is
    NOT EVIDENCE ABOUT THE SYSTEM; it is a precondition failure.
""")
# measure preservation, typed
print("""    MEASURE PRESERVATION, THE TWO STATEMENTS TYPED SEPARATELY:
      (i) PUSHFORWARD OF UNIFORM THROUGH THE 2-TO-1 FOLD: uniform on
          mu_n pushes to uniform on mu_{n/2}, since every fibre has
          exactly 2 points.  TRUE, and it is a statement about TWO
          DIFFERENT SPACES.
      (ii) ALONG-TIME PRESERVATION ON ONE SPACE: a -> 2a on mu_n is NOT
          measure preserving for uniform measure -- it is 2-to-1 onto a
          proper subset, and mass piles up at 0.  FALSE.
    THE TWO ARE NOT THE SAME STATEMENT AND MUST NOT BE SUBSTITUTED.""")
h = 4; n = 1<<h
img = {}
for a in range(n): img.setdefault((2*a)%n, 0); img[(2*a)%n]+=1
print(f"      verified n={n}: image size {len(img)} of {n}; fibre sizes "
      f"{sorted(set(img.values()))}; 0 has preimages "
      f"{[a for a in range(n) if (2*a)%n==0]}")

# ---------------------------------------------------------------- (b) places
print("""
(b) THE PLACES-HYPERBOLICITY CANDIDATE -- THE ARITHMETIC IS EXACT AND
    THE TYPING IS THE VERDICT.
""")
print(f"     |2|_infinity = {2}          log = {log(2):.6f}")
print(f"     |2|_2        = {Fraction(1,2)}        log = {log(0.5):.6f}")
print(f"     |2|_l (l odd) = 1        log = 0")
print(f"     PRODUCT FORMULA: sum of logs = {log(2)+log(0.5):.6f}  -> EXACTLY 0")
print("""
    SO THE ARITHMETIC IS EXACT: ONE map, expanding at the archimedean
    place and contracting 2-adically, balanced by the product formula.
    BUT THE TYPE CHECK DECIDES WHAT IT IS.  A hyperbolic splitting is a
    decomposition of a TANGENT SPACE at a point into stable and unstable
    SUBSPACES -- linear-algebraic data attached to a manifold point.
    The places of Q are ABSOLUTE VALUES on a field -- valuation-theoretic
    data attached to no point at all.  THEY ARE DIFFERENT TYPES, and no
    map between them is exhibited or available.
    => NAMED, NOT IDENTIFIED.  This is collect-by-resemblance, the
       sibling of R208's collect-by-numeral, and the same discipline
       applies: the shared word is 'expansion/contraction', and a shared
       word is not a shared decomposition (R192's rule).
    WHAT SURVIVES, AND IT IS WORTH ONE SENTENCE: the product formula
    gives R174's 'chaos is how descent looks when rendered' a CONSERVATION
    FORM -- what is gained archimedeanly is lost 2-adically, exactly.
    THAT IS A NAMING OF A BANKED ROW, ZERO BITS, and it is NOT a
    hyperbolic splitting.""")

# ---------------------------------------------------------------- (d) Ornstein
print("""
(d) ORNSTEIN AS THE RATE'S COMPLETENESS -- THE CENTREPIECE, AND IT IS
    REFUSED ON THREE PRECONDITIONS, ONE OF WHICH IS DECISIVE.

  PRECONDITION 1 -- THE BERNOULLI STATUS IS NOT BANKED.  R174a banks the
  conjugacy in these exact words: 'conjugate to the one-sided Bernoulli
  shift on binary expansions, Lyapunov exponent and KS entropy ln 2.
  ALL THREE NAMES ARE OWN-KNOWLEDGE, UNSCANNED, AND FENCED.'  So the
  input Ornstein needs is fenced own-knowledge, not a banked fact.

  PRECONDITION 2 -- THE SCAN IS SILENT ON INVERTIBILITY.  The sourced
  statement is about 'Bernoulli schemes' / 'Bernoulli shifts'.  R174's
  conjugacy is to the ONE-SIDED shift, and the scan says nothing about
  whether the theorem covers one-sided (non-invertible) systems.  THE
  ROUND CANNOT DISCHARGE THIS AND DOES NOT PRETEND TO: it is an
  UNRESOLVED precondition, recorded as such.

  PRECONDITION 3 -- AND THIS ONE IS DECISIVE, BECAUSE IT SURVIVES EVEN
  IF 1 AND 2 ARE GRANTED: ORNSTEIN WOULD BE REDUNDANT HERE.  The
  theorem's power is for systems whose Bernoulli-ness is known ABSTRACTLY
  but whose conjugacy is not explicit -- the scan's own scope list is
  exactly of that kind (Anosov flows, Sinai billiards, ergodic toral
  automorphisms, the continued-fraction transform).  FOR THE DOUBLING MAP
  THE CONJUGACY IS THE BINARY EXPANSION, EXPLICIT AND ELEMENTARY.  You do
  not need a classification theorem to identify a system you have already
  written an isomorphism for.  ORNSTEIN INPUTS THE CONJUGACY AND OUTPUTS
  THE CONJUGACY.

  AND R174c ALREADY PRICED THE NUMBER: the ln 2 identity is 'A TAUTOLOGY',
  because Lyapunov, KS entropy, R153's rate and the per-branch ledger are
  'NOT FOUR MEASUREMENTS THAT AGREE -- THEY ARE ONE STATEMENT, "THE MAP
  DOUBLES", IN FOUR VOCABULARIES'.  So 'classified by the single number
  ln 2' classifies by a quantity that is ln 2 BY CONSTRUCTION.

  THE PRICING THE COORDINATOR ASKED FOR: is this a FIFTH instance of
  R209's one-null, a new AMBIENT ANCHOR for it, or a DIFFERENT statement?
  ANSWER: DIFFERENT STATEMENT -- and vacuous here.  Ornstein would
  classify the RENDERED system at v = infinity; R209's nulls concern the
  SPORADIC SECTOR's invariants at FINITE v.  DIFFERENT OBJECTS, so NOT a
  fifth instance and NOT an anchor.  The type check decides it, exactly
  as the spec anticipated.
""")
print("="*74); print("SUMMARY: (b) named-not-identified; (c) precondition failure,")
print("trivial not informative; (d) REFUSED on three preconditions, the")
print("third decisive and independent of the other two.  BIT-GAIN 0.0000")
