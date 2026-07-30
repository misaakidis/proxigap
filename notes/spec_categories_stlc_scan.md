# Spec / category theory / STLC normalization — literature scan

Scanner report (feeds R92, task #148, 2026-07-30), transcribed by the
orchestrator. Sources: five Wikipedia pages (live HTML), targeted.
Not banked — a note for R92 to adjudicate. VOCAB/CONTENT flags are the
scanner's, unadjudicated.

## 1. Spectrum of a ring

- (a) Irreducible-closed ↔ prime correspondence: STILL no clean formal
  sentence ("the prime ideals of R correspond to the irreducible
  subvarieties of A" appears in the classical MOTIVATION, not as a
  Spec(R) statement). Now triangulated across FOUR fetches: present in
  spirit everywhere, never in one canonical quotable sentence. R92:
  treat as well-supported-but-derive-it, stop chasing pages.
- (b) "Spec(ℤ) consists of the points (0) and (p) for prime numbers p"
  — exact. Residue fields (F_p at (p), ℚ at (0)): absent here AND on
  the residue-field page — two misses; derive from the sourced general
  definition (R/m applied to ℤ_(p)).
- (c) "Spec is a contravariant functor from the category of commutative
  rings to that of affine schemes." — exact.

## 2. Initial and terminal objects

- Definitions exact (unique morphism from I / to T).
- STRONG HIT, both examples confirmed: "In Ring … the ring of integers
  ℤ is an initial object." AND "In the category of schemes, Spec(ℤ),
  the prime spectrum of the ring of integers, is a terminal object."
- Zero object = both initial and terminal; pointed category.

## 3. Comma category

- Definition exact (objects (A,B,h: S(A)→T(B))).
- Slice (A ↓ A*) / coslice (B* ↓ B) both sourced.
- PAYOFF confirmed: "The notion of a universal morphism … can be
  expressed in terms of a comma category … the limiting cone is a
  terminal object." (+ worked coproduct example: initial object of
  (s ↓ T) = canonical injection into the free group.)

## 4. Cartesian closed category

- Definition: terminal object + products + exponentials (exact).
- "their internal language is the simply typed lambda calculus" (lead).
- "The Curry–Howard–Lambek correspondence provides a deep isomorphism
  between intuitionistic logic, simply-typed lambda calculus and
  Cartesian closed categories." — exact, three-way named.

## 5. Simply typed lambda calculus — the normalization cluster

- (a) "Tait showed in 1967 that β-reduction is strongly normalizing."
- (b) "As a corollary βη-equivalence is decidable."
- (c) THE R39.5-PRECEDENT PASSAGE (continuous, with refs): "Statman
  showed in 1979 that the normalisation problem is non-elementary …
  The problem is known to be in the set E⁴ of the Grzegorczyk
  hierarchy, and more precisely, it is complete in the complexity
  class called TOWER." — clean CONTENT hit.
- (d) NbE: "A purely semantic normalisation proof (see normalisation by
  evaluation) was given by Berger and Schwichtenberg in 1991." — bare
  pointer, correctly attributed; MECHANISM not on the page (dedicated
  NbE article exists, not fetched). Cite existence/attribution only.
- (e) ATTRIBUTION CAUTION: the page describes logical relations as
  PLOTKIN's (1973, "to characterize the elements of a model that are
  definable by lambda terms") — Tait's own reducibility method is
  cited (via (a)) but NOT described. R92 must not attribute Plotkin's
  described technique to Tait; the Tait-method description needs
  another source (Tait 1967 itself / "Reducibility candidates").
- (f) Lambek, precise form (§Categorical Semantics): "The simply typed
  lambda calculus enriched with product types, pairing and projection
  operators (with βη-equivalence) is the internal language of
  Cartesian closed categories (CCCs), as was first observed by Joachim
  Lambek." — the technically careful version (products + βη needed).

## Scanner's flags (unadjudicated)

- Strongest CONTENT: ℤ initial / Spec ℤ terminal (both quoted);
  universal properties = initial/terminal in comma categories; the
  Statman/E⁴/TOWER passage.
- Thin-but-attributed: NbE (existence only, no mechanism).
- Persistent gaps (derive, stop chasing): irreducible↔prime formal
  sentence (4 fetches); F_p/ℚ residue fields of Spec ℤ (2 fetches).
- Attribution caution: logical-relations-as-described = Plotkin;
  Tait's method uncited-in-detail on the page.
