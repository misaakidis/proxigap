# R102 handoff — the reconciliation (settled) and what remains

Orchestrator transcription of the outgoing reasoner's final report
(2026-07-30; the reasoner exhausted working context after the
R87–R102 arc and handed off rather than produce a substandard entry).
Task #165. Nothing below is banked yet — the fresh reasoner lands it.

## SETTLED — the discrepancy reconciliation (no rework needed)

At n=32, p=193, D=2: raw shapes give SIX classes; the identical pairs
through the builder's canonical_full collapse to EXACTLY TWO:

  RAW        AL/ST 106  AL/AL 17  AL/BL 90  ST/ST 80  ST/BL 106  BL/BL 17
  CANONICAL  AL/AL 224  AL/ST 192            (total 416 = 832/2)

- Ordered-vs-unordered factor confirmed (416 = 832/2).
- Raw-SS examples canonicalize as predicted: (0,17|4,22) → AL/ST;
  (0,18|13,28) → AL/ST; (0,20|1,22) → AL/AL.
- RAW BLOCK-SHAPE IS NOT AN ORBIT INVARIANT (unit multiplication mixes
  blocks and offsets). The absence is NOT vacuous by construction (no
  independent within-block flips in the group); what is empty is the
  set of orbits whose LEX-MIN representative is SS-shaped.

## RETRACTED — the ℤ-basis absence argument

The outgoing reasoner's Φ_{2^v} ℤ-basis argument proved the RAW
statement (SS pair with all four exponents in [0,h) forces A=B or
both blocks) — but 80 raw SS pairs EXIST, so the argument is refuted
exactly where it would bite: the [0,h) normalisation is not available
because "straddling" is a shape of the given representative, not a
normal form. Retracted as applied; do not adjust it into orbit form
without a genuinely new derivation.

## THE STATEMENT TO PROVE (item 1, load-bearing)

Strong orbit form: EVERY SS-shaped pair admits an AGL element carrying
it to AL-shape (implies no SS lex-min representative). Verified 3/3 on
examples; the full check over all 80 raw-SS pairs at this cell is a
two-minute run (do it first — a counterexample would change the
target). Then derive: the statement is about units mixing offsets
(x ↦ ux mod n moving points across the n/2 boundary).

## READY REASONING (items 2–4, short)

- Item 2 (constancy): the wreath-vs-AGL collapse (13→2, 146→2) is the
  block-permutation factor quotienting out BLOCK IDENTITY, leaving the
  within-block offset alphabet of size D — why D=2 is constant and
  D=4 (alphabet 4) is not, matching the negative control.
- Item 4 (composition): the offset coordinate IS the σ-parity of
  R89/R93 — ALIGNED vs STRADDLING is the t=2 shadow of the
  anti-fixed-sector decomposition: anti(1_A) has coefficient-sum +2
  (aligned) vs 0 (straddling).
- Item 3 (scope fence for the bank): the catalogue classifies
  NOT-BOTH-FULL-BLOCKS syndrome-matching pairs — not R83's
  non-block-reachable set. The equivalence at t=2, D=2 is probably
  cheap (a 2-set is a full block or not; no block move connects two
  non-blocks) but is UNRUN — check or fence.

## Standing lesson (the outgoing reasoner's own words)

"Shape-of-a-representative is not an invariant" — the same class of
error as the Stage-2 letter-pun, caught the same way: by running the
computation against the source rather than against a reading of it.
