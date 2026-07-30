# Zariski topology / residue field — literature scan

Scanner report (feeds R91, task #147, closing installment, 2026-07-30),
transcribed by the orchestrator. Sources: two Wikipedia pages (live
HTML), targeted extraction. Not banked — a note for R91 to adjudicate.
VOCAB/CONTENT flags are the scanner's, unadjudicated.

## 1. Zariski topology

- (a) Both definitions sourced: classical (closed sets = algebraic
  subsets; V(S) = common zeros) and Spec ("the set of the prime ideals
  of A ... closed sets are the sets V(I) = {p ⊇ I}").
- (b) GENERIC POINT — FOUND on the third attempt (double-miss on
  AG + commutative-algebra pages now closed): "Generic points, which
  are the points with maximal closure, that is the minimal prime
  ideals," and "non-closed generic point (i.e., whose closure is the
  whole space) corresponding to the zero ideal."
- (c) Properties: varieties are T1 ("points are closed") but for Spec
  "points are no longer necessarily closed; by expanding the
  definition, Grothendieck introduced generic points" (T1-failure tied
  directly to the generic-point construction). Quasi-compactness via
  Noetherian topological spaces. Coarser than the usual topology
  over ℂ.
- (d) Irreducible-closed ↔ prime-ideal formal correspondence: NOT
  stated as a single quotable sentence — sourcing gap (standard fact;
  lives on "Spectrum of a ring"/"Irreducible component").
- (e) "Generization"/"specialization" AS WORDS: absent (concept fully
  present via (b); the terms need the "Generic point" page). Treat the
  concept as sourced, the words as not-yet-sourced.

## 2. Residue field

- (a) Definition (exact): "Suppose that R is a commutative local ring,
  with maximal ideal m. Then the residue field is the quotient ring
  R/m."
- (b) The arithmetic example ℤ_(p)/pℤ_(p) ≅ F_p: NOT on the page
  (sourcing gap; derivable by applying (a) to R = ℤ_(p), m = pℤ_(p)).
  The page's worked example is geometric: at a closed point of the
  affine line, k[t]_{(t−a)}/(t−a) ≅ k.
- (c) GENERIC POINT'S RESIDUE FIELD = FUNCTION FIELD — FOUND, the
  round's high-value target: "k[t]_{(0)} ≅ k(t), the function field
  over k in one variable" (the generic point "having transcendence
  degree 1 over k"). Same worked example gives the side-by-side:
  closed point ↦ residue field k (instances/primes live here), generic
  point ↦ residue field k(t) (rational-function identities/theory
  lives here). Scanner: strongest CONTENT hit of the whole three-round
  R91 batch — a single sourced example realizing the
  theory-vs-instance split.
- (d) Field-of-definition mechanism (exact): "A morphism
  Spec(K) → X, K some field, is equivalent to giving a point x ∈ X and
  an extension K/k(x)." Points + residue-field extensions = how a
  scheme carries arithmetic data.

## Scanner's flags (unadjudicated)

- Strongest CONTENT of the batch: 2(c) — closed-point k vs
  generic-point k(t) from ONE worked example = generic-vs-special =
  theory-vs-instance, primary-sourced.
- Still-open sourcing gaps (standard facts, derivable, not quoted):
  ℤ_(p)/F_p arithmetic example; irreducible-closed ↔ prime formal
  correspondence; the words generization/specialization.
- For R91 item 7: the crystal lives over the generic point (residue
  field = function field, prime-free identities); each prime p is a
  closed-point specialization (residue field F_p, occupancy); harith
  quantifies over closed points with an ARITHMETIC cutoff (p < 2^256)
  that is NOT Zariski-natural (bounds on closed points are invisible
  to the topology) — the kill-risk AND possibly the interesting part.
