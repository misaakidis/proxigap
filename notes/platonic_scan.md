# Platonic solid / angular defect — scan

Scanner report (feeds R133, task #196, 2026-07-31), transcribed by the
orchestrator. Two Wikipedia pages, fetched live; a third (regular
tilings) follows as an addendum. Not banked — for R133.

## 1. Platonic solid

- (a) Classification exact (the five, with face counts). BOTH proof
  routes sourced: geometric/angle-sum ("A vertex needs at least 3
  faces, and an angle defect. A 0° angle defect will fill the
  Euclidean plane with a regular tiling" — then the 3/4/5-triangles,
  3-squares, 3-pentagons enumeration) and topological/Euler
  (1/p + 1/q > 1/2, exactly five solutions).
- (b) Euler's formula exact: V − E + F = 2.
- (c) DUALITY exact, all three: tetrahedron self-dual; cube↔octahedron;
  dodecahedron↔icosahedron.
- (d) SYMMETRY GROUPS exact: rotation orders 12, 24, 60; full 24, 48,
  120; "only three symmetry groups … rather than five, since the
  symmetry group of any polyhedron coincides with that of its dual."
  GAP: the finite-subgroups-of-SO(3) classification statement (cyclic
  + dihedral + these three) NOT confirmed on this page —
  own-knowledge-with-flag for the ADE item.
- (e) VOLUMES/areas: general parametrized forms only
  (A = (a²/4)·F·p·cot(π/p); V = (1/3)·r·A; R, r via tan/cot of π/p,
  π/q, θ/2) plus decimals — the explicit √2/φ closed forms NOT
  captured (real shortfall for the trichotomy test; note cot(π/5)
  already lives in ℚ(φ, √(3−φ))-land, so the general forms carry the
  algebraic nature implicitly — R133 may close the gap by evaluation
  rather than re-fetch).
- (f) Schläfli symbols exact; regularity condition 1/p + 1/q > 1/2
  (spherical), WITH THE EQUALITY CASE SOURCED AS A BONUS:
  "1/p + 1/q = 1/2 characterizing the Euclidean-plane-tiling boundary
  case" — the trichotomy boundary, on the page.
- (g) TIMAEUS SOURCED (resolving the chat answer's own-knowledge
  flag): "Earth was associated with the cube, air with the
  octahedron, water with the icosahedron, and fire with the
  tetrahedron. Of the fifth Platonic solid, the dodecahedron, Plato
  obscurely remarked, '…the god used [it] for arranging the
  constellations on the whole heaven.'" BONUS nuance: Aristotle's
  aether was NOT matched by him to the dodecahedron ("he had no
  interest in matching it with Plato's fifth solid") — corrects the
  popular dodecahedron=aether conflation.

## 2. Angular defect

- (a) Definition exact: defect = 2π − (sum of angles at the vertex).
- (b) DESCARTES' THEOREM exact with attribution: total defect = 4π
  (720°) for polyhedra homeomorphic to a sphere — convexity NOT
  required, sphere topology is.
- (c) GAUSS–BONNET GENERALIZATION named on the page: "the number of
  circles in the total defect equals the Euler characteristic … a
  special case of the Gauss–Bonnet theorem" — total defect = 2π·χ.
- (d) Per-vertex defect table complete and exact: tetrahedron π,
  octahedron 2π/3, cube π/2, icosahedron π/3, dodecahedron π/5 —
  each × vertex count = 4π.
- (e) Negative defect sourced: angle sum > 2π ⟹ negative defect ⟹
  "the vertex resembles a saddle point (negative curvature)" — the
  hyperbolic third case, on the page.

## Scanner's flags

- Strongest CONTENT: Descartes + the named Gauss–Bonnet
  generalization + the complete per-vertex table; the Timaeus passage
  (sourcing closed); the equality case 1/p + 1/q = 1/2 as the tiling
  boundary (the trichotomy's critical line, sourced on the solids
  page itself).
- Gaps: explicit √2/φ volume forms (close by evaluation); the SO(3)
  classification statement (own-knowledge flag for ADE).
- Historical nuance to carry: Aristotle/aether ≠ Plato/dodecahedron.

## Orchestrator note for R133

Item (1a)'s sourced proof route means the classification IS the
angle-defect argument — so pre-registered items 1 (Descartes as
totals instance) and 4 (ontology-from-classification) are the same
theorem seen twice; count once, as the extension brief anticipated.
The defect-sign trichotomy now has all three cases sourced (positive
= solids, zero = tilings boundary sourced at 1/p + 1/q = 1/2,
negative = saddle/hyperbolic) — the R81 composition item has its
full sourced substrate.
