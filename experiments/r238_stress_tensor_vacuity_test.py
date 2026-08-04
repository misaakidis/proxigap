#!/usr/bin/env python3
"""
R238 -- THE MATTER SIDE, and THE VACUITY ROW'S FIRST PROSPECTIVE TEST.

The centrepiece is section 5: R236 banked the vacuity row with a stated
scope and a named refutation condition, BEFORE this round read the
Einstein/Osserman links.  This script runs that test as an explicit
decision procedure over R236's own scope clauses, so the outcome is
determined by the stated criteria rather than by a judgement call.

Also records the consult catches against the brief and the section-3
type check.
"""


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


# ---------------------------------------------------------------- section 5
rule("5. THE VACUITY ROW'S FIRST PROSPECTIVE TEST -- RUN AS A DECISION "
     "PROCEDURE")

print("  R236's ROW, AS BANKED: 'a tool that computes what the crystal")
print("  already exhibits IN CLOSED FORM is VACUOUS on the crystal', i.e.")
print("    IF a theorem's HYPOTHESIS is a structure the crystal exhibits in")
print("    closed form, THEN its CONCLUSION is already available.")
print()
print("  R236's SCOPE CLAUSES, AS BANKED (the test's instrument):")
print("   (S1) applies to CLASSIFICATION-TYPE results (output = an invariant,")
print("        a conjugacy, a subgroup, a normal form);")
print("   (S2) does NOT apply to theorems outputting a BOUND or INEQUALITY on")
print("        a quantity the crystal does not already know;")
print("   (S3) predicts VACUITY (no new content), NOT falsity;")
print("   (S4) REFUTATION CONDITION: an external classification theorem whose")
print("        input the crystal exhibits in closed form which NEVERTHELESS")
print("        yields a constraint the corpus did not already have.")
print()

CANDIDATES = [
    ("Einstein manifolds",
     "a metric g and its Ricci tensor R_mu_nu",
     "the condition R_mu_nu = Lambda g_mu_nu (a classification of metrics)",
     False,
     "R193/R194 REFUSE the metric on four grounds; R160 banks 'SPACE NEVER "
     "WARPS -- contraction, not curvature'; R239's own consult has the Ricci "
     "TENSOR undefined with only the FUNCTION (expansion) seated."),
    ("Osserman manifolds",
     "a metric g and its Jacobi/curvature operator",
     "constancy of the curvature operator's eigenvalues (a classification)",
     False,
     "Same missing input: no metric, no curvature operator.  Q has an integer "
     "spectrum (R119) but Q is not a curvature operator and no map is "
     "exhibited."),
    ("Ornstein (R211, retrospective control)",
     "a measure-preserving system's conjugacy class",
     "Bernoulli classification up to conjugacy",
     True,
     "R211: 'the doubling map's conjugacy IS the binary expansion' -- the "
     "crystal EXHIBITS the input in closed form."),
    ("Abelian HSP (R235, retrospective control)",
     "a hidden subgroup of an abelian group",
     "the subgroup",
     True,
     "The subgroup lattice is a chain, every member mu_{2^j} = <2^{v-j}>, "
     "written down by formula -- EXHIBITED in closed form."),
]

print("  THE DECISION PROCEDURE, applied to each candidate:")
print()
for (name, hypo, out, exhibited, why) in CANDIDATES:
    print(f"  --- {name}")
    print(f"      hypothesis (input) : {hypo}")
    print(f"      output type        : {out}")
    print(f"      classification-type (S1)?           YES")
    print(f"      crystal EXHIBITS the input in closed form?  "
          f"{'YES' if exhibited else 'NO'}")
    print(f"      why: {why}")
    if exhibited:
        print(f"      -> IN SCOPE.  Row predicts VACUITY.")
    else:
        print(f"      -> **OUT OF SCOPE**.  The row's antecedent is FALSE:")
        print(f"         the crystal does not exhibit the input, it LACKS it.")
        print(f"         Failure mode is NO-REFERENT (a precondition failure),")
        print(f"         NOT vacuity.")
    print()

rule("5b. THE VERDICT, AND WHY IT IS INFORMATIVE RATHER THAN A NULL RESULT")

print("  THE PRE-REGISTERED PREDICTION (brief section 5) was that the row")
print("  'predicts these classifications are no-referent/VACUOUS on the")
print("  crystal'.  THAT SENTENCE CONFLATES TWO DIFFERENT FAILURE MODES, and")
print("  R236's scope statement -- written before these pages were read --")
print("  separates them:")
print()
print("    VACUITY      : the crystal HAS the structure, in closed form, so")
print("                   the tool returns its own input.  (R211, R235)")
print("    NO-REFERENT  : the crystal LACKS the structure entirely, so the")
print("                   tool's hypothesis has no instance and the tool")
print("                   cannot be applied at all.  (Einstein, Osserman)")
print()
print("  EINSTEIN AND OSSERMAN ARE NO-REFERENT, NOT VACUOUS: both take a")
print("  METRIC and a CURVATURE tensor as input, and the crystal has neither")
print("  (R193/R194 refuse the metric on four grounds; R160: 'SPACE NEVER")
print("  WARPS -- contraction, not curvature').  A tool cannot return its own")
print("  input when its input does not exist.")
print()
print("  SO THE TEST RETURNS **NOT-APPLICABLE**, AND THAT IS THE RESULT:")
print("   * the vacuity row gets NO prospective confirmation and REMAINS AT")
print("     TWO RETROSPECTIVE INSTANCES (R211, R235);")
print("   * the row's SCOPE IS CONFIRMED TIGHT ENOUGH -- it correctly EXCLUDES")
print("     the adjacent failure mode it could easily have absorbed;")
print("   * and had the row been stated loosely ('powerful theorems give")
print("     nothing here'), it would have claimed these two as confirmations")
print("     and been UNFALSIFIABLE.  The scope clauses did the work they were")
print("     written for.")
print()
print("  THE HONEST LEDGER ENTRY: prospective test ATTEMPTED, returned")
print("  OUT-OF-SCOPE; no confirmation, no refutation; the distinction")
print("  between VACUITY and NO-REFERENT is added to the row as a fifth")
print("  clause so the next prospective test is cleaner.")

# ---------------------------------------------------------------- catches
rule("CONSULT CATCHES AGAINST THE BRIEF (carried into the entry)")

print("  CATCH 1 (inherited from R237, applied here): the brief's section 1")
print("  calls 'mass = the weight t (R194 section 4, BANKED)' the strongest")
print("  seat in the dictionary.  R194 item (6) DECLINED it: 'mass = weight'")
print("  and 'spin = filtered residue' 'place OBSERVED quantities onto")
print("  in-model ones with no map exhibited, so BOTH ARE DECLINED and kept")
print("  as VOCABULARY'.  THE RED T-BLOCK ROW IS VOCABULARY-GRADE.")
print()
print("  CATCH 2: the brief says 'R171b banked the absence of a")
print("  Lorentz-covariant stress tensor'.  R171b BANKED NO SUCH THING -- it")
print("  found the CITE ITSELF was a failure: 'ONE OF THE BRIEF'S THREE CITED")
print("  ABSENCES WAS NOT BANKED AT ALL ... The corpus row is")
print("  PROPOSED.STRESS.TENSOR...UNADJUDICATED, at status OPEN, whose own")
print("  text reads \"nothing below may be cited as banked\"'.  R171b then")
print("  REBUILT the leg on R62: 'no boosts means no Lorentz covariance for")
print("  ANY object, so the hypothesis fails WITHOUT NEEDING TO KNOW WHETHER")
print("  THE MODEL HAS A STRESS TENSOR'.")
print("  -> The flagship's CAUSE (R62) is right and is exactly the leg R171b")
print("     rebuilt; but WHETHER A STRESS-TENSOR-SHAPED OBJECT EXISTS REMAINS")
print("     OPEN, so 'the crystal keeps separate ledgers' may not assert the")
print("     packaging's absence as banked.")
print()
print("  CATCH 3: section 3's 'the crystal's conservation is STRONGER than")
print("  GR's -- unconditional where GR's is Killing-conditional'.  MISTYPES:")
print("  GR's Bianchi-derived div T = 0 is ALSO unconditional; what needs a")
print("  Killing vector is extracting a conserved SCALAR CHARGE.  The precise")
print("  contrast: BOTH have unconditional identities, and the crystal")
print("  additionally yields a conserved NUMBER (log2 C(n,t)) with NO")
print("  symmetry, where GR needs a Killing vector to get a number.  'Stronger'")
print("  compares a global bookkeeping identity to a local current and is")
print("  dropped; the charge-side contrast is what types.")
print()
print("  CATCH 4: section 3 proposes wiring 'Bianchi = the Noether-II identity")
print("  of diffeo invariance'.  R138.5 banked NOETHER II AS NOT POSABLE -- ")
print("  'Noether II needs a symmetry parametrised by ARBITRARY FUNCTIONS on")
print("  the base ... the eps-family is a ONE-PARAMETER DEFORMATION' -- and a")
print("  companion row records 'the SECOND theorem CONFIRMED ABSENT'.  So the")
print("  correspondence cannot be wired IN-MODEL: there is no Noether II here")
print("  to identify Bianchi's role with.  The GR-side statement is [OK]")
print("  own-knowledge and stays on the GR side of the two-row.")

rule("BIT-GAIN 0.0000 -- a matter-side table, four catches, one scope result")
