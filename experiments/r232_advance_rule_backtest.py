#!/usr/bin/env python3
"""
R232 -- THE ADVANCE RULE for contact-vs-artifact, constructed and
BLIND-backtested against the corpus's own registers.

R224's largest recorded hole, verbatim: "THERE IS NO ADVANCE RULE deciding
which rendered behaviours count as contact and which as artifact; the
policing (R166, R188, the mapping-missing class) is PER-INSTANCE AND POST
HOC."

=========================== THE RULE, PRE-REGISTERED ==========================
Written here BEFORE the classification pass (the forward-validation
discipline applied to adjudication itself):

  A rendered statement is CONTACT iff it is the image of a banked FINITE
  statement under the rendering -- it survives pullback to the finite
  object.  It is ARTIFACT iff it exists only in the limit (needs v = oo,
  continuity, or completion).

===============================================================================

METHOD.  Each test item carries TWO independent fields:
  * FEATURES  -- read off the rendered statement itself: does a finite
    banked statement pull it back?  does it require a limit?  These are
    the ONLY fields the rule function may see.
  * VERDICT   -- what the corpus actually ruled, recorded separately.
The rule is applied mechanically to FEATURES; the comparison happens
afterwards.  Systematic misses are the result, not a failure.
"""


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


# ------------------------------------------------------------------ the rule
def advance_rule(finite_pullback, needs_limit):
    """The pre-registered rule.  Sees ONLY these two features."""
    if needs_limit:
        return "ARTIFACT"
    if finite_pullback:
        return "CONTACT"
    return "UNCLASSIFIED"      # the rule is silent


# --------------------------------------------------------------- the test set
# (label, round, finite_pullback, needs_limit, actual_verdict, note)
ITEMS = [
    # ---- the reversed-scope-stamp family (the brief: "all artifacts") ----
    ("chaos", "R174", False, True, "ARTIFACT",
     "chaos needs an infinite state space; every orbit absorbs in v steps; "
     "'chaos is a v = oo phenomenon', R139 stamp fires in the MIRROR direction"),
    ("time closes / genus 1", "R178", False, True, "ARTIFACT",
     "'time cannot close at finite v', R43's solenoid is the v = oo home; "
     "reversed scope stamp, third time that window"),
    ("Birkhoff / ergodicity", "R211", False, True, "ARTIFACT",
     "Birkhoff at finite v fails trivially, the orbit absorbing in <= v steps"),

    # ---- the contact register ----
    ("whiteness / equipartition", "R152/R175b", True, False, "CONTACT",
     "the spectral-flatness identity E|c(r)|^2 = t(n-t)/(n-1) exactly, "
     "verified at five cells -- a finite identity, value-free"),

    # ---- cases the brief did not separate: FINITE-ABSENT ----
    ("the arrow is a cascade", "R175a", False, False, "ABSENT-FINITE",
     "absent because B7 makes the fold DIAGONAL, fan-in exactly one -- "
     "a FINITE structural theorem, no limit involved"),
    ("quasi-periodicity", "R215", False, False, "ABSENT-FINITE",
     "absent AT ITS PRECONDITION because every in-model frequency is a row "
     "index -- finite, not a limit"),

    # ---- MAPPING-BLOCKED ----
    ("low-ell step / extinct count", "R165/R166", True, False, "REGISTERED-BLOCKED",
     "finite and prediction-shaped (count = v - ceil(log2 D)) but the "
     "tree/Haar-to-S^2 map is MISSING: 'REGISTERED, NOT STAKED'"),
    ("dark fraction 2^k/n vs fold-age", "R164c", True, False, "REGISTERED-BLOCKED",
     "finite ratio, prediction-shaped, 'BOTH HALVES ARE MISSING'"),

    # ---- TYPE / POLARITY MISMATCH ----
    ("subharmonic resonance", "R229", True, False, "REFUSED",
     "a finite statement DOES pull it back (row r lives v_2(r) ticks) but "
     "the fold is DECIMATION (mode deletion) where a subharmonic response is "
     "mode ADDITION -- opposite operations; also PREDICTIONS F2 FIRED"),

    # ---- PROVENANCE / CALIBRATION ----
    ("holographic 2^408 = S_dS", "R228", True, False, "CALIBRATION-0-BITS",
     "finite and matches to 1.6x, but v = 408 was SET FROM S_dS -- an INPUT, "
     "0 bits (R54); the rule cannot see provenance"),
    ("flatness Omega = 1", "R54", True, False, "CALIBRATION-0-BITS",
     "finite forced tuning matching a measured 1, but fit-or-tautology: "
     "0 bits under either reading"),

    # ---- CALIBRATION-MISSING ----
    ("E = mc^2 one-ledger", "R206", True, False, "WEAKENED",
     "the mass ladder is finite, but it has NO CALIBRATION, so the identity "
     "'is not a statement'; weakened to the units statement"),

    # ---- a clean contact-side control ----
    ("finite-vs-asymptotic heat death", "R205c1", True, False, "CONTACT",
     "the domain halves and reaches one point after EXACTLY v steps, no limit "
     "taken anywhere -- a shape difference no unit convention can erase"),
]

rule("THE PRE-REGISTERED RULE, APPLIED BLIND (features only)")
print("  RULE: CONTACT iff a banked FINITE statement pulls it back;")
print("        ARTIFACT iff it exists only in the limit.")
print()
hdr = f"  {'item':30s} {'round':11s} {'RULE SAYS':14s} {'CORPUS SAYS':20s}"
print(hdr)
print("  " + "-" * 76)
rows = []
for (label, rnd, fin, lim, verdict, note) in ITEMS:
    pred = advance_rule(fin, lim)
    rows.append((label, rnd, pred, verdict, note))
    print(f"  {label:30s} {rnd:11s} {pred:14s} {verdict:20s}")

rule("THE CONFUSION MATRIX")

# collapse the corpus verdicts into the rule's own binary where possible
def agrees(pred, verdict):
    if pred == "CONTACT" and verdict == "CONTACT":
        return "HIT"
    if pred == "ARTIFACT" and verdict == "ARTIFACT":
        return "HIT"
    if pred == "UNCLASSIFIED":
        return "SILENT"
    return "MISS"


from collections import Counter
tally = Counter()
misses = []
for (label, rnd, pred, verdict, note) in rows:
    a = agrees(pred, verdict)
    tally[a] += 1
    if a == "MISS":
        misses.append((label, rnd, pred, verdict, note))
    if a == "SILENT":
        misses.append((label, rnd, pred, verdict, note))

print(f"  HITS   : {tally['HIT']:2d}   (rule and corpus agree)")
print(f"  MISSES : {tally['MISS']:2d}   (rule fires and is wrong)")
print(f"  SILENT : {tally['SILENT']:2d}   (rule returns UNCLASSIFIED)")
print(f"  total  : {len(rows):2d}")
print()
print(f"  Agreement where the rule fires: "
      f"{tally['HIT']}/{tally['HIT'] + tally['MISS']} = "
      f"{100*tally['HIT']/(tally['HIT']+tally['MISS']):.1f}%")

rule("WHERE THE RULE FAILS -- THE MISS-CATEGORIES, WHICH ARE THE RESULT")

cats = {
    "ABSENT-FINITE": ("the phenomenon is ABSENT FOR A FINITE REASON (a "
                      "structural theorem), so it needs no limit and has no "
                      "finite pullback -- the rule is SILENT"),
    "REGISTERED-BLOCKED": ("finite and prediction-shaped, but NO RENDERING MAP "
                           "exists -- the rule says CONTACT, the corpus says "
                           "registered-not-staked"),
    "REFUSED": ("a finite statement pulls it back but is the WRONG TYPE "
                "(deletion vs addition) -- the rule says CONTACT, false positive"),
    "CALIBRATION-0-BITS": ("finite and matching, but the value was an INPUT -- "
                           "the rule cannot see PROVENANCE"),
    "WEAKENED": ("finite, but the ladder has NO CALIBRATION, so the identity "
                 "is not a statement -- the rule cannot see calibration"),
}
seen = []
for (label, rnd, pred, verdict, note) in misses:
    if verdict not in seen:
        seen.append(verdict)
        print(f"\n  [{verdict}]  {cats.get(verdict,'')}")
    print(f"     - {label} ({rnd}): rule said {pred}")

rule("THE VERDICT ON THE RULE")
print("  THE RULE IS SOUND ON EXACTLY ONE AXIS -- THE LIMIT AXIS -- AND BLIND")
print("  ON FOUR OTHERS.  Where it fires on limit-vs-finite grounds it is")
print("  100% correct (the reversed-scope family and the finite contacts).")
print("  It is SILENT on finite-absence and WRONG on four further axes:")
print("    (1) TYPE MISMATCH   -- finiteness does not check that the finite")
print("        object is the SAME phenomenon (R229's decimation-vs-addition)")
print("    (2) MAPPING         -- a finite prediction-shaped statement with no")
print("        rendering map is registered, not contact (R165/R166)")
print("    (3) PROVENANCE      -- a finite match whose value was an INPUT is a")
print("        calibration worth 0 bits (R228/R54)")
print("    (4) CALIBRATION     -- a finite ladder with no calibration is not a")
print("        statement at all (R206)")
print()
print("  SO R224's HOLE NARROWS BUT DOES NOT PATCH: an advance rule EXISTS for")
print("  the limit axis and is now stated; judgment provably lives in the four")
print("  named axes above.  THAT IS THE ROUND'S RESULT -- the misses LOCATE")
print("  the judgment rather than eliminating it.")
print()
print("  AND THIS OPENS NO GATE: it characterises the rendering SIDE (which")
print("  rendered statements are admissible to discuss), and supplies NO")
print("  rendering map for any of them.  The rendering-map gate is untouched.")
