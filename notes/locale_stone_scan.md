# Pointless topology / Stone duality — literature scan

Scanner report (feeds R95, task #154, 2026-07-30), transcribed by the
orchestrator. Sources: two Wikipedia pages (live HTML). Not banked —
for R95 to adjudicate. VOCAB/CONTENT flags are the scanner's,
unadjudicated. (User supplied the sobriety/spatiality passage verbatim
in-session; not re-extracted.)

## 1. Pointless topology — uniformly strong yield

- (a) Frame (exact): complete lattice with b ∧ (⋁ aᵢ) = ⋁ (b ∧ aᵢ).
  Locale (exact): "The opposite category of the category of frames";
  a locale X considered as a frame is written O(X).
- (b) Ω functor sourced ("every topological space T gives rise to a
  frame Ω(T) … a functor Ω from … topological spaces … to … locales");
  the pt half of Ω ⊣ pt NOT directly quotable this pass (implied, not
  spelled out) — partial gap.
- (c) Sober ↔ spatial (exact, one-sided phrasing): "If we restrict
  this functor to the full subcategory of sober spaces, we obtain a
  full embedding of the category of sober spaces … into the category
  of locales." (Full embedding stated; "spatial locales" as the exact
  image is the standard completion — phrasing difference flagged, not
  asserted away.)
- (d) POINTLESS LOCALE EXAMPLE (exact): "the locale of surjective
  functions ℕ → ℝ" — nontrivial as a lattice, provably without points
  because no such surjection exists. A locale that is pure
  lattice-truth with zero point-truth.
- (e) CHOICE-FREE (exact): "Some important facts of classical topology
  depending on choice principles become choice-free (that is,
  constructive)" — examples: products of compact locales compact
  constructively (localic Tychonoff without AC); completions of
  uniform locales constructive.

## 2. Stone duality — thin; three central absences

- (a) Stone's representation theorem NAMED via the categorical route
  ("restricting … to coherent spaces that are Hausdorff … Stone
  spaces … on the side of DLat01 … Boolean algebras. Thus one obtains
  Stone's representation theorem") — but the ULTRAFILTER/CLOPEN
  mechanics are ABSENT from the page. Significant gap.
- (b) THE GENERALIZATION LADDER (genuine CONTENT find, table-level):
  Sob (sober spaces) ↔ SLoc (spatial locales)  [most general]
  CohSp (coherent/spectral spaces) ↔ CohLoc    [intermediate]
  Stone (Hausdorff coherent) ↔ Bool            [most restrictive]
  with DLat01 ↔ CohSp as Stone's representation for distributive
  lattices; Priestley noted. Sober/spatial sits at the TOP of the
  ladder.
- (c) Spec / Hochster's theorem: ABSENT (no commutative rings on the
  page at all). Needs "Spectral space" page or Hochster 1969.
- (d) Profinite / Cantor / ℤ_p: ABSENT. The place-2-Stone thesis's
  citation must come from elsewhere ("Profinite group", "Cantor set",
  or textbook).
- (e) Syntax-semantics/Lindenbaum framing: ABSENT (page purely
  categorical).

## 3. Follow-up: Stone representation / spectral spaces / profinite

- STONE MECHANICS CLOSED (all verbatim): "The points in S(B) are the
  ultrafilters on B, or equivalently the homomorphisms from B to the
  two-element Boolean algebra"; topology from the clopen basis
  {x ∈ S(B) | b ∈ x}; "The isomorphism sends an element b ∈ B to the
  set of all ultrafilters that contain b"; contravariant equivalence
  BA ↔ Stone spaces.
- SPECTRAL SPACES: definition IS Hochster's characterization
  ("homeomorphic to the spectrum of a commutative ring"; equivalent
  four-condition form: compact; compact opens a basis; closed under
  finite intersection; sober with unique generic points). Attribution
  only partial on the page (1967 thesis mentioned in passing) — cite
  the definitional equivalence, not a named "Theorem (Hochster)".
  Bounded-distributive-lattice spectrum + Priestley equivalents
  sourced.
- THE PLACE-2 BRIDGE, EXPLICIT (key close): "A profinite group is a
  Hausdorff, compact and totally disconnected topological group: that
  is, a topological group that is also a Stone space." And ℤ_p: "The
  group of p-adic integers ℤ_p under addition is profinite (in fact
  procyclic) … inverse limit of the finite groups ℤ/p^nℤ", with "the
  topology … the same as the topology arising from the p-adic
  valuation." So ℤ₂'s ball tree is a Stone space in the exact,
  primary-sourced sense — the place-2-Stone-duality thesis has its
  citation chain complete: ℤ₂ profinite [sourced] = Stone space
  [sourced] = clopen-algebra dual [Stone mechanics, sourced].
- Still unsourced after four fetches (standard facts, derivable):
  Cantor set = Stone space of the free/countable-atomless BA; an
  explicit Spec ℤ worked example.

## Scanner's flags (unadjudicated)

- Page 1 alone likely supplies everything the harith-as-spatiality
  thesis needs (definitions, embedding, the pointless example, the
  choice-free examples).
- Page 2's three absences (ultrafilter mechanics; Hochster/Spec;
  profinite/ℤ₂) are exactly what the place-2 thesis most needs —
  follow-up fetch dispatched ("Stone's representation theorem",
  "Spectral space", "Profinite group" targeted).
- The pointless example (d) is a sharp datum for R95 item 2: locales
  can be NONTRIVIAL with NO points — lattice-truth genuinely exceeds
  point-truth in general, so "enough points" is a real hypothesis,
  not a formality.
