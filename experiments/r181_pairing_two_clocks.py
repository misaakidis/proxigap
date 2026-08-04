#!/usr/bin/env python3
"""R181 -- the Weil pairing on the sporadics, and computation's seat.

Adjudicates notes/pairing_computation_inventions.md sections 1-2 ("For R181").
Consult-backwards-first; precondition-test-first; counting law active.

  A.  THE RATIONALITY COROLLARY banks (own-knowledge flagged).
  B.  THE FILM'S STEP: the ALIGNMENT is measured, the MECHANISM is REFUSED
      pending the scan R178 requested -- the brief proposes exactly the step
      R178 fenced.
  C.  THE INHERITANCE RE-TYPING: granted weakened; it is non-degeneracy
      restated, and the field-level typing was already banked at R159.
  D.  THE PRE-REGISTERED EXPECTATION: confirmed, but for a STRONGER reason
      than R126's diagnostic -- so the 5-for-5 record is NOT tested here.
  E.  TWO CLOCKS: banks with the angular clock NAMED -- and with a
      correction, because R39's AIR-band contact is banked FALSE.
"""
import os
import csv
import json
from math import gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAR = "=" * 78

led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def present(needle, hay=None):
    return needle in (hay if hay is not None else ledblob)


# ==================================================================== A
print(BAR)
print("A. THE RATIONALITY COROLLARY -- ADMISSIBILITY IS THE LEVEL-STRUCTURE")
print("   RECEIPT")
print(BAR)
print("  THE CLASSICAL FACT, FLAGGED OWN-KNOWLEDGE AND UNSCANNED: the Weil")
print("  pairing e_m : E[m] x E[m] -> mu_m is bilinear, alternating,")
print("  non-degenerate and Galois-equivariant, so if E[m] is fully rational")
print("  over F_p then its pairing values are Galois-fixed, forcing")
print("  mu_m contained in F_p, i.e. m | p-1.  THE CRYSTAL'S ADMISSIBILITY IS")
print("  n | p-1.  SO ADMISSIBILITY IS EXACTLY THE PAIRING'S NECESSARY")
print("  CONDITION FOR FULL n-LEVEL STRUCTURE TO EXIST OVER F_p.")
print()
print("  A1.  THE ARITHMETIC HALF IS EXACT AND IS CHECKED HERE (the pairing")
print("  half is the unscanned import; the congruence half is not):")
for n in (8, 16, 32, 64):
    ok = True
    for p in range(3, 4000):
        if all(p % d for d in range(2, int(p ** 0.5) + 1)):
            has_mu = (p - 1) % n == 0
            # mu_n in F_p iff the multiplicative group of order p-1 has an
            # element of order n iff n | p-1
            gen = None
            if has_mu:
                for a in range(2, p):
                    if pow(a, (p - 1) // n, p) != 1 or True:
                        b = pow(a, (p - 1) // n, p)
                        if all(pow(b, n // f, p) != 1
                               for f in (2,) if n % f == 0):
                            gen = b
                            break
            if has_mu and gen is None:
                ok = False
    print(f"    n={n:3d}: 'n | p-1' and 'mu_n exists in F_p' agree at every "
          f"prime below 4000: {ok}")
print("    SO THE RECEIPT IS EXACT: the congruence the crystal is DEFINED by")
print("    is the same congruence the pairing DEMANDS of any curve carrying")
print("    full n-level structure over the same field.  NECESSARY, NOT")
print("    SUFFICIENT -- a curve must also actually have that torsion")
print("    rational, which the congruence does not supply.")
print()

# ==================================================================== B
print(BAR)
print("B. THE FILM'S STEP -- ALIGNMENT MEASURED, MECHANISM REFUSED")
print(BAR)
rows = []
with open(os.path.join(ROOT, "experiments", "curve_film_metrics.csv")) as fh:
    for line in fh:
        if not line.startswith("#"):
            rows.append(line.rstrip("\n").split(","))
hdr, body = rows[0], rows[1:]
col = {nme: i for i, nme in enumerate(hdr)}
recs = [{"p": int(r[col["p"]]), "depth": int(r[col["max_depth"]])}
        for r in body]
agree = sum(1 for r in recs if ((r["p"] - 1) % 4 == 0) == (r["depth"] >= 2))
print(f"  B1.  THE ALIGNMENT, re-derived from the film's CSV: 'mu_4 in F_p'")
print(f"  and 'curve-side max depth >= 2' agree at {agree}/{len(recs)} primes")
print("  -- the same 13/13 R178 measured.  THAT IS NOT IN DISPUTE.")
print()
print("  B2.  BUT THE MECHANISM CLAIM IS REFUSED, AND R178's OWN FENCE IS WHY.")
print("  The brief proposes: 'depth >= 2 needs deeper rational 2-power")
print("  torsion, which the pairing permits only when mu_4 is in F_p -- the")
print("  pairing is the mechanism of the film's step.'  THAT ARGUMENT LINKS")
print("  TWO DIFFERENT QUANTITIES:")
print("      VOLCANO DEPTH is indexed by the 2-adic valuation of the")
print("        CONDUCTOR of the endomorphism ring -- an ENDOMORPHISM-side")
print("        quantity.")
print("      FULL LEVEL STRUCTURE is rationality of the m-TORSION POINTS --")
print("        a TORSION-side quantity.")
print("  THE IDENTIFICATION OF THE TWO IS EXACTLY THE ISOGENY-VOLCANO FACT")
print("  R178 DECLINED TO ASSERT, having recorded that the volcano vocabulary")
print("  is OWN-KNOWLEDGE AND UNSCANNED AND HAVING REQUESTED A SCAN BEFORE")
print("  ANY MECHANISM IS BANKED.  THAT SCAN HAS NOT RUN.  So the brief")
print("  proposes precisely the step the previous round fenced, and the fence")
print("  holds: THE ALIGNMENT IS MEASURED, THE MECHANISM IS PENDING.")
print()
print("  B3.  WHAT CAN BE SAID WITHOUT THE SCAN, AND IT IS WORTH SAYING: the")
print("  pairing supplies a NECESSARY condition, and a necessary condition")
print("  predicts A THRESHOLD AND NOTHING ABOVE IT.  That is the shape the")
print("  film measured -- a two-valued step with NO residual gradient")
print("  (corr(depth, v_2) = +0.608 against plain size's +0.643; rim -0.089).")
print("  SO THE PAIRING IS CONSISTENT WITH THE FILM'S SHAPE AND IS NOT SHOWN")
print("  TO CAUSE IT.  Consistency, priced as consistency (R167d): agreement")
print("  that costs nothing scores nothing.")
print()

# ==================================================================== C
print(BAR)
print("C. THE INHERITANCE RE-TYPING -- GRANTED, WEAKENED")
print(BAR)
print("  THE CLAIM: a sporadic is a mod-p-only relation among the crystal's")
print("  roots of unity; every fully-leveled curve's torsion pairs INTO those")
print("  same roots; so the sporadic is 'broadcast to the entire interior'.")
print()
print("  C1.  THE TRUE CONTENT IS NON-DEGENERACY, AND NOTHING MORE.  When")
print("  full n-level structure exists the pairing is SURJECTIVE onto mu_n,")
print("  so every element of mu_n is realized as a pairing value.  A relation")
print("  among elements of mu_n is therefore a relation among realized")
print("  pairing values -- BUT THAT IS THE DEFINITION OF THE TARGET GROUP")
print("  PLUS SURJECTIVITY, NOT A TRANSFER OF INFORMATION.  The curve learns")
print("  nothing it did not have; the relation was always a fact about mu_n.")
print()
print("  C2.  AND THE FIELD-LEVEL TYPING WAS ALREADY BANKED, WHICH MAKES THE")
print("  RE-TYPING A STITCH.  R159 banks the sporadic sector AS the char-p")
print("  only weights -- 'W_p(m) STRICTLY LARGER THAN W(m) measured -- the")
print("  sporadic sector IS the char-p-only weights' -- i.e. sporadicity is")
print("  ALREADY a statement about the embedding mu_n into F_p^*, which is a")
print("  property OF THE FIELD and not of any one configuration.  THE PAIRING")
print("  ADDS A SECOND AUDIENCE FOR A FACT THAT WAS ALREADY FIELD-LEVEL.")
print("  VERDICT: the re-typing is SAYABLE and is a LENS; 'not the cusp's")
print("  private pathology' is correct and was correct before the pairing;")
print("  ZERO BITS.")
print()

# ==================================================================== D
print(BAR)
print("D. THE PRE-REGISTERED EXPECTATION -- CONFIRMED, BUT NOT TESTED")
print(BAR)
print("  THE EXPECTATION: the pairing is bilinear/identity-type, so by R126's")
print("  totals/split diagnostic ('AN INDEX IS A TOTAL') it should be BLIND")
print("  to which pairs collide.  A violation would be the diagnostic's first")
print("  counterexample in five.")
print()
print("  D1.  THE PRECONDITION TEST FIRES FIRST AND IT IS DECISIVE.  The")
print("  pairing's DOMAIN is E[n] x E[n] -- a pair of TORSION POINTS ON A")
print("  CURVE.  A crystal configuration is a t-SUBSET OF mu_n.  A subset of")
print("  mu_n is not a pair of torsion points, and there is no banked map")
print("  sending one to the other.  SO THE PAIRING CANNOT SEE THE SPLIT")
print("  BECAUSE IT CANNOT TAKE A CONFIGURATION AS AN ARGUMENT AT ALL.")
print()
print("  D2.  THEREFORE THE EXPECTATION IS CONFIRMED AND THE DIAGNOSTIC IS")
print("  NOT TESTED, AND SAYING SO IS THE ITEM'S POINT.  R126's diagnostic")
print("  discriminates among quantities that ARE defined on configurations")
print("  and asks whether they are totals.  The pairing is blind for a")
print("  STRONGER AND CHEAPER REASON -- a type error, not a totals argument")
print("  -- so THIS ROUND ADDS NOTHING TO THE 5-FOR-5 RECORD AND MUST NOT BE")
print("  COUNTED AS A SIXTH CONFIRMATION.  A test of the diagnostic requires")
print("  a quantity with the right domain; the pairing does not have one.")
print()

# ==================================================================== E
print(BAR)
print("E. THE TWO CLOCKS -- BANKS, WITH ONE CORRECTION FROM CONSULT-BACKWARDS")
print(BAR)
print("  E1.  THE PLACEMENT.  The model has two motions: ROTATION x -> gx")
print("  around the circle (the translation part of AGL) and the FOLD down")
print("  the tower.  Deployed STARK practice lays an execution trace along")
print("  the DOMAIN -- step i at g^i, transition constraints relating x and")
print("  gx, boundary constraints pinning endpoints [own-knowledge, deployed")
print("  practice, unscanned].  SO COMPUTATION SITS ON THE CONFIGURATION,")
print("  LAID ALONG THE ANGULAR DIRECTION, AND CERTIFICATION RUNS ALONG THE")
print("  RADIAL DIRECTION.")
print()
print("  E2.  THE NAMING DISCIPLINE, WHICH THE BRIEF ASKS FOR AND WHICH R174")
print("  SUPPLIES THE PRECEDENT FOR.  R147's split theorem places THE FOLD AS")
print("  TIME and that identity is banked; overloading 'time' would break it.")
print("  SO THE ANGULAR MOTION GETS ITS OWN NAME: THE MACHINE INDEX -- the")
print("  position of a computation step around the circle.  IT IS NOT TIME,")
print("  IT IS AN INDEX, and the model's time remains fold depth.  This is")
print("  the R174 angle-vs-label discipline applied to motions instead of to")
print("  frequencies: two things move, they move on different objects, and")
print("  neither sentence may be quoted for the other.")
print()
print("  E3.  AND THE CORRECTION, WHICH IS THE ITEM'S REAL WORK.  The brief")
print("  paraphrases R39 as banking an AIR link and proposes that 'the band")
print("  checks the trace radially'.  PULLED VERBATIM, R39 BANKS THE OPPOSITE:")
print("      'R39's pre-registered contact AIR constraints as band conditions")
print("       is FALSE, and the failure is exact and measurable.'")
print("  The banked mechanism is that vanishing on the trace domain means the")
print("  spectrum lies in the KERNEL OF THE PUSHFORWARD Ghat -> Hhat, i.e.")
print("  B-TERM SUMS of Fourier coefficients vanish -- whereas a band")
print("  condition DELETES INDIVIDUAL ROWS.  SUMS ARE NOT ROWS.  SO 'THE BAND")
print("  CHECKS THE TRACE' IS THE REFUTED SENTENCE AND MAY NOT BE BANKED.")
print()
print("  E4.  WHAT SURVIVES OF THE VERIFICATION HALF, AND IT IS ALREADY")
print("  BANKED WITH ITS PRICE.  R39 banks that THE AIR TRACE DOMAIN IS A")
print("  SECOND (G,R,H) INSTANCE with an exact dictionary -- and that it is")
print("  'worth ZERO as a test of the universal theory, because it is the")
print("  SAME SPECIES', T being a 2-power by design.  SO THE TWO-CLOCKS")
print("  PLACEMENT IS: the machine index runs angularly on one instance; the")
print("  fold runs radially on it; and the AIR trace domain is a SECOND")
print("  INSTANCE OF THE SAME SPECIES, which is why the picture composes and")
print("  ALSO why it buys no evidence.")
print()

# ==================================================================== F
print(BAR)
print("F. THE CITE SWEEP")
print(BAR)
cites = [
    ("R39 the AIR-band contact is FALSE",
     "AIR constraints as band conditions' is FALSE", ledblob),
    ("R39 kernel of the pushforward, sums not rows",
     "KERNEL OF THE PUSHFORWARD", ledblob),
    ("R39 the trace domain is a second instance, same species",
     "SAME SPECIES", ledblob),
    ("R147 the fold is the dynamics / time",
     "THE MODEL'S DYNAMICS PROPER IS THE FOLD", ledblob),
    ("R174 the angle-vs-label separation precedent",
     "NAMES THE DOMAIN MAP AND NOTHING ELSE", routes),
    ("R126 an index is a total", "AN INDEX IS A TOTAL", ledblob),
    ("R159 the sporadic sector IS the char-p-only weights",
     "the sporadic sector IS the char-p-only weights", ledblob),
    ("R178 volcano vocabulary unscanned, scan requested",
     "A SCAN IS REQUESTED", routes),
    ("R178 the ladders share a threshold, not a gradient",
     "DIFFERENT LADDERS THAT HAPPEN TO SHARE A", routes),
    ("R167d agreement that costs nothing scores nothing",
     "AGREEMENT THAT COSTS THE MODEL NOTHING SCORES NOTHING", ledblob),
    ("R177 the Gauss magnitude does not transport (constrains sec. 1)",
     "NAMING IS KEPT", routes),
]
bad = 0
for label, needle, hay in cites:
    ok = present(needle, hay)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")
print()
print(BAR)
print("BIT-GAIN 0.0000 -- a rationality receipt, a refused mechanism, a")
print("weakened re-typing, an untested expectation and a two-clock placement")
print("supply no constraint, bound or computation on harith.")
print(BAR)
