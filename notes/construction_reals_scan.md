# Construction of the real numbers — literature scan

Scanner report (feeds R89, task #145, 2026-07-30), transcribed by the
orchestrator. Source: Wikipedia "Construction of the real numbers" (live
HTML, two passes). Not banked — a note for R89 to adjudicate.
VOCAB/CONTENT flags are the scanner's, unadjudicated.

## 1. Complete list of constructions in the article

| Construction | Mechanism | Structure needed on ℚ |
|---|---|---|
| Cauchy sequences | equivalence classes of Cauchy sequences of rationals mod null sequences | metric (archimedean absolute value) |
| Dedekind cuts | partitions (A,B), A nonempty, closed downward, no greatest element | ORDER ONLY (no metric) |
| Hyperreal quotient | ℝ = B/I, limited hyperrationals mod infinitesimals | ultrafilter/nonstandard machinery |
| Surreal-subfield | ℝ = the maximal ARCHIMEDEAN subfield of the surreals | none directly — reals picked out of a larger field BY the archimedean condition itself |
| Eudoxus reals | equivalence classes of almost homomorphisms f: ℤ→ℤ ({f(n+m)−f(m)−f(n)} finite), mod bounded difference; + pointwise, × composition | none — bypasses ℚ, straight from ℤ |
| Other (refs only) | de Bruijn, Rieger, Knopfmacher² | — |

## 2. Cauchy construction — the completion-machinery generality

Exact: sequences of rationals, equivalent when "the difference between
them tends to zero." The article explicitly states the construction "can
be used for the completion of any metric space, simply by replacing
everywhere |x−y| with d(x,y)" and, in the SAME section: "the fields of
p-adic numbers can be defined as the completions of the rationals with
respect to other absolute values, the p-adic absolute values." I.e. the
identical machinery with |·|_p yields ℚ_p — sourced precisely, one
section.

## 3. Dedekind construction — order-only

Exact: "A Dedekind cut in an ordered field is a partition of it, (A, B),
such that A is nonempty and closed downwards, B is nonempty and closed
upwards, and A contains no greatest element." Embedding: q ↦ {x ∈ ℚ :
x < q}. The order-only point is CONTENT-supportable BY OMISSION (no
metric object appears anywhere in the section), not by an explicit
meta-sentence — flag as strong-but-indirect sourcing.

## 4. Uniqueness / axiomatic characterization — with a shape correction

- "Given the result of any two such constructions, there is a unique
  isomorphism of ordered fields between them."
- "An axiomatic definition of the real numbers consists of defining them
  as the elements of a complete ordered field."
- SHAPE CORRECTION (scanner's precise finding): "Archimedean" is NOT one
  of the article's main axioms. It appears only as: "Axiom 4, which
  requires the order to be Dedekind-complete, implies the Archimedean
  property (though the converse does not hold)." So the correct
  characterization is: ℝ = the unique complete ordered field, and
  completeness ⟹ Archimedean (strictly one-way), NOT
  "Archimedean + completeness" as co-equal axioms. R89 must use the
  article's direction of implication if citing.

## 5. Eudoxus reals — reals straight from ℤ

"Let an almost homomorphism be a map f : ℤ → ℤ such that the set
{f(n+m)−f(m)−f(n) : n,m ∈ ℤ} is finite." Almost-equal = bounded
difference; ℝ = classes; addition pointwise, multiplication =
COMPOSITION. No ℚ intermediate. The scanner flags this as the strongest
structural match to "reals as boundary data of an integer tower":
bounded-deviation-from-additivity classes of self-maps of ℤ.

## 6. Ostrowski / p-adics / adeles

- Ostrowski: NOT mentioned anywhere — clean negative (second consecutive
  scan with an Ostrowski sourcing miss; if R89 needs it by name, source
  from the "Ostrowski's theorem" page, not fetched this round).
- p-adics: one sentence, inside the Cauchy section (quoted in §2). No
  adelic framing, no product-of-completions statement, no classification
  of absolute values.

## Scanner's VOCAB/CONTENT flags (unadjudicated)

- §2 (same-machinery-different-absolute-value) and §5 (Eudoxus,
  reals-straight-from-ℤ) = strongest CONTENT candidates — explicit
  on-topic sentences, not shared terminology.
- §4 = CONTENT candidate WITH the shape correction (completeness ⟹
  Archimedean, one-directional, non-converse).
- §3 = CONTENT-supportable by omission (indirect).
- §6 = sourcing miss for Ostrowski by name.
