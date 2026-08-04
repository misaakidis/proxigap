#!/usr/bin/env python3
"""R208 -- the Hubble sharpening and the squares conjecture.

(a) THE HUBBLE SHARPENING.  Consult R165b FIRST, as instructed.  Its
    fence turns out to forbid the exact statement the brief proposes as
    the FOR side.
(b) THE SQUARES CONJECTURE in four families, family A TYPE-CHECKED under
    R180's four-kinds discipline -- no membership by resemblance.
"""

ROUTES = "Proxigap/Domain/ROUTES.md"
LEDGER = "corpus/ledger.json"

CITES = [
    "about WHICH systematic or calibration would be responsible",   # R165b fence
    "CALIBRATION OR RENDERING MISMATCH BETWEEN THE INFERENCES",     # R165b b2
    "THE READING STAKES, OBSERVATION ADJUDICATES",                  # R165b
    "q/2 is exactly the number of odd rows",                        # R89
    "A POINT WEIGHS EXACTLY q",                                     # the H row
]


def cite_sweep():
    print("=" * 74)
    print("0.  CITE SWEEP (both banked surfaces)")
    print("=" * 74)
    blob = (open(ROUTES, encoding="utf-8").read()
            + open(LEDGER, encoding="utf-8").read())
    ok = 0
    for c in CITES:
        hit = c in blob
        ok += hit
        print(f"  [{'PRESENT' if hit else 'MISSING':>7}]  {c}")
    print(f"\n  {ok}/{len(CITES)} cites present")
    return ok == len(CITES)


# --------------------------------------------------------------------------
# (a)  THE HUBBLE SHARPENING
# --------------------------------------------------------------------------

def item_a():
    print()
    print("=" * 74)
    print("(a)  THE HUBBLE SHARPENING -- REFUSED AT R165b's OWN FENCE")
    print("=" * 74)
    print("""
  CONSULTED FIRST, AS INSTRUCTED.  R165b banks the Hubble corollary and
  its fence reads, verbatim:

      "NO OBSERVATIONAL-DATA CLAIM IN EITHER DIRECTION -- nothing is
       asserted about the existence, size or significance of any measured
       discrepancy, about any particular measurement, or about WHICH
       systematic or calibration would be responsible; the corollary
       constrains only what KIND of resolution the reading permits."

  THE BRIEF'S PROPOSED **FOR** SIDE IS: "the model's side of the bet is
  resolution AGAINST the absolute channel (ladder systematics)".

  THAT IS THE FORBIDDEN SENTENCE.  It names WHICH systematic would be
  responsible, which is the one thing the fence excludes by name.  The
  sharpening is REFUSED AT ITS PRECONDITION, not weakened.
""")
    print("  AND THERE ARE TWO FURTHER INDEPENDENT BARS.")
    print()
    print("  (a2) R205's THEOREM DOES NOT TRANSPORT.  Its absolutes-vs-ratios")
    print("       result is about THE CRYSTAL'S OWN INSTRUMENTS -- the fold-")
    print("       invariant meters, the total that R126 banks as blind.  The")
    print("       CMB pipeline and the distance ladder are EXTERNAL")
    print("       pipelines; routing a model-internal theorem onto them needs")
    print("       a RENDERING MAP, and R188's law declines the placement when")
    print("       none exists.  The channel typing is a HYPOTHESIS ABOUT AN")
    print("       EXTERNAL PIPELINE, as the brief itself says -- and a")
    print("       hypothesis about someone else's pipeline is not a model")
    print("       output.")
    print()
    print("  (a3) AND THE DEEPER REASON THERE CAN BE NO 'FOR' SIDE AT ALL,")
    print("       WHICH IS THE ROUND'S CONTRIBUTION TO THE REGISTRY.  The")
    print("       model's entire Hubble content is a NEGATIVE: 'the tension")
    print("       resolves WITHOUT NEW DYNAMICS', because 'THERE IS NO")
    print("       DYNAMICS AVAILABLE TO CHANGE H'.  A negative prediction has")
    print("       an AGAINST side by construction (new dynamics kills it) and")
    print("       NO informative FOR side, because every non-exotic cosmology")
    print("       predicts the same negative.  A CONFIRMATION SHARED WITH")
    print("       EVERY RIVAL IS NOT EVIDENCE FOR THIS READING.")
    print()
    print("       => THE SWITCH STAYS ONE-SIDED.  R168e's registry entry is")
    print("          unchanged; no FOR side is registered; and the reason is")
    print("          a general one worth stating: A NEGATIVE PREDICTION CANNOT")
    print("          ACQUIRE A 'FOR' SIDE BY NAMING WHICH RIVAL EXPLANATION")
    print("          WILL WIN, unless the model can derive that naming -- and")
    print("          here it explicitly cannot.")
    print()
    print("  WHAT SURVIVES, AND IT IS SMALL: the absolutes-vs-ratios structure")
    print("  RHYMES with a two-channel description of any measurement")
    print("  programme.  NAMED, NOT IDENTIFIED, NOT REGISTERED AS A SHAPE.")
    print("  R165b's staking sentence stands unchanged and unextended:")
    print("  THE READING STAKES, OBSERVATION ADJUDICATES.")
    return True


# --------------------------------------------------------------------------
# (b)  THE SQUARES CONJECTURE -- FAMILY A TYPE-CHECKED
# --------------------------------------------------------------------------

FAMILY_A = [
    ("|z|^2 = z * zbar",
     "PAIRING", 2,
     "the 2 counts the FACTORS in a product of an element with its "
     "conjugate.  This is the family's defining type."),
    ("G * Gbar  (R73/R125)",
     "PAIRING", 2,
     "Gauss sum against its own conjugate -- the same pairing, the same "
     "2.  MEMBER."),
    ("intensity |deltahat|^2  (R203)",
     "PAIRING", 2,
     "modulus squared of a transform coefficient.  MEMBER -- and R203 "
     "banked that the parity grading makes it sigma-EVEN."),
    ("H(M) = sum_{r<=q} |p_r(M)|^2",
     "PAIRING", 2,
     "a SUM of pairings, so a member -- BUT THE BRIEF CALLS THIS 'Q' AND "
     "IT IS NOT Q.  R206 banked the separation: Q = (n/2)B is the ENERGY, "
     "H = sum|p_r|^2 is the LOCALIZATION MASS, and 'the three quantities "
     "must be kept apart by name'.  NAMING CORRECTED."),
    ("Parseval",
     "PAIRING", 2,
     "an identity BETWEEN two sums of pairings.  MEMBER, as an identity "
     "of the family rather than a new member."),
    ("the Born rule  (R168a)",
     "PAIRING", 2,
     "amplitude modulus squared.  MEMBER, WITH R168a's HOLE CARRIED -- "
     "the derivation's gap travels with every citation."),
    ("the 1/2 exponent in p^{q/2}  (R89)",
     "COUNT", None,
     "NOT A MEMBER.  R89 banked its provenance and ran the category "
     "check explicitly: 'q/2 is exactly the number of odd rows', a "
     "DENSITY OF ODD INTEGERS in {1..q}, and R89's own words are that "
     "'q/2 is a VALUATION v_P(x), an integer measuring divisibility, "
     "while Re(s) = 1/2 is a CONTINUOUS PARAMETER'.  ITS 2 IS A "
     "DENOMINATOR IN A COUNT, NOT AN EXPONENT ON A PAIRING.  Calling it "
     "'the family's inverse -- pairing doubles, cancellation halves' is "
     "MEMBERSHIP BY RESEMBLANCE, which the brief's own instruction "
     "forbids."),
]


def item_b():
    print()
    print("=" * 74)
    print("(b)  THE SQUARES CONJECTURE -- FAMILY A, TYPE-CHECKED")
    print("=" * 74)
    print("\n  R180's DISCIPLINE APPLIED: classify each candidate by what the")
    print("  '2' IS before admitting it.  Members only where the 2 is an")
    print("  EXPONENT ON A PAIRING of an element with its conjugate.\n")
    print("     candidate                              type       admitted?")
    print("     " + "-" * 62)
    members = 0
    for name, typ, ex, _ in FAMILY_A:
        adm = typ == "PAIRING"
        members += adm
        print(f"     {name:<38} {typ:<10} {'YES' if adm else 'NO'}")
    print()
    for name, typ, ex, why in FAMILY_A:
        print(f"     {name}")
        print(f"        {why}")
        print()
    print(f"  FAMILY A ADMITS {members} OF {len(FAMILY_A)} CANDIDATES.")
    print("  THE ONE REJECTION IS THE ONE THE BRIEF WAS PROUDEST OF -- the")
    print("  1/2-exponent as 'the family's inverse'.  R89 already ran the")
    print("  category check that refuses it, one round's worth of work the")
    print("  brief did not consult.")
    print()
    print("  AND ONE ADMITTED MEMBER CARRIES A NAMING CORRECTION: the brief")
    print("  writes 'Q = sum |p_r|^2'.  THAT IS H, NOT Q.  R206 banked the")
    print("  three-way separation and forbade substitution.")

    print()
    print("=" * 74)
    print("(b2)  FAMILIES B, C, D -- DISPOSITIONS ALREADY BANKED")
    print("=" * 74)
    print("""
  B. GEOMETRIC SQUARES (4 pi r^2, r^-2) -- ABSENT WITH REASON, and the
     reason is a DIMENSION fact, not a pairing fact.  These 2s are the
     exponent forced by d = 3 (surface area of a 2-sphere; inverse-square
     falloff).  d = 3 IS UNDERIVED in the model, the tree -> S^2 step is
     a STAKE and not a theorem, and Coulomb's 1/r^2 is routed to the
     RENDERING part (R167 part 14) where it is PRICED, not derived.  SO
     THE 2 HERE IS A DIMENSION COUNT AND BELONGS TO A DIFFERENT TYPE
     ENTIRELY -- absent-with-reason, not a member.

  C. METRIC SQUARES (ds^2, quadratic forms) -- REFUSED, one cause.
     R193/R194 refused the metric-level stitch and R62 banks the single
     cause: NO METRIC, hence no ds^2 to have a square in.  A refusal, not
     an absence.

  D. DYNAMICAL SQUARES (v^2, amplitudes-in-time) -- LAYER DEBTS.  Every
     one needs the unopened interaction layer; R169's L0/L5 remain
     untested.  Owed, not present.
""")
    print("  THE VERDICT SENTENCE:")
    print()
    print('    "ALL SQUARES" IS FALSE.  The 2s in this model are of FOUR')
    print("    DIFFERENT TYPES -- a pairing exponent, a dimension count, a")
    print("    metric form and a dynamical debt -- and only the FIRST is")
    print("    crystal-native wall to wall.  THE INTENSITY/PAIRING FAMILY IS")
    print("    EXACTLY RIGHT, AND IT IS THE ONE THAT CONTAINS THE MODEL'S ONE")
    print("    PROVABLE CRITICAL MAGNITUDE.  The conjecture's error is the")
    print("    same one R180 caught in the order-2 costume family: collecting")
    print("    by the numeral rather than by the type.")
    return members


def main():
    ok = cite_sweep()
    item_a()
    m = item_b()
    print()
    print("=" * 74)
    print("SUMMARY")
    print("=" * 74)
    print(f"  cites .................................... {'PASS' if ok else 'FAIL'}")
    print(f"  family A admits .......................... {m}/{len(FAMILY_A)}")
    print()
    print("  (a) THE SHARPENING IS REFUSED AT R165b's OWN FENCE, which")
    print("      forbids naming WHICH systematic is responsible -- the exact")
    print("      content of the proposed FOR side.  Two further bars: R205's")
    print("      theorem does not transport to external pipelines without a")
    print("      rendering map, and a NEGATIVE prediction has no informative")
    print("      FOR side because every rival shares the confirmation.")
    print("      THE SWITCH STAYS ONE-SIDED.")
    print("  (b) FAMILY A IS THE CONJECTURE'S TRUE CORE and admits 6 of 7.")
    print("      The 1/2-exponent is REJECTED on R89's own category check;")
    print("      the H-called-Q naming is corrected per R206.  'ALL SQUARES'")
    print("      IS FALSE -- four types, one native family.")
    print()
    print("  BIT-GAIN 0.0000")


if __name__ == "__main__":
    main()
