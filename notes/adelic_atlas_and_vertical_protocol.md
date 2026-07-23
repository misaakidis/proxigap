# The adelic atlas and the vertical protocol — the chart's two upgrades

*2026-07-23, machine-algebra thread, the "one more round of thinking" after the
periodic-table rounds. One Opus verification agent (aperiodic-order literature +
2-adic structure); tags per verdict, line-before-the-pun drawn explicitly.
Companions: periodic_table_information_crystals.md,
periodic_table_meaning_and_lean.md, physical_crystal_of_the_domain.md.*

## 0. The round in one paragraph

Two upgrades to the splitting chart. VERTICAL: the protocol moves on the chart —
each FRI fold halves n, one row up, staying in your column; the corpus's own Lean
files (NormPerRung, FoldIdentity, Rung, TowerInduction) are already the per-row
physics of that walk. 2-ADIC: the infinite chart compactifies — its column space is
ℤ₂^×, the two noble columns are the two balls around the ONLY roots of unity of ℚ₂
(±1), "FFT-friendly" means "2-adically close to a root of unity", abundance = Haar
measure, and the fingerprint is a prime's leading 2-adic data. And the atlas frame:
aperiodic-order theory already runs cut-and-project with p-adic internal spaces, so
"one shadow per place" is a verified framework — with the one identification that
must NOT be claimed (our mod-p shadow as a literal p-adic model set) left [OPEN].

## 1. The 2-adic reading of the chart [EXACT, elementary]

- ℚ₂ contains exactly two roots of unity: ±1. μ_{2^k} ⊂ F_p^× iff v₂(p−1) ≥ k iff
  |p − 1|₂ ≤ 2^{−k}: hosting the level-k crystal means BEING 2^{−k}-CLOSE TO 1 in
  ℤ₂. The circle domain exists iff p is that close to −1. The two noble columns are
  the two balls around the torsion points of ℤ₂^×.
- Coordinate-free meaning of the folklore: a prime is FFT-friendly exactly to the
  extent it 2-adically approximates a root of unity of ℚ₂; NTT vs circle = WHICH
  root it approximates. BabyBear is 2^{−27}-close to 1; Mersenne-31 is 2^{−31}-close
  to −1. The industry's field zoo is the set of best 2-adic approximations to ±1.
- The infinite chart's column space: lim← (ℤ/2^k)^× = ℤ₂^× ≅ {±1} × (1+4ℤ₂) ≅
  ℤ/2 × ℤ₂, with 5 the topological generator of 1+4ℤ₂ (2-adic log) [textbook:
  Serre, A Course in Arithmetic Ch. II; Gouvêa]. The bifurcating binary tree of
  columns IS the 2-adic tree; a prime's whole column trajectory is its point in
  ℤ₂^×; t = v₂(p²−1) = −log₂(distance to the nearest torsion point). The Lean T1
  target ((ℤ/2^k)^× = ⟨−1⟩×⟨5⟩) is the finite truncation of this classical fact —
  its true identity.
- Abundance, in one sentence: PRIMES EQUIDISTRIBUTE WITH RESPECT TO HAAR MEASURE ON
  ℤ₂^× — Dirichlet at every level simultaneously; density of a column = Haar
  measure of its ball (1/2^{k−1}); the measured P(t ≥ T) = 2^{3−T} is the Haar
  measure of the two noble neighborhoods. The infinite table is the triple
  (ℤ₂^×, Haar, torsion {±1}).
- Exceptional primes, restated: anomalies living 2-adically near torsion —
  necessarily in a noble ball (placed), sparsely within it (not yet explained).

## 2. The vertical protocol [EXACT + corpus anchors]

The chart is not static front matter; the prover WALKS on it:

- Each FRI fold x ↦ x² maps μ_{2^k} → μ_{2^{k−1}}: ONE ROW UP the chart, same
  prime, same column trajectory read upward (f stays or halves — the bifurcation
  rule reversed).
- The melting physics of one row-step is already the corpus's per-rung law: norm
  rigidity gives log p of rigidity per decimation step [THM], and
  Proxigap/NormPerRung.lean pins the per-rung threshold log₂ p > A_r as a
  machine-checked statement (proof_wanted). Proxigap/FoldIdentity.lean proves the
  zero-fiber is "the same problem one fold down"; Proxigap/Rung.lean formalizes the
  two-word descent identity; Proxigap/TowerInduction.lean is the per-level
  induction scaffold (excess ≤ C^v · B). The Lean project's vocabulary — rung,
  tower, fold, descent — is the chart's row structure, already formalized at the
  statement level.
- One sentence: **FRI is a walk up the splitting chart toward the torsion point the
  prime approximates** — the deployed prover ascends the tower it bought with its
  2-adic proximity to ±1, paying/earning log p of rigidity per row.

## 3. The adelic atlas [component tags per agent verdict]

(A) **Framework [VERIFIED lit].** Cut-and-project internal spaces need only be
locally compact abelian groups — archimedean AND p-adic completions are both
admissible and both used: Meyer (Algebraic Numbers and Harmonic Analysis, 1972);
Moody, "Model Sets: A Survey" (math/0002020); Schlottmann, "Generalised model sets
and dynamical systems," CRM Monograph 13 (AMS 2000), pp. 143–159 (the tightest
citation). Baake–Moody–Schlottmann, "Limit-(quasi)periodic point sets as
quasicrystals with p-adic internal spaces," J. Phys. A 31 (1998) 5755–5765
(math-ph/9901008): chair and Robinson tilings as model sets with p-adic / mixed
Euclidean–p-adic internal spaces; period doubling is a regular model set with
internal space ℤ₂ (the odometer), torus ℤ₂/ℤ [standard; Baake–Grimm, Aperiodic
Order Vol. 1, Ch. 7 "Projection method and model sets" — ⚠ section numbers
unverified, cite BMS-1998 as primary].

(B) **Geometric shadow = the archimedean places [EXACT].** ℚ(ζ₈): degree 4,
signature (0,2), Minkowski ℝ⁴ = ℂ² = physical ℝ² × internal ℝ²; the Ammann–Beenker
star map is induced by ζ₈ ↦ ζ₈³ — the OTHER complex place. (⚠ automorphism
EXACT-structural; page-pinned quote not fetched this pass.)

(C) **The finite-place shadows [VERIFIED lit as a genre].** p-adic internal spaces
give limit-periodic order — a THIRD kind of aperiodic structure, sibling to
quasiperiodic. The very object organizing our tower (ℤ₂ / ℤ₂^×) is the same 2-adic
object BMS use as an internal space.

(D) **The line before the pun [FRAMING/OPEN — do not promote].** "Our mod-p shadow
IS a p-adic model set" is NOT established and must not be said: reduction mod p is
a quotient onto the residue field (a special fiber), not a
window-selection-then-projection; a genuine p-adic model set selects points of a
lattice in ℝ^d × ℚ_p by a p-adic window and projects them INTO PHYSICAL SPACE.
Two further wrinkles: BMS internal spaces are additive (ℤ₂,+) while our column
space is multiplicative ℤ₂^× (related by 2-adic log via the 5-coordinate — the
natural bridge, not an identity); and the period-doubling model set's points sit in
ℝ, not F_p. The honest promotable sentence, whole and verified:

> One parent, ℤ[ζ_n], has completions at all places; its archimedean completions
> build the quasicrystal (the geometric shadow), and aperiodic-order theory already
> uses p-adic completions as internal spaces for limit-periodic model sets. Both
> shadow-types are instances of one cut-and-project formalism (internal space = any
> LCA group), and the object organizing our 2-power arithmetic tower — ℤ₂^× — is
> the same 2-adic world. [VERIFIED lit / EXACT]

Rider: "adelic" is OUR synthesizing word — there is no named "adelic model set"
theory to cite; cite the LCA/p-adic internal-space results instead.

## 4. The Dyson fence [ANALOGY-adjacent, fenced OFF]

Dyson, "Birds and Frogs," Notices AMS 56(2) (2009) 212–223, suggested: IF RH, the
zeta zeros form a 1D quasicrystal (broad diffraction definition), and classifying
1D quasicrystals might find them — self-described "idle dreams," conditional, not a
theorem, about a different object (zeta zeros, not cyclotomic lattices). It shares
only the word "quasicrystal" with our frame. Fence: never cite it as support.

## 5. What this buys the storyline

- The two-shadows note upgrades from "two shadows" to "one shadow per place, and
  both KINDS of internal space already exist in aperiodic order" — the geometric
  shadow is the archimedean column of the atlas; the arithmetic tower is organized
  by the place 2. The names note's "quasicrystal sibling" becomes precisely "the
  archimedean sibling."
- Movement I gains the compact reformulation of its ensemble: (ℤ₂^×, Haar,
  torsion) with primes equidistributed — the cleanest possible statement of the
  chart's abundance law, and the natural home of the per-column C1 restatement.
- Movement II gains the vertical sentence: the prover's fold tower is a walk up
  the chart; parameter choice = picking your torsion point and your 2-adic
  distance to it.

## 6. Open questions banked

1. **Promote (D)**: construct an explicit cut-and-project scheme (lattice in
   ℝ^d × ℚ₂-module, window, projection) whose selected set reproduces μ_n ⊂ F_p or
   a faithful proxy — would turn the atlas from frame into theorem. The 2-adic log
   / 5-coordinate is the natural bridge between (ℤ₂,+) and ℤ₂^×.
2. **Product formula**: Σ_v log|·|_v = 0 across places — is there a conservation
   statement linking archimedean window size and p-adic rigidity budget?
   [QUESTION only; no claim.]
3. **Haar form of T5**: "density = Haar measure of the ball" as the Lean-adjacent
   statement of abundance (Mathlib has neither Dirichlet density nor this; cite).
4. Does the limit-periodic (2-adic internal space) genre have an information-
   crystal reading of its own — i.e., a Movement-III row for limit-periodic
   matter (chair/Robinson as substrates)? [Brainstorm seed.]

## Provenance

One Opus agent this round: BMS-1998 exact citation confirmed (5755–5765); Schlottmann
CRM 13 pp. 143–159; Moody math/0002020; Baake–Grimm Ch. 7 title confirmed (⚠ section
numbers not); ℚ(ζ₈) signature (0,2) + star map ζ₈→ζ₈³ (⚠ structural, no page-pin);
ℤ₂^× structure textbook (Serre Ch. II, Gouvêa); Dyson 2009 quote via two secondary
sources (⚠ primary PDF unparsed). §1–§2 are elementary/corpus-exact (torsion of ℚ₂,
Haar = Dirichlet inverse-limit restatement; Lean anchors read from file headers this
session). Corpus: physical_crystal_of_the_domain.md (two shadows),
names_and_the_quasicrystal_sibling.md, NormPerRung/FoldIdentity/Rung/TowerInduction
.lean, periodic-table notes.
