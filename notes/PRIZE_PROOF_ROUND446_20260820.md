# PRIZE ROUND 446 — the zipper meets at every rung: the rigidity profile derives the middle argmax, and the census is a product of per-level transfer matrices

**2026-08-20. Analytical** (user correction: the two builds meet at every rung, not just the
equator). Two readings, both load-bearing.

---

## 1. Pencil-wise: the rigidity profile `[P for the profile; M for its shadow]`

Every index `j` is a meeting front: the bottom build arrives with rigidity scale
`2^{⌊log₂(j−1)⌋+1}` (B57), the top build with `2^{⌊log₂(m−j−1)⌋+1}` (B57 + reciprocity). The
ambiguity at meeting `j` is governed by the weaker side:

> ### `ρ(j) = 2^{⌊log₂ min(j−1, m−j−1)⌋+1}` — maximal ambiguity exactly at the equator.

Consequences:
- **The extremal pencil is derived**: `j* = m/2` is where both rigidity thresholds are jointly
  weakest — F1's measured argmax-at-the-middle becomes the profile's minimum, a structural fact.
- The measured image profile at `n = 32` (`3280, 5208, 8016, 15900, 8496, 1832, 16` over odd
  `j`) is qualitatively the two-sided profile: unimodal, peaked at the middle, collapsing at the
  ends where one build arrives essentially unique (`j = 13`: image = one grain coset — the top
  build leaves nothing free).
- Meetings come in conjugate pairs `j ↔ m−j` (B8), the equator self-conjugate: the zipper is
  symmetric end-to-end. The cert-index asymmetry within a pair (`5208` vs `1832`) is the
  certificate reading off the *deeper* side's next coefficient — consistent with R436's
  observation that horizon-anchored certificates quantize more.

*(Status: the profile is proved; "census monotone in the profile" is the shadowed conjecture —
the transfer count of §2 is what would prove it.)*

## 2. Level-wise: one splice per fold — R437's fibre law is the tower of meetings

Both anchor-distances halve per fold (B41), so the builds meet again at **every level**: the
zipper closes one splice per rung of the ladder. Each level's splice carries its own finite
ambiguity (that level's rotation units + surgery moves), so total fibres are **products over
levels** — exactly R437's measured multiplicative law (`8 ×` level-down ties `× …`), now
identified structurally. The dictated counting form:

> ### The census is a **product of per-level transfer matrices** — one per rung, each finite,
> indexed by that level's surgery/rotation units. **M4 = each level's matrix is block-diagonal
> up to the listed units.** B24 (rungs are a chain) says the product telescopes — the content is
> the top rung alone, and lower levels contribute bookkeeping, not new mass.

This supersedes R445 §3's single-splice phrasing: the two named finite gaps (co-realizability;
spliced middle conditions) become per-level statements, each smaller — the co-realizability of
adjacent levels is one fold's compatibility, not a global condition.

## 3. Placement

- Reading 1 hands the paper the *shape* of the whole pencil profile (why the middle pencil, why
  the ends are quantized) from one formula.
- Reading 2 makes the census architecture final: transfer-matrix product down the tower =
  the constructive, root-and-horizon-joint form of the reconstruction count (B55) — and O1's
  quantitative bar becomes: the per-level matrices' off-diagonal mass (the dual units) is
  bounded by the listed moves.

## 4. Owed

(i) Write one level's transfer matrix explicitly (indices: the level's surgery units × grain
cosets; entries: the fold-compatibility conditions); (ii) verify the profile's monotone shadow
against the `n = 32` family (not just image) profile per pencil; (iii) the standing machine
queue (R443–R445).

## Fences

§1's profile is proved; its census-monotonicity is a conjecture with `[M]` support. §2 is the
structural identification of a measured law plus an architecture — the matrices are not yet
written. **The prize is not proved.**
