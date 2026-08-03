# Angular and topological transfers — beyond the radial

Orchestrator note (2026-08-03, user: "besides the radial, what do the
angular and topological math transfer to — crystal or other sciences,
beyond what's already banked"). Discipline: precondition-test each
transfer, mark EARNED vs DECORATIVE, name absences, cite banked
anchors, no overfit. Not banked; candidate-round flags at the end.

## The organizing insight (the frame the question exposes)

A point x ∈ ℤ/n splits two ways, and they are DIFFERENT decompositions:
- **RADIAL = the additive/valuation structure** — v₂(x), which shell,
  the 2-adic tree, the droplets. This is the corpus's heavily-banked
  face (R43/R70/R76/R116, the whole ultrametric spine).
- **ANGULAR = the multiplicative structure** — write x = 2^v·u with u
  a unit; u is the "direction." The unit group (ℤ/2^v)* acts by
  rotation. Partly banked (AGL, R106; rotation number,
  AngularMomentum.lean) but underdeveloped.

The deeper claim the question forces into the open: **radial and
angular are the 2-adic and archimedean PLACES of the same domain.**
Ultrametrically the object is a TREE (all radial — the units are
"invisible," every ball is a shell). Archimedeanly, rendered on the
circle, the crystal is μ_n ⊂ unit circle — every point has radius 1,
so the ONLY coordinate is the angle 2πk/n. **The radial face is the
tree; the angular face is the circle; they are the finite and
infinite places, banked as the substrate/rendering split (R89) and
the adelic structure (R44/R45).** So "what does angular transfer to"
has a one-line answer: angular is the archimedean place, and its
natural sciences are the WAVE sciences (phase lives there), whereas
radial's are the HIERARCHY sciences (trees, clustering, p-adic).

## ANGULAR transfers — the multiplicative / point-group reading

**1. Crystallography: angular = the POINT GROUP (EARNED).** A real
crystal's symmetry factors as translations ⋊ point group (space
group). Our covariance group AGL(1,ℤ/n) = {x↦ax+b} factors identically:
the additive part {b} = translations (radial/lattice), the
multiplicative part {a} ∈ (ℤ/n)* = the POINT GROUP (angular/
rotational). So the banked "raw block-shape is generator-dependent"
gauge lesson (R102, the covariance audit P6) is precisely a
point-group-vs-lattice statement: physical observables are
point-group invariants. New framing of banked content; precondition
passes (the multiplicative action exists in-model).

**2. Liquid crystals: angular defects = DISCLINATIONS (EARNED, and
the best new item).** Condensed matter splits order two ways:
POSITIONAL order (radial — where sites are) and ORIENTATIONAL order
(angular — which way they point). This answers the user's earlier
"can we see the defects?" at a deeper level than the antipodal-break
count did:
- A broken antipodal pair displaces the dimer covering — a
  DISLOCATION (positional/radial defect).
- A twist in the multiplicative/unit direction — a DISCLINATION
  (orientational/angular defect), the liquid-crystal disclination.
The crystal's energy Q = (n/2)·B (R140-corrected) counts the
POSITIONAL defects only; the multiplicative-twist defects are a
SEPARATE, currently-unpriced sector. Candidate content: is there an
angular energy — a "Frank elastic constant" — pricing unit-direction
distortion, distinct from Q? Precondition passes (the unit group
acts); the pricing is open. This is a genuine forward question.

**3. Berry / geometric phase: angular holonomy (EARNED-adjacent).**
Transporting a state around a loop accrues an angular holonomy; the
2π-vs-4π distinction is exactly R123's double cover (spinor sector).
So the banked spinor material IS a Berry-phase statement: the
angular holonomy of the ℤ/2 double cover is the geometric phase, and
"chirality UNDEFINED" (R123's fence, quoted whole) is the statement
that the FULL geometric phase — needing an orientation — does not
exist here, only its ℤ/2 shadow. Sharpens the fence; no new claim.

## ANGULAR transfers — the phase reading

**4. The phase problem, sharpened: radial measured, angular lost
(EARNED).** In the Fourier/diffraction data ĉ(r) = |ĉ(r)|·e^{iθ(r)},
the RADIAL part |ĉ(r)| is the measured intensity (the Patterson/
autocorrelation, freshly primary-sourced, ae67cea) and the ANGULAR
part θ(r) is the LOST phase. Crystallography's phase problem is
literally "recover the angular data from the radial data." harith, in
this reading: **at the knife-edge, is the angular (phase) data
determined by the radial (magnitude) data up to symmetry?** — a
one-line restatement of the homometry question (R98/R99), now with
radial/angular naming. Extends the molecular note (cc1a6fe) precisely.

**5. Signal processing: analytic signal / phase unwrapping
(DECORATIVE).** Instantaneous phase, Hilbert transform, unwrapping —
these are the wave-science tools for the angular coordinate. Flag
only; no banked hook sharper than row 4.

## TOPOLOGICAL transfers

**6. Defect topology is VACUOUS → defects are ARITHMETIC, not
topological (EARNED — a named-absence result with content).** The
standard classification (Mermin's homotopy theory of defects): π₀
classifies domain walls, π₁ line defects (disclinations/vortices), π₂
point defects (monopoles/skyrmions). The corpus banked
HOMOTOPY.FORGETS.CARDINALITY — every homotopy invariant is trivial on
the totally-disconnected domain. Consequence stated plainly: **the
crystal has NO topologically protected defects; its defects are
counted (B, priced by Q) not homotopy-classified.** This is why the
energy is arithmetic and why there is no "topological order" sector —
a named absence doing real work, and it explains in one line why the
disclination pricing (row 2) must be arithmetic if it exists at all.
Composes the banked homotopy triviality with R140's energy.

**7. Persistent homology / TDA: the tree IS a barcode (EARNED,
cross-science).** The 2-adic ultrametric is a dendrogram, and a
dendrogram is exactly the 0-dimensional persistent homology of a
filtered space (single-linkage clustering ≡ ultrametric — a standard
TDA theorem). So the droplet hierarchy = the 0-dim persistence
barcode of the 2-adic filtration; the shells are the death-times.
Transfer: the crystal's radial structure is a TOPOLOGICAL DATA
ANALYSIS object, and TDA's stability theorems apply to it. The
forward question: is there any HIGHER (H₁, H₂) persistence, or is the
barcode purely 0-dimensional (which would be another way the topology
is degenerate)? Own-knowledge on the TDA theorem; precondition passes
(the filtration is the shell structure).

**8. Fiber-bundle structure: base radial, fiber angular
(EARNED-adjacent).** Each shell (fixed v₂) carries a free action of
the unit group — the shell is a torsor/fiber, the tree is the base.
The double cover (R104) is then a ℤ/2-bundle over the domain, and its
(would-be) obstruction class lives in H¹(·,ℤ/2) — which is TRIVIAL by
row 6. So the bundle is globally trivial: another restatement of "no
protected sector." Consistent with, and explained by, the homotopy
triviality.

## Named absences (equal-weight rows)

- **No orientation ⟹ no full geometric phase, no chirality** (row 3;
  R91 no-angles, R123 fence).
- **No protected topology** (row 6): no topological order, no
  anyons-by-homotopy, no skyrmion sector. The program's "physics is
  mostly honest absences" thesis (the inventory note) gains its
  topological entry here.
- **No higher persistence (candidate absence, row 7)**: to be
  measured.

## Candidate rounds (registered, not dispatched)

- **DISCLINATION PRICING (row 2)** — the sharpest forward item: define
  the multiplicative-twist defect, test whether it carries an energy
  distinct from Q, and if so whether it is a second TOTAL or a genuine
  new observable. Composes the unit-group action + R140's energy +
  row 6's arithmetic-defect verdict. One reasoner round; a small
  builder computation could exhibit a twist defect at n=8/16 first.
- **THE PERSISTENCE BARCODE (row 7)** — a builder measurable: compute
  the persistent homology of the shell filtration on real
  configurations; is it purely H₀? Cheap, cross-checks row 6/8.
- **THE RADIAL/ANGULAR = 2-ADIC/ARCHIMEDEAN framing** — a one-round
  adjudication for banking the organizing insight (it composes R44/
  R45/R89 and would give the substrate/rendering split its cleanest
  statement); the bar is CONTENT, and the point-group + phase-problem
  renamings are the content.

## Fences

Point-group/space-group and disclination/dislocation are ANALOGIES
earning their keep by precondition-passing, not identities — the
crystal has no metric or angles (R91), so "orientation" means the
multiplicative unit direction, NOT a spatial angle; say so wherever
row 2/3 is used. TDA's single-linkage theorem and Mermin's
classification are own-knowledge until a scan is wanted. No sacred
geometry; the disclination pricing is a QUESTION until measured. None
of this feeds BIT-GAIN — all applications/interpretation track.
