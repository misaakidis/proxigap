# Lattice fermions / doubling / Dirac–Kähler / anomalies / AdS boundary — scan

Scanner report (feeds R105, task #168, 2026-07-30), transcribed by the
orchestrator. Six sources (five Wikipedia + adscft.org course notes,
the latter explicitly lower-authority). Not banked — for R105.

## 1. Lattice QCD page: DEAD END on this topic

One passing clause ("defined at lattice sites (which leads to fermion
doubling)"); no N-N, no resolutions, no doubler locations, no lattice
anomaly. All substance is on the dedicated page (item 2).

## 2. Fermion doubling — the payoff page

- (a) 2^d species (exact): naive discretization ⟹ "2^d identical
  fermion species, referred to as different tastes."
- (b) DOUBLER LOCATION (exact): the extra poles sit at momenta shifted
  by π per component ("fifteen additional poles … + π_A^μ"); "a
  fermion with momentum near the center of the Brillouin zone is
  mapped to one of its corners." Doublers at zone corners = momentum
  π = our antipode/mode n/2 — the framing confirmed.
- (c) NIELSEN–NINOMIYA (exact): "Any even dimensional local,
  hermitian, translationally invariant, bilinear fermionic theory
  always has the same number of left-handed and right-handed Weyl
  fermions, generating the additional fermions when they are lacking."
  CONSEQUENCE (exact, the round's sharpest import): "The chiral
  anomaly cannot be simulated with chirally invariant theories as it
  trivially vanishes." I.e. a chirally-symmetric lattice theory is
  anomaly-free by construction — something must carry the anomaly, so
  doublers or explicit breaking are the only options.
- (d) Resolutions (exact one-liners): Wilson "explicitly violates
  chiral symmetry"; staggered "violates translational invariance,
  reduces number of doublers"; overlap/G-W: modified chirality.
- (e) NUANCE CORRECTION to the brief: the page does NOT say doublers
  'correct' the anomaly — doubling and anomaly-freeness are two faces
  of ONE obstruction (both/neither), not an active-cancellation story.

## 3. Dirac–Kähler

- (a) (d − δ + m)Φ = 0 on forms; Clifford structure via
  dx_μ ∨ dx_ν = dx_μ ∧ dx_ν + δ_μν.
- (b) EXACT IDENTIFICATION (strong hit): "The resulting discretized
  Dirac–Kähler fermion Φ(C) is equivalent to the staggered fermion
  found in lattice field theory"; the continuum D-K fermion is the
  formal continuum limit of staggered fermions. 4D: ≡ four copies of
  the Dirac equation (2^d components).
- (c) IMPORTANT NEGATIVE: the spin-structure-free claim is NOT on the
  page — plausible and probably true in the broader literature
  (forms need no spin structure), but NOT SOURCED here. Do not cite
  this page for it.
- (d) Lattice form (exact): (Δ̂ − ∇̂ + m)Φ(C) = 0 on a simplicial
  complex (discrete exterior calculus).

## 4. Chiral anomaly

- ABJ (exact): classical axial symmetry "violated by quantum
  corrections"; "cannot be regularized in such a way as to preserve
  the axial symmetry"; Steinberger/triangle diagram.
- Index theorem: PARTIAL — Fujikawa's derivation "using the
  Atiyah–Singer index theorem"; proportional to instanton number; the
  sharp "anomaly = index density" equation is NOT verbatim on the
  page. Cite carefully.
- 't Hooft matching: absent. Lattice statements: absent (a genuine
  hole across both relevant pages).

## 5. Conformal anomaly

Quantum breaking of classical conformal symmetry; stress-tensor trace
develops a quantum expectation value; tied to RG running ("the
generation of mass by quantum mechanics"). "Central charge" as a
phrase not verified verbatim — mechanism confirmed, terminology gloss.

## 6. AdS conformal boundary (COURSE NOTES — lower authority)

Conformal compactification via defining function Ω; boundary at Ω=0;
"the boundary metric is not unique; only its conformal class is
intrinsic"; the CFT "resides on the boundary conformal structure —
the equivalence class of metrics under Weyl transformation"; boundary
at infinite proper distance; g₍₀₎ sources the boundary stress tensor.
Standard textbook content; cite with the course-notes caveat.

## Scanner's flags

- Strongest CONTENT: N-N + the anomaly-trivially-vanishes consequence
  (the 'chirality forces the partner sector' mechanism); doublers at
  momentum π exact; D-K = staggered exact.
- Prominent negative: D-K spin-structure-freedom NOT sourced here.
- Genuine two-page hole: lattice reproduction of the chiral anomaly.
- Nuance: doubling/anomaly are one obstruction's two faces, not a
  cancellation mechanism.
