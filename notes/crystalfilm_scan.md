# Thin-film interference / epitaxy / photonic crystal — scan

Scanner report (feeds R113, task #175, 2026-07-31), transcribed by the
orchestrator. Three Wikipedia pages, all fetched live; scanner judged no
confabulation-smell (internally consistent, section anchors, explicit
absences) and skipped the raw-HTML re-verification pass — flagged as a
judgment call. Not banked — for R113.

## 1. Thin-film interference

- (a) Two-boundary mechanism (exact): "light waves reflected by the
  upper and lower boundaries of a thin film interfere with one another,
  increasing reflection at some wavelengths and decreasing it at
  others."
- (b) Path difference (exact): OPD = 2·n₂·d·cos(θ₂); constructive:
  2·n₂·d·cos(θ₂) = mλ.
- (c) HALF-WAVE LOSS rule (exact, precisely conditioned): π shift on
  reflection iff the incident-side index is lower ("if n₁ < n₂").
  Soap-bubble worked example: shift at air→film only, flipping the
  conditions (constructive (m−½)λ, destructive mλ) — the rule is
  asymmetric PER INTERFACE, not a blanket film property.
- (d) ANTI-REFLECTIVE COATING (the batch's highest-value item, complete
  and exact, four pieces): quarter-wave thickness d = λ/(4·n_coating);
  index ordering n_air < n_coating < n_glass; BOTH reflections pick up
  the π shift (index ordering ⟹ shift at top AND bottom), so the
  shifts cancel relative to each other and the quarter-wave path alone
  decides: "the reflected waves will be completely out of phase and
  will destructively interfere," while "Interference of transmitted
  light is completely constructive for these films." Engineered
  destructive interference at a DESIGN wavelength, mechanism-level.
- (e) Newton's rings present (spherical-adjacent-to-flat, concentric
  rings, used to measure flatness). Wedge fringes NOT detailed — a
  distinct gap.

## 2. Epitaxy

- (a) Definition (exact): "new crystalline layers are formed with one
  or more well-defined orientations with respect to the crystalline
  seed layer." Homo- vs hetero-epitaxy both exact (same vs different
  material).
- (b) Lattice mismatch: the quantity ε defined; "the amount of strain
  in the film is determined by the lattice mismatch ε"; numeric bound
  "ε < 9% is necessary for obtaining epitaxy." ABSENT: the terms
  "pseudomorphic" / "coherently strained," and the explicit statement
  that the film adopts the substrate's in-plane spacing — content
  present in substance, vocabulary NOT sourceable from this page
  (own-knowledge-with-flag if needed).
- (c) CRITICAL THICKNESS (mechanism present, name absent): "With
  increased thickness, the elastic strain in the film is relieved by
  the formation of dislocations"; "the film experiences a volumetric
  strain that builds with each layer until a critical thickness."
  Matthews–Blakeslee explicitly NOT named; no formula for the
  coherent/relaxed transition. Genuine, precisely-located gap.
- (d) Energy-balance framing CONFIRMED ABSENT: the page is
  phenomenological (strain builds / dislocations relieve), never
  thermodynamic (elastic energy vs fixed dislocation cost). Clean
  negative.

## 3. Photonic crystal

- (a) Band gap (exact): "Disallowed bands of wavelengths are called
  photonic band gaps." Mechanism (exact): "the destructive
  interference of multiple reflections of light propagating in the
  crystal at each interface between layers of high- and low-refractive
  index regions." VOCAB note: "Bragg scattering" not attached to this
  sentence (Bragg mirrors/gratings named elsewhere on the page) —
  placement nuance, not a content gap.
- (b) Electronic-band-gap analogy (exact, stated twice): periodic
  dielectric affects EM propagation "in the same way that the periodic
  potential in a semiconductor crystal affects the propagation of
  electrons, determining allowed and forbidden electronic energy
  bands." Strong, directly quotable CONTENT match.
- (c) DEFECT MODES — one-directional only (the anticipated gap,
  confirmed): creating a nanosize cavity "allows you to guide or to
  trap the light" — defect ⟹ localized states. The page does NOT
  state the converse (perfect crystal ⟹ clean gap, no states in the
  gap). The "only" direction is standard (Bloch-type argument) but is
  OWN-KNOWLEDGE-WITH-FLAG, not page-sourced.
- (d) 1D photonic crystal = Bragg mirror / dielectric stack (exact,
  two quotes): "A Bragg grating is an example of this type of photonic
  crystal"; pre-1987 1D photonic crystals "in the form of periodic
  multi-layer dielectric stacks (such as the Bragg mirror) were
  studied extensively." The bridge to page 1 closed explicitly: a
  stack of interfering thin films IS a 1D photonic crystal.

## Scanner's flags

- Strongest CONTENT: the complete anti-reflective-coating mechanism
  (1d); the 1D-photonic-crystal = Bragg-mirror bridge (3d); the
  electronic-band-gap analogy (3b).
- Epitaxy-page gaps, all named: pseudomorphic/coherent vocabulary,
  Matthews–Blakeslee, energy-balance framing — phenomenology present,
  all three requested framings absent.
- The defect-mode logical direction: only defect ⟹ states sourced;
  clean-gap converse needs own-knowledge flag.
- Minor: wedge fringes absent; Bragg-vocabulary placement nuance.

---

## 4. Liu–Bai–Baggioli–Zhang 2026 — spacetime-crystal melting (user-supplied, no framing)

"Three-stage melting of a macroscopic continuous spacetime crystal",
arXiv:2603.09649v1 (10 Mar 2026), **published: PNAS 123(27)
e2613063123 (2026)**, cond-mat.soft / cond-mat.stat-mech. Shanghai Jiao
Tong (incl. the Wilczek Quantum Center). Scanner verified against raw
HTML; the PNAS reference and the secondary category were BOTH missing
from the first-pass fetch summary and recovered only on raw check.

**What it is:** a table-top ACTIVE GRANULAR experiment — vibrated
macroscopic disks in a circular boundary self-organize into a coherent
rigid-body-rotating 2D triangular lattice persisting nearly a day. By
tuning packing fraction they drive it through melting and find a
**three-stage** process with an intermediate **HEXATIC** phase and
**multiple COEXISTENCE regions**. Headline (abstract, verbatim):
*"spatial and temporal crystalline orders melt separately through
distinct mechanisms: spatial order is destroyed by the proliferation of
topological defects, while temporal order is lost through the decay of
directional persistence … the spontaneous breaking of spatial and
temporal translational symmetries can be DECOUPLED."*

**Scanner's placement: no technical relevance to the prize object.**
Confirmed absent with explicit keyword checks — no Reed–Solomon, no
proximity gaps, no list decoding, no capacity/Johnson regimes (a); no
power sums, no vanishing character sums (b); no black holes/holography
(d); no complexity or proof-length content (e). On (c) the overlap is
VOCAB only: structure factors and correlation functions used
DESCRIPTIVELY to detect order, with no Patterson function, no phase
problem, no homometry, no inverse-problem uniqueness. Verdict recorded
as given: shallow vocabulary kinship, no content connection.

**Orchestrator addendum — the one placement the brief did not ask for
(my checklist's gap, not the scan's).** The five tracked areas I listed
omitted TRANSITION STRUCTURE, which is where this paper actually lands:

- **(i) IT VINDICATES A BANKED NEGATIVE.** The corpus refuted "time
  crystal" because our time-translation symmetry is UNBROKEN while our
  spatial structure is genuinely crystalline —
  `notes/time_crystal_direction.md`, do-not-retry. This paper
  demonstrates EXPERIMENTALLY that spatial and temporal ordering
  **decouple** and can be lost independently. So "spatially ordered,
  temporally unbroken" is a REAL, realizable corner of a measured phase
  diagram, not a degenerate impossibility. The banked verdict is
  upgraded in status: not merely "the frame does not apply" but "we sit
  in a physically populated sector." No new claim about `harith`.
- **(ii) A TESTABLE READING OF THE MEASURED BIMODALITY.** Multi-stage
  melting with **coexistence regions** is the textbook cause of a
  BIMODAL order-parameter histogram — two phases present at once. The
  builder's `#172` item 1 measured exactly a GRADED bimodality (clear at
  `k=3`, moderate at `k=4`, ambiguous at `k=5`). Coexistence predicts
  precisely that shape: bimodal INSIDE the coexistence window, unimodal
  outside. **Prediction to register: the `k` values showing bimodality
  should coincide with the transition band located by the `ε` sweep
  (`#163`), and should be unimodal on both sides of it.** Cheap to check
  against data already in `experiments/`.
- **(iii) The intermediate-phase question.** The hexatic phase is
  PARTIAL order (orientational retained, translational lost), i.e. 2D
  melting is two-step (KTHNY shape). Is there an analogue — a
  partially-crystalline stratum between crystal and gas? The banked
  candidate is the NEAR-FLIP family, which R84 measured to be TYPICAL.
  Adjudicate; do not assume.

**STANDING CAUTION for whoever picks this up.** R110 item 2 killed
`q`-as-regularity by showing it was R13's annealed criterion in a new
costume, and that was the ELEVENTH consecutive SPECTRAL triage. Every
physics-transition avatar so far (yield point, Nash–Kuiper, Wigner
melting, critical thickness) has collapsed to the same banked object.
Triage BEFORE identification; the prior that this is a fifth costume is
strong, and the only item above that can escape it is (ii), because it
makes a falsifiable prediction about data we already hold.
