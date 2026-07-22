# What do we actually contribute? (the LiNbO3 check)

*2026-07-22, orchestrator. User: LiNbO3 is piezoelectric, people have used it for decades —
what do WE contribute? The disciplined, non-defensive answer. This is a re-anchoring note.*

## What is PRE-EXISTING (we contribute NOTHING here) [VERIFIED]
- LiNbO3: non-centrosymmetric (point group 3m / C3v), hence piezoelectric, ferroelectric,
  pyroelectric, electro-optic (Pockels), photorefractive, SHG. All decades-old. Deployed in
  telecom modulators, SAW filters, PPLN frequency doubling, holographic storage.
- Optical/holographic COMPUTING: the optical vector-matrix multiplier (Goodman 1978),
  photorefractive holographic computing / associative memory (Psaltis), the 4f correlator
  (Marechal-Croce 1953), diffractive nets, photonic reservoir computing. ALL established.
- Turing-complete optical MODELS (Woods-Naughton continuous space machine; ray-tracing
  universality). Established, and only universal as IDEALIZATIONS, not scalable devices
  (turing_complete_holographic.md).
=> On the CRYSTAL, the OPTICS, the HARDWARE, the HOLOGRAPHIC COMPUTING: we contribute NOTHING
   NEW. It is all prior art. Building the optical demo = reusing Goodman/Psaltis. Pointing at
   LiNbO3 = pointing at a 60-year-old material. We must SAY this plainly.

## What WE actually contribute [the paper — narrow and real]
The contribution is MATHEMATICAL, not physical:
1. New WORST-CASE list-decoding / PROXIMITY-GAP bounds for Reed-Solomon codes on smooth
   2-power domains mu_n, PAST the Johnson radius (the melting curve; Lambda_max) — new
   SOUNDNESS mathematics for a STANDARD code. This is the genuinely new theorem-content.
2. The arithmetic self-averaging CONJECTURE (C1) and its evidence.
3. The two ARTIFACTS instantiating the math: Diamantane (compressor), Crystalline (prover).
That is the whole contribution. Not a crystal, not an optic, not a machine — a piece of
CODING-THEORY / SOUNDNESS mathematics (and two constructions using it).

## The discipline (the point of the whole session)
The crystal dictionary, the Neumann table, the holographic/optical/LiNbO3 connections, the
machine metaphors: ALL are FRAMING, ANALOGY, and DEMONSTRATION — a way to understand,
communicate, and physically illustrate the concepts. NONE is the contribution. The paper
must NEVER let the beautiful optics/crystal framing masquerade as the result. (crystal_
theory_and_component_mapping.md already fixed this: our EXACT object is algebraic;
everything physical is analogy-or-pun.)

## The ONE small framing observation that is arguably ours [Appendix-B grade, not a theorem]
Light-writable (acentric, LiNbO3-class, photorefractive) and certification-grade
(centrosymmetric, mu_n, selection-rule-protected) are MUTUALLY EXCLUSIVE BY SYMMETRY. That
is a re-reading of Neumann's principle applied to computing-vs-certifying media — a tidy
organizing remark, not new physics, not a theorem. Analogy-ledger material at most.

## One line
We contribute NOTHING to LiNbO3, optics, holographic computing, or hardware — all decades-
old prior art. Our contribution is one piece of mathematics: worst-case proximity-gap /
list-decoding bounds for Reed-Solomon codes on smooth domains past Johnson, plus the
self-averaging conjecture and two constructions. The crystal-and-light story is FRAMING and
DEMONSTRATION for that math, and must be presented as such — never as the novelty.

## Addendum: two user claims — "crystals have different info properties" + "holographic Turing-universal leads somewhere"

CLAIM 1 — "we contribute the idea that different physical crystals have different
information properties." Honest calibration:
- BARE STATEMENT: NOT novel. Neumann's principle (symmetry -> response tensor, ~1885/1920s)
  + a century of engineering (piezo clocks, ferroelectric memory, photorefractive holo,
  SAW) already uses "material property -> function". Search found symmetry is standardly
  "important for designing NLO/ferroelectric-memory devices" — the individual mappings and
  the Neumann basis are textbook.
- THE POSSIBLY-NOVEL PART: the SYSTEMATIC TABULATION as a "periodic table of COMPUTING
  functions by crystal symmetry class" (the Neumann table) — a classification of computing
  ROLES (compute/store/transduce/route/certify) by point group, with the tensor argument
  per entry. A quick search did NOT surface an existing such computing-role tabulation
  (found: crystallographic classification, symmetry-for-materials-design, ML symmetry ID —
  none is "computing functions by symmetry class"). So the FRAMING/SYNTHESIS may be a modest
  novel organizing contribution [PLAUSIBLE-NOVEL, needs a real prior-art pass before any
  claim]. It is PEDAGOGICAL/ORGANIZING, Appendix/sequel grade — NOT a theorem, NOT the
  paper's core. Present as "an organizing synthesis" with full Neumann/engineering credit,
  never as a discovery of the underlying physics.
- HONEST STATUS: a candidate secondary contribution (the tabulation + the light-writable-vs-
  certification-grade symmetry exclusion), pending a proper prior-art check. Do NOT claim it
  as core.

CLAIM 2 — "holographic Turing-universal can lead somewhere." Honest directions (which are
OURS vs the field's):
- [FIELD, not ours] Making optical nonlinearity cascadable/scalable (graphene, photonics) —
  the engineering frontier that would make optical Turing machines physical. Not our lane.
- [GENUINELY OPEN, partly ours] The COMPUTE-CERTIFY HYBRID: analog optical machine COMPUTES
  (fast, Turing-universal-in-idealization, approximate) + our crystal machine CERTIFIES
  (exact, Freivalds/spot-check). The user set certify aside, but the ultimate synthesis
  (light computes, crystal certifies) is a real open direction and the one place our work
  meets the holographic-Turing line. Candidate to develop.
- [LIKELY-NEGATIVE but clarifying, ours] EXACT optical Turing machine: to be exact you must
  discretize -> finite-field arithmetic -> which optics cannot do natively (the recurring
  wall). So "exact optical universality" loops back to needing our finite-field machine =>
  a clarifying impossibility, not a device. Worth stating cleanly.
- HONEST verdict: it leads somewhere as a SYNTHESIS (compute-certify hybrid) and as a
  clarifying boundary (exact needs finite fields), NOT as a new optical device (that is the
  field's engineering problem, exponent-conserved). Develop the hybrid if the user wants.
