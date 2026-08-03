# Quantum tomography + Petz recovery map — scan

Scanner report (feeds R144, 2026-08-03), transcribed by the
orchestrator from the scanner's text delivery (read-only scanner
role). Two Wikipedia pages, both fetched live. Not banked.

## 1. Quantum tomography

- (a) Definition exact: "the process by which a quantum state is
  reconstructed using measurements on an ensemble of identical
  quantum states." Informational completeness exact: "the measured
  operators must form an operator basis on the Hilbert space of the
  system, providing all the information about the state. Such a set
  of observations is sometimes called a quorum." VOCABULARY FLAG: the
  page's named term for an informationally complete set is "QUORUM"
  — use it precisely.
- (b) Reconstruction methods exact: linear inversion ("inverting this
  system using the observed relative frequencies"); maximum
  likelihood ("restricting the domain of density matrices to the
  proper space, and searching for the density matrix which maximizes
  the likelihood").
- (c) COMPRESSED-SENSING TOMOGRAPHY: CONFIRMED PRESENT, exact:
  "The concept of matrix completion and compressed sensing have been
  applied to reconstruct density matrices from an incomplete set of
  measurements," with the prior mechanism spelled out ("if the
  density matrix is a pure state, or a combination of just a few
  pure states, then the density matrix has fewer degrees of freedom")
  — §"Methods for incomplete data." Sources the note's contact 2
  (f49a391) directly.
- (d) Shadow tomography / classical shadows: CONFIRMED ABSENT from
  this page (dedicated pages not attempted).
- (e) Process tomography one-liner: QPT "deals with identifying an
  unknown quantum dynamical process."

## 2. Petz recovery map

- (a) DEFINITION, exact symbolic form:
  P_{σ,E}(ρ) = σ^{1/2} E†( E(σ)^{−1/2} ρ E(σ)^{−1/2} ) σ^{1/2},
  E† the Hilbert–Schmidt adjoint — the σ-weighted-adjoint form.
- (b) RECOVERABILITY — WEAKER THAN EXPECTED, precisely located gap:
  the page states only the single-state identity P_{σ,E}(E(σ)) = σ
  (definitionally guaranteed). It does NOT state the general
  DPI-saturation theorem (exact/near recovery of arbitrary ρ iff the
  data-processing gap vanishes/is small). DO NOT conflate the two
  downstream: the trivial identity is sourced; the full
  recoverability theorem is NOT sourced here.
- (c) CLASSICAL/BAYESIAN REDUCTION: CONFIRMED ABSENT — "no statement
  whatsoever regarding how the Petz recovery map reduces to Bayesian
  inversion or classical Bayesian retrodiction for classical
  channels." Adjacent naming-level gesture present: the introduction
  calls it "a quantum analog of Bayes' theorem" — motivation only,
  not a formal reduction. Per the R144 brief: the reasoner DERIVES
  the classical reduction in-model rather than citing.

## Flags

- Strongest sourced: CS-tomography statement (1c); the exact Petz
  formula (2a); the "quorum" term (1a).
- Gaps carried: shadow tomography absent (dedicated page unfetched);
  the general Petz recoverability/DPI theorem NOT on the page — a
  load-bearing gap, the R144 theorem work must be self-contained
  in-model or cite primary literature, not Wikipedia; classical
  reduction absent as anticipated (derive in-model).
- Precisions: "quorum" naming; trivial-identity vs full-theorem
  distinction (2b).
