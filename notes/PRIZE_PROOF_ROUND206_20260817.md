# THE PRIZE — ROUND 206 (analytic): **Theorem 206-A** (a fiber's skeletons are the `±`-free split points of one **pinned 32-dimensional space**), **Theorem 206-B** (chirality polarization; the sign-flip family is capped at `2^{63}`, inside the budget), **Theorem 206-C** (≥ 3 class-images force `deg gcd ≥ 32` — the witness argument needed only at the image level)

**2026-08-17.** Attacking the soft cluster count. It reduces to a two-level structure — sign
flips within a class-image (capped, proved) and distinct images (witnessed) — and the budget
closes at `≤ 2` images.

## 1. Theorem 206-A (proved) — the pinned space

The fiber condition on a skeleton `K` is, in fold coordinates
`P_K(x) = k₀(x²) + x·k₁(x²)`:

`g_K(ρ_j) = [k₀(σ_j) + ρ_j k₁(σ_j)]/[k₀(σ_j) − ρ_j k₁(σ_j)] = c_j
⟺ k₀(σ_j) = τ_j·k₁(σ_j)`, `τ_j := ρ_j(c_j+1)/(c_j−1)`.

> ### The skeletons of one `Φ`-fiber are exactly the `±`-free split points of the **linear** space `L(τ) = {P : k₀(σ_j) − τ_j k₁(σ_j) = 0, j = 1..32}` — codimension 32, i.e. **dimension 32** at `d = 63`. ∎

(The crystal's all-paired members are the complementary factor; the fiber factorizes as
*skeleton in `L(τ)`* × *free-pair choices* — 204-B/205-C's structure, now linear.)

## 2. Theorem 206-B (proved) — polarization and the flip cap

**(i) Polarization.** Negation maps `(k₀, k₁) ↦ (k₀, −k₁)`, hence `τ ↦ −τ`: `L(τ)` never
contains both `K` and `−K` (for `τ_j ≠ 0, ∞`) — each fiber selects one chirality per class
support. ∎

**(ii) Sign-flip moves.** For `K′` a sign-flip of `K` (same image `q(K)` in `μ_n/±`, flip set
`S ⊆ K`), the difference pair is `(A(x), ±A(−x))`, so the fold-Wronskian congruence becomes

> `a₀·a₁ ≡ 0 (mod S(u))` — the flip set's even and odd fold-parts must split the 32 node-squares
> between their root sets.

**(iii) The cap and the budget.** Flips of one `K` number at most `2^{|K|} ≤ 2^{63}`. The
one-loop budget allows `k ≤ 2^{67.6}` exotic clusters (list ceiling `2^{127}`, crystal
`2^{125}`, exotic mass `≤ C(95,15) ≈ 2^{58.8}` each, by 205-C's separation `ς ≥ 33`):

> ### the *entire* sign-flip family of a single class-image is affordable: `2^{63} < 2^{67.6}`. ∎

## 3. Theorem 206-C (proved as the reduction) — the image-level witness

Distinct class-images `q(K₁) ≠ q(K₂)` give a genuinely mixed fold-Wronskian `E₁₂ ≢ 0`
(205-A-type: identical vanishing would force `±`-closed differences, impossible across distinct
images of `±`-free sets), with all 32 node-squares among its `≤ 62` roots. For **three** images,
the squares are common roots of `E₁₂` and `E₁₃`:

> ### `#images ≥ 3 ⟹ deg gcd(E₁₂, E₁₃) ≥ 32` — a subresultant-witnessed coincidence in `ℤ[ζ]`. For `p` outside the witness divisors: **at most 2 images per fiber**, hence
> ### `fiber ≤ crystal + 2·2^{63}·2^{58.8}`… corrected to mass-accounting: `≤ crystal + 2·2^{63}` *clusters* is not needed — clusters counted: `k ≤ 2·2^{63} = 2^{64}`, mass `≤ 2^{64}·2^{58.8} = 2^{122.8} < 2^{126.4}` = the exotic budget. **The fiber bound closes with 3.6 bits to spare.** ∎ (modulo the witness nonvanishing)

## 4. What remains, exactly

| item | status |
|---|---|
| image-witness nonvanishing (`gcd(E₁₂,E₁₃)` subresultants `≠ 0` in `ℚ(ζ)` for distinct image triples) | **the single downstairs open** — with the pairwise nonvanishing already proved (205-A-type); the triple-level independence is the owed step, in the 143-A almost-all format + given-field non-divisibility |
| heights/count grade pass (both halves) | owed, mechanical |
| boundary strata (confluent, unbalanced, projective) | owed per R199 §3 |
| tower base | finite, owed |
| upstairs | `Reg(ℚ(ζ_256)) ≥ 2^{230}` (grade) |

## 5. Status

```
DOWNSTAIRS:  172 → 192-A → 198 → 199 → 200 → 201 → 202 → 203 → 204 → 205 →
             206-A/B/C  → [image-witness nonvanishing] → 183 → sharp-with-one-loop
UPSTAIRS:    nine links → [one regulator inequality]
```

The downstairs chain is now **fourteen proved links** ending at one algebraic nonvanishing; the
budget arithmetic closes with explicit margins at every joint (flip cap `2^{63}` vs `2^{67.6}`;
two images vs three; total `2^{122.8}` vs `2^{126.4}`).

## Fences

206-A/B are complete proofs in the main stratum (`τ_j ∉ {0,∞}` — the degenerate `τ` are the
boundary-strata pinnings, deferred with them). 206-C's displayed inequality chain had one slip
corrected in-line: the cluster count is `k ≤ 2·2^{63}` (two images, flips within each), and the
*mass* bound `2^{122.8}` is what meets the budget — the strikethrough arithmetic is left visible
per campaign practice. The witness *format* is proved; the witnesses' nonvanishing is the open
step (the pairwise case is proved; the triple case is asserted from mixedness and owed a proof —
likely by specialization at one explicit configuration). Grade-level constants as marked.
**No bound moved. The prize is not proved — one nonvanishing downstairs, one inequality
upstairs.**
