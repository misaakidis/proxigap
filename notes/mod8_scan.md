# Scan: Bott periodicity / crystallographic restriction / Arf
# invariant / quadratic Gauss sums + unimodular lattices

Scanner batch (2026-08-04), transcribed verbatim by the
orchestrator from the read-only scanner's report (raw curl +
HTML-strip, no truncation, full-text greps run for absences).
Feeds R216 with notes/mod8_round.md.

## 1. Bott periodicity

- REAL/KO PERIOD 8, found: "There are corresponding period-8
  phenomena for the matching theories, (real) KO-theory and
  (quaternionic) KSp-theory..."; "...KO-theory is an 8-fold
  periodic theory... both topological real K-theory (also known
  as KO-theory) and topological quaternionic K-theory (also
  known as KSp-theory) are 8-fold periodic theories."
- COMPLEX PERIOD 2 (the control), found: "its homotopy groups
  are periodic with period 2" (U(∞)); "...why (complex)
  topological K-theory is a 2-fold periodic theory."
- CLIFFORD CONNECTION, found as the division-algebra sequence:
  "These sequences corresponds to sequences in Clifford
  algebras... over the complex numbers: ℂ⊕ℂ ⊂ ℂ ⊂ ℂ⊕ℂ. Over the
  real numbers and quaternions:
  ℝ⊕ℝ ⊂ ℝ ⊂ ℂ ⊂ ℍ ⊂ ℍ⊕ℍ ⊂ ℍ ⊂ ℂ ⊂ ℝ ⊂ ℝ⊕ℝ." GAP: the literal
  Cl_{n+8} ≅ Cl_n ⊗ ℝ(16) tensor formula is
  ENCYCLOPEDIA-ABSENT-FROM-THIS-PAGE (deferred to the
  classification-of-Clifford-algebras page, not fetched).
- THE CLOCK, found under its own name: "Bott periodicity clock
  and Clifford algebra clock" — "Animation of the Bott
  periodicity clock using a Mod 8 clock face... with the real
  Clifford algebra of signature (p,q)... As they are
  2-periodic/8-periodic, they can be arranged in a circle..."
  (VOCAB match to "spinorial clock" by structure, not literal
  name.)
- ABSENT from this page (grep-confirmed): ζ, E8, Gauss sums,
  Maslov, metaplectic, Weil representation.

## 2. Crystallographic restriction theorem

- ALLOWED ORDERS, found: "the rotational symmetries are
  restricted to 2-fold, 3-fold, 4-fold, and 6-fold"; "the only
  allowed rotations consistent with lattice periodicity are
  given by 2π/n, where n = 1, 2, 3, 4, 6."
- 8-FOLD EXCLUDED, found with the mechanism: "Now consider an
  8-fold rotation... this is impossible, because the new octagon
  is about 80% as large as the original... thus no discrete
  lattice can have 8-fold symmetry. The same argument applies to
  any k-fold rotation, for k greater than 6." "A shrinking
  argument also eliminates 5-fold symmetry."
- QUASICRYSTAL REALIZATION, found: Shechtman 1982 quoted for
  5-fold; for 8-fold specifically: "Projecting a slab of
  hypercubes along the first two dimensions of the new
  coordinates produces an Ammann–Beenker tiling... which
  therefore also has 8-fold rotational symmetry on average."
  (VOCAB note: the page never says "octagonal" — the object is
  the standard octagonal-quasicrystal construction under the
  Ammann–Beenker name.)
- TRACE-INTEGRALITY PROOF, found: "For a 2D rotation, the trace
  is 2 cos θ... the entries of the rotation matrix in the
  lattice basis – and hence the trace – are necessarily
  integers." Worked: 60° trace 1 (allowed) vs 45° trace 2/√2
  (forbidden — note √2 appears numerically here, unnamed as ζ₈).
- BONUS: higher-dimensional lattices CAN host 8-fold ("the
  hypercubic lattice has an eightfold rotational symmetry... a
  3D quasicrystal with 8-fold rotation symmetry might be
  described as the projection of a slab cut from a 4D lattice");
  general-dimension formula via ψ(m), OEIS A080737.

## 3. Arf invariant

- DEFINITION over 𝔽₂, found: "...the Arf invariant can be
  described as the element of F₂ that occurs most often among
  the values of the form. Two nonsingular quadratic forms over
  F₂ are isomorphic if and only if they have the same dimension
  and the same Arf invariant." Additivity stated.
- ARF–BROWN ℤ/8: CONFIRMED ENCYCLOPEDIA-ABSENT from this page
  (greps for Brown/Pin/ℤ8 zero) — literature-present.
- KERVAIRE/FRAMINGS, found extensively: "The Kervaire invariant
  of the framed (4k+2)-dimensional manifold M is the Arf
  invariant of the quadratic refinement..."; the exotic-spheres
  classification; and the flagged structural sentence: "The Arf
  invariant is analogous to the signature of a manifold, which
  is defined for 4k-dimensional manifolds; this 4-fold
  periodicity corresponds to the 4-fold periodicity of
  L-theory."
- ABSENT (grep-confirmed): ζ, √2, Maslov, metaplectic, Weil.

## 4. Quadratic Gauss sum + unimodular lattice

- EVALUATION, found, exact: "g(1;p) = Σ e^{2πin²/p} =
  { (1+i)√p if p≡0(mod 4), √p if p≡1(mod 4), 0 if p≡2(mod 4),
  i√p if p≡3(mod 4) }."
- THE SIGN SUBTLETY — FOUND, correcting the prior batch's
  location: "the identity g(1;p)² = (−1/p)·p was easy to prove
  and led to one of Gauss's proofs of quadratic reciprocity.
  However, the determination of the sign of the Gauss sum turned
  out to be considerably more difficult: Gauss could only
  establish it after several years' work. Later, Dirichlet,
  Kronecker, Schur and other mathematicians found different
  proofs." (The subtlety is encyclopedia-PRESENT — on the
  Quadratic Gauss sum page, not the QR page.)
- 8TH-ROOT FRAMING: UNVERIFIED-AS-STATED — the page's values
  (1, i, 1+i) are ζ₈-expressible but the page never names ζ₈ or
  "8th root of unity"; asserting the identification as page
  content would be own-knowledge leakage.
- SIGNATURE ≡ 0 MOD 8 (Unimodular lattice page), found, exact:
  "an even unimodular lattice of signature (m,n) exists if and
  only if m − n is divisible by 8... even unimodular definite
  lattices only exist in dimension divisible by 8." E8: "There
  is one in dimension 8 (the E8 lattice)"; "The E8 lattice and
  the Leech lattice are two famous examples."
- GAUSS–MILGRAM: CONFIRMED ENCYCLOPEDIA-ABSENT from the
  Unimodular-lattice page (the mod-8 fact stated as pure
  existence, no phase formula; greps zero).

## Cross-page absences (grep-confirmed on all five extractions)

ζ₈ / √2 = ζ₈+ζ₈⁻¹ framing: on none (√2 appears numerically in
the crystallographic trace, unnamed). Maslov/metaplectic/Weil
ties to 8th roots: on none — NOT-FOUND-IN-THIS-PASS
(literature-standard, encyclopedia-absent from these pages). E8:
only on the Unimodular-lattice page.

## Scanner's three-line digest (verbatim)

1. All four core requested statements were found and
verbatim-captured with no truncation... the latter two split
across two different pages as anticipated.
2. Three genuine content gaps confirmed ENCYCLOPEDIA-ABSENT (not
literature-absent): the Cl_{n+8}⊗ℝ(16) tensor formula, the
Arf–Brown ℤ/8 invariant, and the Gauss–Milgram phase-formula
framing of the signature-mod-8 fact.
3. A genuine cross-reference/correction of prior reporting was
found: the sign-of-the-Gauss-sum subtlety, previously flagged as
confirmed-absent from the Quadratic reciprocity page, IS present
on the Quadratic Gauss sum page... meanwhile ζ₈/√2-identity
language and any Maslov/metaplectic/Weil-representation tie-in
were searched for and found on none of the five pages fetched
in this round.
