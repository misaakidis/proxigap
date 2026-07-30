# Principal value / branch point / DVR / algebraic geometry — literature scan

Scanner report (feeds R91, task #147, 2026-07-30), transcribed by the
orchestrator. Sources: four Wikipedia pages (live HTML), targeted
extraction. Not banked — a note for R91 to adjudicate. VOCAB/CONTENT
flags are the scanner's, unadjudicated.

## 1. Principal value

- Definition: "the value at a point of the function defined by the
  principal branch"; distinguished as "the one whose argument has the
  smallest absolute value, and, when there are two such values, the one
  with positive real part."
- Arg/log: TWO conventions given ([−π,π] vs [0,2π)); for log the
  article commits to (−π, π].
- Why a choice is needed: "log i does not have one definite value" —
  multiplicity from winding.
- CANONICAL VS CONVENTION — answered directly: "Typically, the
  principal branch is the branch that takes a real value for small
  positive values of the variable." Framed as a practical convention
  (continuity-with-the-reals heuristic), NOT mathematical necessity.
  Datum for R91 item 5a: does our chirality selection have a
  real-continuity-style tie-breaker, or is it FORCED by something the
  branch-cut literature lacks?

## 2. Branch point

- Branch point (lead): a point such that if the function is n-valued
  there, every neighborhood contains a point with more than n values.
- Branch cut: a curve whose removal permits a single analytic branch.
- Taxonomy confirmed: ALGEBRAIC (root extraction; finite winding,
  ramification index e_P), LOGARITHMIC ("impossible to return to the
  original function element by analytic continuation along a curve with
  nonzero winding number" — infinite monodromy, log), TRANSCENDENTAL
  (essential singularity with nontrivial monodromy).
- Monodromy: "branch points are those points around which there is
  nontrivial monodromy" (√z: one circuit swaps the two sheets).
- RAMIFICATION — found with the formula (§Riemann surfaces): "if the
  ramification index is not equal to one, then P is by definition a
  ramification point, and Q is a branch point," and
  e_P = (1/2πi) ∮_γ f'(z)/(f(z)−f(P)) dz — the ramification index as a
  CONTOUR-INTEGRAL WINDING NUMBER. Strongest CONTENT candidate of the
  batch: same name as our banked arithmetic ramification
  (m_l·e₂(l) = φ(n)), analytic definition — R91 must decide same
  invariant in a shared framework vs analogous.

## 3. Discrete valuation ring (terminology audit — by design VOCAB)

- Definition: PID with exactly one non-zero maximal ideal; equivalently
  local + PID + not a field.
- Uniformizer: any irreducible element; generates the maximal ideal;
  synonyms: uniformizing parameter/element, uniformizer, prime element.
- Unique factorization: every nonzero x = α·t^k (α unit, t uniformizer),
  k unique; valuation ν(x) = k·ν(t).
- The TEN equivalent characterizations (verbatim, for aligning
  Lean/prose): (1) local PID not a field; (2) valuation ring with value
  group ℤ; (3) local Dedekind not a field; (4) Noetherian local domain,
  principal maximal ideal, not a field; (5) integrally closed Noetherian
  local of Krull dimension one; (6) PID with a unique non-zero prime
  ideal; (7) PID with a unique irreducible element up to units; (8) UFD
  with a unique irreducible element up to units; (9) Noetherian, not a
  field, every nonzero fractional ideal irreducible; (10) R = {0} ∪
  {x ∈ K : ν(x) ≥ 0} for a discrete valuation ν on Frac(R).
- Examples: ℤ_p; k[[T]]; localizations of Dedekind domains; germs of
  rational functions at a point.

## 4. Algebraic geometry (targeted)

- (a) Varieties→schemes: "algebraic varieties were subsumed into
  Alexander Grothendieck's concept of a scheme … affine schemes or
  prime spectra … antiequivalent to the category of commutative unital
  rings" — subsumption arc, quoted.
- (b) Generic points: NO formal definition on the page — only the
  historical note that the Italian school "used systematically the
  notion of generic point without any precise definition." Sourcing gap
  (needs "Spectrum of a ring" / "Generic point").
- (c) Valuative criteria: COMPLETELY ABSENT from the page. Sourcing gap
  (lives on "Valuative criterion of properness"), not chased this
  round per instruction.

## Scanner's flags (unadjudicated)

- Strongest CONTENT candidate: the ramification-index formula e_P as a
  winding number (same name as our arithmetic e₂; same invariant or
  analogy? — R91's closest look).
- Genuine content datum: principal-branch choice explicitly framed as
  convention (real-continuity heuristic), not necessity — cuts either
  way for the chirality-as-branch-choice thesis.
- DVR material: clean canonical-naming reference, no content surprises.
- AG page: (a) solid quote; (b),(c) page-scope gaps, not mismatches.
