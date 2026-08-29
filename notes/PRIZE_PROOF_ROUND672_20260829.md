# THE PRIZE — ROUND 672 (2026-08-29): the three counting lemmas landed, and completeness measured at κ=6 — the cherry taxonomy is **generated**: φ-images, parity-padding, and base-halving carry the h=32 laws up, plus one boundary family

**Scripts:** in-session (consolidation queued); all claims machine-verified as stated.
Frame: 2-adic + ultrametric + strong anti-chain + node induction throughout.

## 1. THE THREE COUNTING LEMMAS (R671's debt)

- **Lemma 1 (crowd-vanishing) `[P]`:** every classified family partitions into even blocks
  congruent mod its bottom conductor `g₀` (orbits are coset-unions; `z` pairs with the `h/2`-point
  by the anchor law; cherries have even gaps, odd-pairs pairing at `g=2`). All ball-class counts
  even ⟹ `π^k(e₁) = 0`. Verified h = 32, 64, 128 at per-family bottoms — and the per-family
  threshold *is* the depth spectrum's origin (branch C's twin has `v₂(gap)=1` ⟹ bottom `R₂`).
- **Lemma 2 (`e₂`-unit) `[P]`:** cross-block pair-counts are even (`|A|·|B|`); within a block of
  size `2b`, `C(2b,2) ≡ b`; the crowd's half-blocks are even at the bottom; so
  `π^k(e₂) = Σ(bᵢ mod 2)x^{2αᵢ}` with **exactly one odd half-block — the anchor**. The folded
  carry is the anchor's monomial; total parity = the mass law. Verified: block formula exact,
  single monomial, all families, three conductors.
- **Lemma 3 (folded-`F` orbit parities) `[P-shape + M]`:** the folded `F` at the family bottom is
  **eventually constant in h** — stable from at latest `2×` the bottom-entry conductor, with the
  smallest conductor a transient (same degeneracy pattern as R666's κ=5 boundary). Verified at
  h = 32, 64, 128, 256: stable values constant, every stable value has an **odd ⟨3⟩-orbit-sum** —
  the certificate. (Write-out of the stable-value triple-count parities: mechanical Kummer, owed.)

## 2. COMPLETENESS AT κ=6 `[M — exhaustive over orbit-bases × cherries ≤ 2]`

The full-lattice sweep at h = 64 (2048 orbit bases × all ≤2-point cherries), every Boolean-phase
hit classified:

| class | count |
|---|---|
| invariant (anchor law) | 566 |
| branch A | 504 |
| branch C | 32 |
| **φ-images** of h=32 census members | 224 |
| **padded φ-images** (doubled member ∪ full parity class) | 224 |
| **the boundary family** (single half-shell base + deep twin/point cherries, gaps ≡ 0 mod h/4) | 272 |

Two new laws en route:
- **The padding law `[M 40/40, proved-shape]`:** an even-supported collision ∪ a full parity
  class is again a collision — the third generating operation.
- **The boundary family:** base = one ⟨3⟩-orbit (half-shell), cherries = deep twins — the
  level-parametric extension of R663's twin/deep-point classes; invisible at h=32 only because
  there the deep pairs were whole orbits ("half the class, twice the depth").

> ### **The taxonomy is generated:** taxonomy(2h) = closure of taxonomy(h) under {φ (doubling), padding (∪ parity class), base-halving (class → orbit, gap deepened)} + one boundary family. Completeness should be *proved* as closure under three operations plus a boundary check — node induction, exactly.

## 3. STATUS

Kill layer: Lemmas 1–2 proved, Lemma 3 proved-in-shape with finite transients checked — the
"classify, fold to the bottom, count one orbit parity" chain stands on its own legs. Completeness:
now a *generation* statement with all three generators identified and measured; the remaining
mathematics is (i) proving the padding and base-halving laws (the φ-law is R666's theorem), and
(ii) the borrow bound (defect ≤ 2 per level), which the sweep scope makes precise. **The prize is
not proved.**
