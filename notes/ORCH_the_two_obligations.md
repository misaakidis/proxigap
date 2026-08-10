# **CORRECTION (`ORCH_the_tower_theorem.md`): §4–§5's dichotomy is SCALE-DEGENERATE. A `g`-fold
# forces only `F ≥ u − t`, vacuous unless `u > t`; at the flagship (`t = 520191`) that holds only at
# `g = 2`, where it gives `F ≥ 4097` of `524288` — no constraint. So residue (ii) is WITHDRAWN as
# posed: "partial credit" is not a residue, it is the entire non-aligned sector, i.e. the general
# list-decoding problem beyond Johnson. Residue (i), by contrast, is now PROVED in char 0 (the tower
# theorem: level-2 at rung `u` = the lifted level-1 shell at rung `u/2`, exactly), so §4's aligned
# sector closes at `2^{117.15}`, 10.85 bits under budget. §1–§3 stand unchanged.**
#
# THE TWO OBLIGATIONS: **O2 IS DISCHARGED — completely, by a three-line support-compression theorem
# valid for every linear code, every constant `m`, and exactly the challenge's `(ε*, |𝔽|)` regime**
# — and O1 is TRANSFERRED: the top-scale problem decomposes exactly into `g` coupled base-scale
# coset problems (the component-transfer identity), the shell coset's own list at the candidate
# radius is proved EMPTY at the top scale (J1-top, now a theorem), and the aligned sector of every
# `f` reduces, by the same compression run at the base, to **the base-scale level-2 problem — one
# level deeper than the spread theorem's sharp reach.** What remains of O1 is exactly TWO base-scale
# lemmas, both already measured: **(i) the level-2 rigidity count** (the sum-pin/Lam–Leung stratum,
# measured `32` against a naive `500.5` at `u = 16`) and **(ii) the partial-credit lemma** (words
# with `≤ k'+1` full fibres carrying thousands of partial-fibre roots — measured ZERO at both
# reachable cells). **The transfer is now mathematics, not measurement: O1 at rung `u` reduces to
# level-2 at rung `u`, which the ladder identifies with the shell at rung `u/2` — the induction
# descends the fold tower.**

*Analytical round on O1/O2 (`ORCH_the_validation.md` §2). Proofs in full; all arithmetic
script-checked. General statements; prize instantiation inline.*

---

## 1. THEOREM 1 — O2 DISCHARGED: the support-compression theorem

**Theorem.** Let `𝒞 ⊆ 𝔽^n` be linear, `δ < δ_min(𝒞)`, `m ≥ 1`, and suppose
`(ε*|𝔽|+1)² ≤ 2|𝔽|` — satisfied for `ε* = 2^{−128}` and every `|𝔽| < 2^{256}`. If
`|Λ(𝒞, δ)| ≤ ε*·|𝔽|` then `|Λ(𝒞^{≡m}, δ)| ≤ ε*·|𝔽|`.

*Proof.* Let `f = (f_1..f_m)` and suppose `L₀ := ⌊ε*|𝔽|⌋+1` distinct tuples
`w^{(j)} = (w_1^{(j)}..w_m^{(j)}) ∈ Λ(𝒞^{≡m}, δ, f)`. Set `E_i^{(j)} := f_i − w_i^{(j)}` and
`U_j := ∪_i \mathrm{supp}(E_i^{(j)})`; by Def 2.9's joint metric, `|U_j| ≤ δn`. For `λ ∈ 𝔽^m` put
`E_λ^{(j)} := Σ_i λ_i E_i^{(j)} ∈ f_λ + 𝒞` (where `f_λ := Σλ_i f_i`), supported in `U_j`. For
`j ≠ j'` the difference tuple `D := (E_i^{(j)} − E_i^{(j')})_i` is nonzero, so
`Pr_λ[E_λ^{(j)} = E_λ^{(j')}] = Pr_λ[Σλ_iD_i = 0] ≤ 1/|𝔽|` (the map `λ ↦ Σλ_iD_i` is a nonzero
linear map). Union over `< L₀²/2` pairs: collision probability `≤ L₀²/(2|𝔽|) ≤ 1/2 < 1`
(script-checked: `2^{−110}, 2^{−57}, 2^{−12}, 2^{−1.01}` at `log₂|𝔽| = 147, 200, 245, 256^−`). Fix
a collision-free `λ`: the `L₀` words `f_λ − E_λ^{(j)}` are distinct codewords within distance `δ`
of `f_λ` (support `⊆ U_j`), so `|Λ(𝒞,δ)| ≥ L₀ > ε*|𝔽|` — contradiction. ∎

**Remarks.** (i) Elementary and possibly folklore (random-combination compression is standard); we
could not find it stated, and at the challenge radii it **supersedes their Lemma 2.10 entirely**:
below `δ_min` the interleaved list challenge IS the `m = 1` challenge, with no `C(b+r,r)·Λ^r`
loss. This answers the paper's §7 interleaving-tightness question in the sub-`δ_min` regime:
Lemma 2.10 is maximally NOT tight there. (ii) It explains the measured `Λ(𝒞^{≡m}) = Λ(𝒞)`
exactly (the `dim V = 1` phenomenon = the generic-`λ` compression). (iii) It applies at every rate
and every radius of our chain (`δ* < δ_min` always). **The validation scorecard's O2 row moves to
PROVED.**

## 2. THEOREM 2 — the component-transfer identity (the exact form of O1's descent)

Write `n = g·u`, `ψ: x ↦ x^g`. Every `E` of degree `≤ n−1` decomposes uniquely as
`E(x) = Σ_{t=0}^{g−1} x^t E_t(x^g)`, `deg E_t ≤ u−1`. For the coset `f + RS[μ_n, ρn]`: each
component ranges over `f_t + P_{<ρu}` — **a base-scale coset of `RS[μ_u, ρu]` (component
syndromes = the top `u−ρu` coefficients of `f_t`)** — and the total free dimension `g·ρu = k`
matches. On the fibre over `y ∈ μ_u` (points `x₀ζ`, `ζ ∈ μ_g`):

> `E(x₀ζ) = Q_y(ζ) := Σ_{t=0}^{g−1} (x₀^t E_t(y))·ζ^t` — so the fibre agreement count is
> **`a_y = #roots of `Q_y` on `μ_g` `≤ g−1`, or `g` iff `E_t(y) = 0` for all `t`** (the
> Vandermonde lemma L1 as the two extreme cases), and top-scale agreement `= Σ_y a_y`. **[P]**

The top-scale list problem at any radius is EXACTLY: maximize the number of component-tuples with
`Σ_y a_y ≥` the agreement threshold. All alignment questions are now statements about this
identity.

## 3. THEOREM 3 — J1-top and the shell coset's emptiness at `δ*` (proved)

For the shell coset (`f = αx^{n−g} + βx^k`: component 0 carries the base gap syndrome, components
`t ≥ 1` are pure base codewords, `deg ≤ ρu−1`):

- **`F ≥ ρu` full fibres forces a lifted word:** all `E_t` (`t ≥ 1`) vanish at `F ≥ ρu` points and
  have degree `≤ ρu−1`, hence vanish identically; then `E = E_0(x^g)` and the full-fibre set is
  `Z(E_0)` with `E_0` in the base gap coset — by the product-pin exactness theorem,
  `|Z(E_0)| ≤ ρu+1`. So `F ≤ ρu+1`, lifted words have agreement exactly `F·g ≤ (ρu+1)g`, and
  partial fibres contribute zero for lifted words. **At the flagship: agreement `≤ 129g = 528384 <
  528385` — the shell coset contributes NO words at the candidate radius `δ* = 520191/2^{20}`.
  J1, measured three times, is now a THEOREM for the shell coset at the top scale.** **[P]**

## 4. THE ALIGNED-SECTOR REDUCTION — O1 descends the tower

For ARBITRARY `f`: call a list word *aligned* if it has `F ≥ ρu+2` full fibres. Its components all
vanish on the fibre-set `Y` (`|Y| = F ≥ ρu+2`), each `E_t` is the UNIQUE element of its base coset
vanishing on `Y` (two would differ by a base codeword with `≥ ρu+2 > ρu−1` zeros), so the word is
determined by `Y`, and the tuple `(E_t)_t` is a list element of the **base-scale `g`-interleaved
coset problem at joint agreement `≥ ρu+2`** — i.e. base level `≥ 2`. Applying Theorem 1 AT THE BASE
(uniqueness threshold: `u−(ρu+2) < u−ρu+1` ✓):

> **`#aligned words ≤ Λ_base^{≡g}(joint agr ≥ ρu+2) ≤ Λ_base(agr ≥ ρu+2) =: B₂(u)`, whenever
> `B₂(u)² ≤ 2|𝔽|`** — the base-scale level-`≥2` list bound, ONE LEVEL DEEPER than the level-1
> shell. **[P — the reduction]**

And by the ladder derivation, base level-2 at rung `u` is (char-0) the shell at rung `u/2` plus
the sum-pin rigidity: **the O1 induction descends the fold tower**, exactly as the
ladder-is-the-tower predicted — now as an inequality between actual maxima, with the compression
step supplying the interleaving glue at every level. Honest flag from the arithmetic: at the
flagship the spread theorem's full-list bound (`2^{250.65}` at `u = 256`) does NOT separate level 1
from level 2, so `B₂(256) ≤ 2^{~123}` (crystal scale, measured `32` vs naive `500.5` at `u = 16`)
is REQUIRED and not yet proved — this is residue lemma (i).

## 5. WHAT REMAINS OF O1 — two base-scale lemmas, both measured

| residue lemma | statement | measured status |
|---|---|---|
| **(i) level-2 rigidity** | `Λ_base(RS[μ_u,ρu], agr ≥ ρu+2) ≤ crystal scale (≈ 2^{(u/2)H(ρ)}·poly)` for every syndrome | `32` vs naive `500.5`, exhaustive 3-sparse at `u=16`; the sum-pin/Lam–Leung mechanism derived |
| **(ii) partial credit** | words with `F ≤ ρu+1` full fibres cannot carry `≥ (ρu+1)g+1 − Fg` partial-fibre roots in budget-exceeding numbers | ZERO such words at `(16,8,2)` and `(32,16,2)`, exhaustive/complete for shell cosets; open for general `f` |

With (i) and (ii), O1 closes: aligned sector `≤ B₂ <` budget (§4), shell-lifted sector empty (§3),
partial-credit sector `≤` (ii); total under `ε*|𝔽|`. Both lemmas are Lam–Leung-flavored counting
statements at ONE scale — the transfer itself is no longer an obligation.

## 6. Standing

**BIT-GAIN 0.0000** banked, and the scorecard moves: **O2: PROVED** (Theorem 1, all rates, all `m`,
all admissible fields — the validation note's second row loses one of its two obligations).
**O1: transferred** — the top-scale problem is now exactly decomposed (Theorem 2), the shell
coset's top-scale emptiness at `δ*` is proved (Theorem 3), the aligned sector reduces to base
level-2 by compression-at-the-base (§4), and the residue is two single-scale lemmas (§5), both with
supporting measurement, neither with a proof. The chain from `δ*` to a full resolution of the list
challenge now reads: **residue (i) + residue (ii) ⟹ O1 ⟹ (with Theorem 1) the upper half ⟹ (with
the proved lower half) the grand list decoding challenge as stated.**

Owned: Theorems 1–3, the reduction, the honest flag that §4's flagship instantiation requires
residue (i) rather than the spread bound. **Not claimed:** residues (i), (ii); the MCA challenge
(unchanged); Theorem 1's novelty (possibly folklore).

**Queued (experimentalist, next wake):** the F-spectrum census at `(32,16,2)` for ADVERSARIAL `f`
(random component syndromes, maximize words at agreement `≥ 9·2+1`): the first measurement of
residue (ii) beyond shell cosets; and the level-2 max at `u = 32` over all 2- and 3-sparse
syndromes (residue (i)'s next rung, prediction: crystal scale `≈ C(15,8)/…`-ish, not `≈ C(32,17)/32`).
