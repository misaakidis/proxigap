# Conflicts as superposition + folds as layers — the two proposals, typed

Orchestrator note (2026-08-03, user: "consider that we accept
conflicts as superposition — what does this mean for the code crystal
and its physical phenomena? In parallel, can we see the folds as new
layers on top, as in crystallography?"). Both are EXTENSION proposals
in R124's sense (additions to the theory, not imports into the base
object), and they JOIN at the end (§7). Feeds R142. Not banked.

## 1. What "conflicts" are in-model

Three banked candidates, all instances of one shape — same probe
output, different structure:
- FIBRE MEMBERS: equal-syndrome configurations (the census's fibres;
  Λ = fibre size; R127's hole mouths).
- FOLD-CLASS MEMBERS: equal-fold-image configurations (size 2^B,
  R140).
- SPORADIC PAIRS: the homometric pairs — the harith-relevant special
  case of the first.
"Accepting conflicts as superposition" = treating such a class not as
classical alternatives (one real c + ignorance) but as a coherent
state Σᵢ αᵢ|cᵢ⟩ with relative phases.

## 2. The proposal, typed honestly

This is the move the corpus has REFUSED at the base level — and the
refusals are banked and stay true IN SCOPE: R122 (one universal
configuration + conditional descriptions), R135's sharpening (fibres
are not superpositions; the sourced dark-state mechanism needs one),
R48 (Born FORM without probabilistic content). The user's proposal
does not overturn these; it ADDS A LAYER, exactly as R124 added
dynamics: a Hilbert space ℋ = span{|c⟩} over configurations, with the
DESIGN LAW (the analogue of R124's "stationary measure = banked
statics"): **expectations of diagonal observables in the layer's
canonical states must reproduce the banked counting.** The base
theory is the diagonal of the extension.

## 3. What the quantum layer buys (the phenomena)

- **Fibres become DEGENERATE EIGENSPACES — the cleanest gain.** Every
  syndrome σ_r is diagonal in the configuration basis; a fibre is
  exactly a joint eigenspace, Λ its degeneracy. R127's "hole =
  degenerate fibre" naming becomes a literal Hilbert-space statement:
  the hole's interior states span the eigenspace; the hidden
  information is WHICH superposition (the relative phases) — the
  probe measures the eigenvalue and cannot see the phases even in
  principle. And **harith becomes a spectral statement: a degeneracy
  bound on the syndrome observable at the knife-edge** (the banked
  Λ_max ≤ 2^128 − 1 mouth count, R63, restated as non-degeneracy).
- **The dark-state dictionary COMPLETES.** R135's honest gap was that
  the sourced mechanism ("quantum interference in a coherent
  superposition") had no in-model superposition to run on. With the
  layer, it does — band-darkness within one configuration stays
  Fourier cancellation, but fibre-superpositions now support genuine
  between-configuration interference (coherent population trapping
  in the sourced sense).
- **Collapse = conditioning UPGRADES to collapse = projection.**
  R118's banked reading (conditioning) is the diagonal shadow of
  eigenspace projection; the layer makes the two literally agree on
  diagonal observables — a consistency check, not a new axiom.
- **Fermions:** superposition permits antisymmetrized combinations —
  the Slater/Vandermonde basis (R123) becomes a basis of ℋ rather
  than a coordinate system, and the truncated boson–fermion
  correspondence's injectivity (harith's lens form) becomes a
  no-null-vector statement.
- **Entanglement becomes definable:** a fibre superposition over the
  ring is generically entangled across any site bipartition — a NEW
  MEASURABLE (§6).

## 4. The sharp catch (theorem-shaped, the round's centerpiece)

**Every banked observable is diagonal in the configuration basis**
(functions of c: syndromes, weight, energy, all census statistics).
A superposition and the corresponding mixture differ ONLY in
off-diagonal matrix elements — visible ONLY to non-diagonal
operators, i.e. operators that MOVE configurations, i.e. DYNAMICS
(R124's layer: the fold semigroup and the added Glauber/ε-drives are
the model's only configuration-movers). Consequence to adjudicate:
**the superposition postulate is contentful only JOINTLY with the
dynamics layer; on the static base theory it is gauge** — the base
crystal is the fully DECOHERED (superselected) sector, and
"accepting conflicts as superposition" is precisely the decision to
add coherence that only added dynamics can reveal. This would give
the program's decoherence story its exact statement and keep all
banked negatives true in scope.

## 5. Folds as layers — crystallography's stacking, made exact

The layer decomposition already exists as a machine-checked theorem:
**FoldNetwork (#88): the depth-k sector = the v₂ ≥ k shells.** Read
as stacking: **layer j = the frequency shell {r : v₂(r) = j}**; the
configuration's spectrum is the direct sum of its layers (n/2 rows in
layer 0, n/4 in layer 1, …, geometrically thinning — a self-similar
stacking, polytype-like, not ABAB); **each fold step PEELS exactly one
layer** (B7/R140: fold keeps even rows = removes layer 0 and
relabels). Consequences:
- **The binding constraint is THE SURFACE LAYER.** R15.3 lives on odd
  rows = layer 0 = the first layer peeled. R140's obstruction in
  stacking language: fold-only verification sees only the buried
  bulk; the binding information is epitaxial surface content —
  resonating with R113's banked epitaxy/critical-thickness reading
  and the capacity-saturation holography (the surface carries half
  the spectrum: n/2 of n rows).
- **The 13 dyadic rows = one marker row per accessible layer** (r =
  2^l, l = 0..12 = log₂ q): the banked 4096→13 reduction (#70/#71)
  says the stack is rigid iff its 13 LAYER MARKERS are — the one
  missing lemma is a statement about one row per layer.
- **Growth = unfolding.** The adjoint direction adds a layer with
  n/2 bits of FREE surface data per step — R89's reals-as-boundary-
  data and R139's flexible side (at v = ∞, unlimited growth) are the
  same statement read upward. Crystal growth is the tower ascended;
  a stacking fault is a layer-localized syndrome defect.

## 6. New measurables (builder-ready, registered)

- ENTANGLEMENT ENTROPY: uniform fibre superposition at small n
  (8/16/32); Schmidt spectrum across half-ring cuts; does it track
  log Λ, and is there an area/volume-law signature to compare with
  the banked capacity-saturation holography?
- INTERFERENCE CROSS-TERMS: the Patterson of a two-member fibre
  superposition vs the mixture — exhibit the off-diagonal fringes
  that §4 says only dynamics can make observable, and check they
  vanish under the diagonal design law.
- LAYER TOMOGRAPHY: per-layer energy/weight profiles of census
  configurations (the v₂(r)-shell decomposition of |ĉ|²) — the
  stacking picture's basic observable; R107's half-range strain
  refined per layer.

## 7. The join: the two proposals complete the thin-film story

R113 banked the band as interference fringe and the AR-coating/
σ-parity import (earned). With folds-as-layers, the film's LAYERS are
the fold levels; with conflicts-as-superposition, the INTERFERENCE
between reflections from layer interfaces is native rather than
analogical. Band-darkness = a perfectly anti-reflective stack: each
layer's reflection cancelled by coherent combination. The two
proposals together turn the corpus's best optical analogy into a
candidate mechanism — that is their joint content, and the reason to
adjudicate them in one round.

## For R142 (the adjudication round)

(a) Type both proposals as extensions with design laws (R124
template); verify the banked negatives (R122/R135/R48) are scoped,
not contradicted. (b) Adjudicate §4's joint-contentfulness claim —
the round's theorem candidate: superposition is gauge on the static
base, contentful with dynamics; base = decohered sector. (c) Bank the
layer reading of FoldNetwork (#88) if it is truly a renaming (layer j
= v₂-shell j; fold = peel; 13 dyadic rows = layer markers; binding
constraint = surface layer) — the bar is whether it composes banked
facts with zero new assumptions. (d) Register the three measurables
(§6) for the builder AFTER its current batch (do not interrupt #139).
(e) Fences: no claim that QM is derived; the amplitude design law
(which αᵢ) is OPEN — flag, don't fill; "layers" are frequency shells,
not spatial stacking — say so wherever used; nothing here feeds
BIT-GAIN.
