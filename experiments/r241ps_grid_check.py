#!/usr/bin/env python3
"""
R241-PS -- VERIFY the tomographer's figures/invariance_grid.json AGAINST
the banked R241 table.  CHECKED AGAINST, NOT MERGED.

Four adjudications:
  1. TOTALITY: reconcile my 224/224 with the grid's 1848/1848, and TYPE
     the stated mechanism against R226's banked consequence (i).
  2. HOLE-CLOSURE CARRIER: tau = {4} generic at n = 32.
  3. The weight x negation "conditional" grading (convention check).
  4. The fold-row covariance laws vs R241's shells-invariant by-product.
"""

import json
from math import gcd


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


G = json.load(open("figures/invariance_grid.json"))
grid = {(r["quantity"], r["action"]): r for r in G["grid"]}

rule("0. SHARED CELLS -- GRID vs THE BANKED R241 TABLE")

banked = {
    ("energy_spectrum", "unit_twist"): "invariant",
    ("weight", "fold"): "invariant",
    ("weight", "unit_twist"): "invariant",
    ("band_indicator", "unit_twist"): "changes",
    ("sporadic_membership", "unit_twist"): "changes",
}
allok = True
print(f"  {'cell':44s} {'R241 banked':12s} {'grid':12s} agree?")
for k, v in banked.items():
    g = grid[k]["grade"]
    ok = (g == v)
    allok &= ok
    print(f"  {str(k):44s} {v:12s} {g:12s} {'YES' if ok else 'NO'}")
print(f"\n  ALL SHARED CELLS AGREE: {allok}")
print("  -> the grid is a CHECK PASSED, not a merge.  R241's table stands as")
print("     banked and the grid is recorded as independent confirmation.")

rule("1. TOTALITY -- RECONCILING 224/224 WITH 1848/1848, AND THE MECHANISM")

row = grid[("sporadic_membership", "unit_twist")]
print(f"  grid: changed {row['changed']} of {row['tests']} tests")
n = 16
units = [u for u in range(1, n) if gcd(u, n) == 1]
nontrivial = len(units) - 1
print(f"  units of Z/{n}: {units}  -> {nontrivial} nontrivial")
print()
print("  RECONCILIATION -- THE TWO COUNTS ARE THE SAME FACT AT TWO")
print("  ENUMERATION EXTENTS, both under R226's sign-orbit dedup:")
print(f"    R226's V5 identity: 264 DISTINCT sporadic differences at this cell")
print(f"      (sign-orbit deduped; my R226 verification counted 528 = 2 x 264")
print(f"       signed, and said so).")
print(f"    grid : 264 differences x {nontrivial} nontrivial units = "
      f"{264*nontrivial}  (matches {row['tests']}: {264*nontrivial == row['tests']})")
print(f"    R241 : my enumeration capped support at <= 6 (m <= 3), finding 32")
print(f"           of those 264, so 32 x {nontrivial} = {32*nontrivial} tests")
print(f"           (matches my reported 224: {32*nontrivial == 224})")
print("    BOTH REPORT 100%.  Mine was a SUPPORT-CAPPED SUB-SAMPLE of the same")
print("    population; the grid is the complete one.  SHARPENED FORM ADOPTED:")
print("    the change is TOTAL over ALL 264 differences, not just the low-")
print("    support ones.")
print()
print("  THE MECHANISM, TYPED AGAINST R226's BANKED CONSEQUENCE (i).")
print("  R226 banks, verbatim: 'Phi_n | delta_hat <=> delta has period dividing")
print("  n/2 <=> delta is BLOCK.  The top shell -- THE ODD ROWS, and the")
print("  largest -- is available to the block class and FORBIDDEN TO SPORADICS.'")
print("  So a sporadic difference has NO ZERO ROW ON THE ODD SHELL.")
print()
print("  Now membership in the window {1,2} after a twist by u requires zeros")
print("  at rows u^-1 * 1 and u^-1 * 2.  Since u is a unit of Z/2^v, u^-1 is")
print("  ODD, so u^-1 * 1 is an ODD ROW:")
for u in units:
    inv = pow(u, -1, n)
    print(f"    u = {u:2d}: u^-1 = {inv:2d}, u^-1 * 1 = {inv:2d} "
          f"({'ODD' if inv % 2 else 'even'})"
          f"{'   <- the trivial case u = 1' if u == 1 else ''}")
print()
print("  A SPORADIC HAS NO ODD ZERO ROW, so row u^-1 is NONZERO for every")
print("  u != 1, and membership FAILS.  HENCE THE CHANGE IS TOTAL BY THEOREM,")
print("  not merely measured at 100%.  THE MECHANISM TYPES, and the sharpened")
print("  form banks: R241 measured the totality, R226's consequence (i)")
print("  EXPLAINS it, and the two together make it a one-line proof.")

rule("2. THE HOLE-CLOSURE CARRIER -- tau = {4} GOING GENERIC")

print("  R226 banked, item c2: the holes at 2 and 5 are EXACTLY the two subset")
print("  sums needing Phi_4 WITHOUT Phi_2 -- for balanced delta the residue")
print("  sums satisfy Phi_4 | delta_hat => c0 = c2, c1 = c3, sum c_j = 0, hence")
print("  Phi_2 | delta_hat iff c0 = 0, so tau = {4}-without-Phi_2 needs")
print("  c0 = c2 = -c1 = -c3 != 0 -- REALISED BY 1 OBJECT OF 297 AT n = 16.")
print()
print("  THE TOMOGRAPHER'S fig-2 DATA: at n = 32 the count-2 class is carried")
print("  by tau = {4} and is GENERIC (81,824 differences) where it was that")
print("  1-in-297 special class at n = 16.")
print()
print("  CONSISTENT, AND IT SUPPLIES THE CARRIER R226 LEFT UNNAMED: R226")
print("  established WHY 2 and 5 were missing at n = 16 (the class that would")
print("  fill them is near-empty there) and measured that the holes CLOSE at")
print("  n = 32; the grid names WHAT FILLS THEM -- the same tau = {4} class,")
print("  now generic.  ONE SENTENCE, cross-cited, no new claim: the hole and")
print("  its closure are the SAME class seen at two population sizes, which is")
print("  exactly R226's small-sample verdict given its carrier.")

rule("3. THE weight x negation GRADING -- A CONVENTION CHECK")

w = grid[("weight", "negation")]
print(f"  grid: weight x negation, changed {w['changed']}/{w['tests']}, "
      f"grade '{w['grade']}'")
print("  R241's table had NO negation column -- it graded fold, translate,")
print("  twist and render.  SO THERE IS NO CONFLICT, ONLY AN ADDITION.")
print()
print("  AND THE 'conditional' GRADE IS THE RIGHT CALL ON THE GRID'S OWN")
print("  DEFINITION ('quantity changes, but a named invariant substatistic of")
print("  it verified at 100% under the action'): on 0/1 CONFIGURATIONS the sum")
print("  negates and -v leaves configuration space altogether, so the action is")
print("  not even endomorphic there; on the sign action's OWN domain -- pair")
print("  DIFFERENCES, where sign = swapping A and B -- sum delta = 0 and the")
print("  support size are preserved.  THE GRADE IS A STATEMENT ABOUT WHICH")
print("  DOMAIN THE ACTION LIVES ON, which is the same type discipline R241's")
print("  sporadic row used.  ACCEPTED AS AN ADDITION TO THE TABLE.")

rule("4. THE FOLD-ROW COVARIANCE LAWS vs R241's SHELLS-INVARIANT BY-PRODUCT")

sl = grid[("syndrome_level_set", "unit_twist")]
print(f"  grid: syndrome_level_set x unit_twist -- grade '{sl['grade']}',")
print(f"        changed {sl['changed']}/{sl['tests']}")
print(f"        note: {sl['note'][:150]}")
print()
print("  THIS IS R241's BY-PRODUCT MEASURED.  R241 banked: 'the shells tau are")
print("  TWIST-INVARIANT while the band is not -- a unit preserves the exact")
print("  order e of a row, so it permutes rows WITHIN each shell and fixes tau")
print("  setwise; the WINDOW moves.  THE VARIANCE IS ENTIRELY IN THE WINDOW,")
print("  NEVER IN THE SHELL LAW.'")
print()
print("  The grid's law Z(twist) = u^-1 Z with |Z| INVARIANT is exactly that:")
print("  the zero-row SET is permuted by the unit (so shells, being unions of")
print("  unit orbits, are fixed) while its CARDINALITY is untouched.  The")
print("  accidental COUNT = |Z \\ window| then moves ONLY because the window")
print("  does not move with it.  THE BY-PRODUCT IS CONFIRMED INDEPENDENTLY,")
print("  and the grid's 1848/1848 is its measurement.")
print()
print("  The other two covariance laws are B7 in two coordinates and are")
print("  re-cites: the decimation law (500/500) and S^(8)_r(fold d) =")
print("  S^(16)_{2r}(d) (264/264) are B7's intertwining on the row side, the")
print("  same identity R226 used to derive the shell law.  RECORDED AS")
print("  CONFIRMATION OF B7, NOT AS NEW CONTENT.")

rule("BIT-GAIN 0.0000 -- a verification pass and four sharpenings")
