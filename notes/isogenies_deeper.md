# Isogenies on the crystal and its parts — deeper cuts

Orchestrator note (2026-08-03, user: "what else is interesting
about curves and isogenies on the crystal and its parts?").
Extends notes/elliptic_curves.md and notes/curve_snapshots.md.
Feeds R180 (after R179). Standard-mathematics facts below are
own-knowledge until scanned; each is marked [OK]. Not banked.

## 1. The fold IS an isogeny — not an analogy

An isogeny is a surjective group morphism with finite kernel. The
fold's rendered action z ↦ z² on 𝔾_m is EXACTLY the degree-2
isogeny of the multiplicative group, and its kernel is {±1} — THE
ANTIPODE. [OK] So:
- **"Isogeny" is not imported vocabulary: the crystal's dynamics
  already IS an isogeny chain on 𝔾_m; the elliptic story is the
  same concept one genus up.** The composite fold^k is the
  2^k-isogeny with kernel μ_{2^k} — **the isogeny kernels ARE the
  shells** (layers = v₂ shells, R155/R156, now with a third name).
- The kernel-determines-the-isogeny principle (Vélu-shaped [OK]):
  a separable isogeny is determined by its kernel. In-model: the
  antipode determines the fold — the costume family's order-2
  elements (σ / fold kernel / flux-π / Euler −1 / Legendre /
  conjugation-on-locus, R163b/R165/R173) are all degree-2 isogeny
  kernels in their respective houses.

## 2. The dual isogeny = inverse-is-memory, formalized

For every isogeny φ: A → B there is a canonical dual φ̂: B → A
with φ̂∘φ = [deg φ] — multiplication by the degree, NOT the
identity. [OK] The failure of exact inversion is quantized to
exactly the degree. Candidates to adjudicate:
- The banked inverse-is-memory (R160) and the Petz trichotomy
  (R144: fidelity exactly 2^{−B}) look like the dual isogeny in
  channel costume: **the best canonical inverse composes with the
  map to give [2^k], off by exactly the erased factor.** Verify
  whether the exponents align (deg fold^k = 2^k vs fidelity
  2^{−B}) — alignment = stitch, misalignment = the result (the
  standing R170 pattern).
- Unfold∘fold = [2] is the one-line form of the two-arrows story:
  the round trip is doubling, never the identity — R172's
  direction discipline in isogeny language.

## 3. The Tate module: the crystal is rank 1, a curve is rank 2,
##    and the Weil pairing lands IN the crystal

- The 2-adic Tate module of 𝔾_m — the inverse limit of the
  μ_{2^k} up the tower — is ℤ₂(1), rank ONE; the banked solenoid
  round (R43) is exactly this object. For an elliptic curve,
  T₂(E) ≅ ℤ₂², rank TWO. [OK] **An elliptic curve carries exactly
  twice the crystal's tower data**, and the two copies are not
  independent:
- THE WEIL PAIRING maps T₂(E) × T₂(E) → T₂(𝔾_m) — curve torsion
  pairs INTO roots of unity. [OK] **The crystal is the universal
  receiver: every elliptic curve's tower data pairs down into the
  crystal's tower.** This is also exactly why pairing-based
  cryptography evaluates in μ_n ⊂ 𝔽_{p^k}* — pairings move curve
  points into the crystal; the "curves carry a crystal in their
  scalar field" coupling (elliptic_curves.md §5) has this as its
  structural cause. Parts-map candidate: the crystal as the
  EVALUATION part — where other objects' pairings land.

## 4. The tree quotient: supersingular isogeny graphs are the
##    crystal's tree, folded by arithmetic

R137 banked the Bruhat–Tits tree at q = 2 as the crystal's tree
(3-regular; graph RH a theorem there). The supersingular 2-isogeny
graph over 𝔽_{p²} is a finite quotient of that same tree by an
arithmetic (quaternionic) group, and it is Ramanujan
(Pizer-shaped [OK] — scan before banking as sourced). So:
- **The curve world provides a finite, spectrally-extremal
  quotient of the crystal's own infinite tree** — the same object
  R137 banked, compactified by arithmetic. The ordinary volcanoes
  (curve_snapshots.md) and the supersingular Ramanujan quotient
  are the isogeny graph's two phases; the film instrument already
  separates them.
- ISOGENY-BASED CRYPTOGRAPHY (the post-quantum family) is
  path-finding on exactly this quotient: walking is easy
  (2-smooth steps), finding a path between given endpoints is the
  hard problem. [OK] The SHAPE — easy to walk with the arrow,
  hard to locate/invert globally — rhymes with the no-shortcut
  walls; NAME the rhyme, do not identify (different objects,
  different adversaries; counting law).
- 2-SMOOTHNESS = COMPUTABILITY, stated once: a 2^k-isogeny is
  computable as k cheap degree-2 steps — the same reason the
  crystal's FFT/FRI tower is fast. The crystal's engineering
  virtue and isogeny crypto's walkability are one fact about
  smooth degrees.

## 5. Two torsors: units local, class group global

The odd sector is a torsor under the UNIT group (ℤ/2^v)* (banked
direction, R177 pending). The volcano RIM is a torsor under the
CLASS GROUP of the CM order (CM theory's free transitive action
[OK]). Two torsor structures, one local-arithmetic, one
global-arithmetic:
- IDONEAL CLOSES A LOOP: R134 banked 408's idoneal membership;
  idoneal ⟺ class group elementary 2-torsion ⟺ EVERY rim step is
  an involution — for idoneal discriminants the rim is made
  entirely of order-2 moves. "Everything order 2" appears at the
  class-group level exactly at the banked discriminant family.
  Register as a stitch candidate; price against R134's null
  before reading anything in.

## 6. Frobenius: admissibility = the crystal is Frobenius-frozen

Over 𝔽_p the canonical isogeny is Frobenius x ↦ x^p. On the
crystal, admissibility p ≡ 1 (mod n) says Frobenius acts as the
IDENTITY on μ_n — **the crystal is precisely the locus where
Frobenius freezes** (the fully-split condition, R159's calibration:
ord = 1 at every admissible instance). Two consequences to weigh:
- The sporadic sector (W_p ⊋ W) lives exactly where Frobenius is
  invisible — the char-p arithmetic that remains after the
  canonical isogeny is quotiented out of view.
- On the elliptic side Frobenius stays NONTRIVIAL (a_p free,
  T² − a_pT + p = 0 [OK]) — the interior keeps the degree of
  freedom the cusp freezes. Candidate phrasing: the crystal
  trades Frobenius freedom for exactness; the curves keep it as
  their one modulus.

## For R180 (after R179)

(a) BANK §1: the fold as 𝔾_m's own 2-isogeny with kernel the
antipode (exact statement, not costume); isogeny kernels = shells
as a third name for the one partition (R155/R156 cited); the
kernel-determines-the-map principle with the costume family as
degree-2 kernels. (b) ADJUDICATE §2: dual isogeny vs
inverse-is-memory/Petz (R160/R144) — exponent alignment or the
misalignment as the result; unfold∘fold = [2] as the two-arrows
one-liner (R172 cite). (c) BANK §3: T₂(𝔾_m) = the solenoid = rank
1 (R43 cite); curve = rank 2; Weil pairing lands in the crystal —
the universal-receiver placement and the pairing-crypto cause;
propose the evaluation-part addition to the parts map (routing
law, R167). (d) ADJUDICATE §4: supersingular graph = arithmetic
quotient of R137's banked tree (scan round REQUESTED for
Pizer/Ramanujan sourcing before banking); the two-phases reading
with the curve film's data; the path-finding rhyme
named-not-identified; 2-smoothness = computability stated once.
(e) REGISTER §5's two-torsors stitch (units local / class group
global; idoneal rim of involutions) priced against R134's null.
(f) BANK §6: admissibility = Frobenius-frozen locus (R159's ord=1
calibration cited verbatim); sporadics as the residue invisible to
Frobenius; the interior-keeps-a_p contrast. (g) Fences: [OK] marks
resolve by scan or stay own-knowledge-fenced; verdict lines;
counting law on every prize-adjacent phrasing; no route claims;
nothing feeds BIT-GAIN without the gate; append-only §R180;
corpus tools only, lint 0; explicit pathspecs; standard trailer.
