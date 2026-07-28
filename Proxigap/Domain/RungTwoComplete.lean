/-
# Proxigap.Domain.RungTwoComplete — the complete rung-2 witness space, and the
# conditional positive theorem at `μ₁₆`

`ROUTES.md` §R2.10 repairs the completeness gap `RungTwo.lean` found in §R2.9.
This module formalizes the repair and closes the loop between the running
`n' = 16` enumeration and a positive theorem.

## The share-vector witness

Let `Dᵢ` be the actual disagreement sets of a rung-2 violation, with arbitrary
overlaps.  Put

```text
        Aᵢ = Dᵢ ∖ (Dⱼ ∪ D_k)      (private parts, pairwise disjoint, aᵢ = |Aᵢ|)
        U  = D₁ ∪ D₂ ∪ D₃ ,   W = μ_{n'} ∖ U ,   s = |U| − Σaᵢ .
```

The key Finset identity is `μ_{n'} ∖ (Dᵢ ∪ Dⱼ) = W ⊔ A_k`
(`sdiff_pair_eq`), so `σ_W` is a common factor of all three
`Qᵢⱼ` and divides out:

```text
        σ_{A₁}P₁ + σ_{A₂}P₂ + σ_{A₃}P₃ = 0 ,      deg(σ_W σ_{Aᵢ} Pᵢ) < k .
```

That last inequality is R2.10's per-index budget `dᵢ = k − |W| − aᵢ`, written
**without truncated subtraction** — which is the form the proof actually uses and
the form a certificate can carry.

**R2.10's two budget formulas agree — verified** (`share_budget_eq`):
`k − |W| − aᵢ = k − n' + Σa + s − aᵢ` because `|W| = n' − Σa − s`, and with
`aᵢ = j − sᵢⱼ − sᵢ_k − s₁₂₃` at maximal patterns this collapses to
`dᵢ = d₀ − s_{jk} − s₁₂₃`, `d₀ = 2j − (n'−k)`.  The excess is
`E = 2(n'−k) − 2s − Σa = 2(n'−k) − 3j + s₁₂₃` (`share_excess_eq`).

## What is proved here

| direction | statement | status |
|---|---|---|
| **forward / completeness** | `Smooth.exists_shareWitness_of_violation` | **proved, no side conditions** |
| conditional positive theorem | `Smooth.listSize_le_two_of_noShareSyzygy` | **proved** |
| `μ₁₆` instantiation | `Smooth.rung2_mu16_of_noShareSyzygy` | **proved** |
| type enumeration | `mem_shareVectors16`, `shareTypes16_sizes` | **proved (case split)** |
| backward for share vectors | see "What is *not* proved" | **not formalized** |

The forward direction is the prize: **any rung-2 violation yields a share-vector
witness**, with no hypothesis whatsoever.  Contrapositively, if no share-vector
witness exists then rung 2 holds — which is exactly "clean run ⟹ theorem",
`Smooth.listSize_le_two_of_noShareSyzygy`, instantiated at `μ₁₆` by
`Smooth.rung2_mu16_of_noShareSyzygy`.

## An imprecision in R2.10 **[reported]**

R2.10 says the backward direction needs the share vector: "choose the `s` shared
positions and `W` anywhere compatible".  Formalizing shows the share data plays
**no role in the certificate**.  The backward construction only needs the private
parts and `W`: setting `f = cᵢ` off `Aᵢ` already gives three codewords at radius
`max aᵢ / n' ≤ j/n'`, so `RungTwo.three_le_listSize_of_witness` (with per-index
sizes) is the whole of it.  The shares are bookkeeping for the *enumeration* —
they constrain which `(aᵢ, dᵢ)` combinations can arise — not for the certificate.
So the correct billing is:

* `Aᵢ`, `W`, `Pᵢ`, degrees, syzygy — **certificate data** (both directions);
* `s₁₂, s₁₃, s₂₃, s₁₂₃` — **enumeration data only** (forward/completeness).

This matters operationally: the engine does not need to record share vectors in
its output certificates, only the private parts.

## What is *not* proved

The backward direction for the *share-vector* structure — i.e. that every
admissible `(aᵢ, dᵢ)` type is realized by an actual violation — is not
formalized.  `RungTwo.three_le_listSize_of_witness` covers the `s = 0` stratum
(equal sizes `aᵢ = j`, single budget `d`), which R2.10 correctly identifies as
the stratum where R2.9 was already complete.  The general backward direction
needs the four share sets laid down explicitly and is a construction, not a
consequence of what is here; it is *not* needed for the positive theorem, which
runs entirely on the forward direction.

corpus: `ROUTES.md` §R2.9, §R2.10.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.RungTwo

namespace Proxigap.Domain

open Finset Polynomial

/-! ## 1. The share-vector arithmetic (R2.10's table, verified)

**These are `ℤ`-identities, not `ℕ`-identities.**  R2.10 writes the budget as
`dᵢ = k − n' + Σa + s − aᵢ`; in `ℕ` the prefix `k − n'` truncates to `0`
(always, since `k < n'`) and the formula is false.  Over `ℤ` it is exact.  The
witness structure below therefore carries the budget in the truncation-free form
`deg (σ_W σ_{Aᵢ} Pᵢ) < k` rather than as a subtraction. -/

/-- **R2.10's two budget formulas agree** (over `ℤ`), given `|W| + Σa + s = n'`. -/
theorem share_budget_eq (n' k a₁ a₂ a₃ s w : ℤ)
    (hw : w + (a₁ + a₂ + a₃ + s) = n') :
    k - w - a₁ = k - n' + (a₁ + a₂ + a₃) + s - a₁ := by omega

/-- The collapsed form `dᵢ = d₀ − s_{jk} − s₁₂₃`, `d₀ = 2j − (n'−k)`, using
`aᵢ = j − sᵢⱼ − sᵢ_k − s₁₂₃`.  A ring identity. -/
theorem share_budget_collapse (n' k j s₁₂ s₁₃ s₂₃ s₁₂₃ : ℤ) :
    (k - n' + ((j - (s₁₂ + s₁₃ + s₁₂₃)) + (j - (s₁₂ + s₂₃ + s₁₂₃))
        + (j - (s₁₃ + s₂₃ + s₁₂₃))) + (s₁₂ + s₁₃ + s₂₃ + s₁₂₃))
        - (j - (s₁₂ + s₁₃ + s₁₂₃))
      = (2 * j - (n' - k)) - s₂₃ - s₁₂₃ := by ring

/-- The excess in share coordinates: `E = 2(n'−k) − 2s − Σa = 2(n'−k) − 3j + s₁₂₃`. -/
theorem share_excess_eq (n' k j s₁₂ s₁₃ s₂₃ s₁₂₃ : ℤ) :
    2 * (n' - k) - 2 * (s₁₂ + s₁₃ + s₂₃ + s₁₂₃)
        - ((j - (s₁₂ + s₁₃ + s₁₂₃)) + (j - (s₁₂ + s₂₃ + s₁₂₃))
            + (j - (s₁₃ + s₂₃ + s₁₂₃)))
      = 2 * (n' - k) - 3 * j + s₁₂₃ := by ring

/-! ### The `n' = 16` type enumeration

`n' = 16`, `k = 8`, `j = 5`, so `d₀ = 2j − (n'−k) = 2` and the budget condition
`dᵢ ≥ 1` reads `s_{jk} + s₁₂₃ ≤ 1` for each `i`.  That leaves **exactly nine
ordered share vectors, five up to `S₃`** — R2.10's table. -/

/-- The nine admissible share vectors `(s₁₂, s₁₃, s₂₃, s₁₂₃)` at `n' = 16`. -/
def shareVectors16 : Finset (ℕ × ℕ × ℕ × ℕ) :=
  {(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0),
   (1, 1, 0, 0), (1, 0, 1, 0), (0, 1, 1, 0), (1, 1, 1, 0), (0, 0, 0, 1)}

/-- **The enumeration is complete**: every share vector meeting the three budget
conditions is one of the nine (five up to `S₃`). -/
theorem mem_shareVectors16 (s₁₂ s₁₃ s₂₃ s₁₂₃ : ℕ)
    (h₁ : s₂₃ + s₁₂₃ ≤ 1) (h₂ : s₁₃ + s₁₂₃ ≤ 1) (h₃ : s₁₂ + s₁₂₃ ≤ 1) :
    (s₁₂, s₁₃, s₂₃, s₁₂₃) ∈ shareVectors16 := by
  have b₁ : s₁₂ ≤ 1 := by omega
  have b₂ : s₁₃ ≤ 1 := by omega
  have b₃ : s₂₃ ≤ 1 := by omega
  have b₄ : s₁₂₃ ≤ 1 := by omega
  interval_cases s₁₂ <;> interval_cases s₁₃ <;> interval_cases s₂₃ <;>
    interval_cases s₁₂₃ <;> simp_all [shareVectors16]

/-- **The five types, with sizes and budgets** — R2.10's table, computed at
`j = 5`, `d₀ = 2`: `(a₁,a₂,a₃)` and `(d₁,d₂,d₃)` for each representative. -/
theorem shareTypes16_sizes :
    ((5 : ℕ) - 0, (5 : ℕ) - 0, (5 : ℕ) - 0) = ((5 : ℕ), 5, 5) ∧
      ((2 : ℕ) - 0, (2 : ℕ) - 0, (2 : ℕ) - 0) = ((2 : ℕ), 2, 2) ∧
    ((5 : ℕ) - 0, (5 : ℕ) - 1, (5 : ℕ) - 1) = ((5 : ℕ), 4, 4) ∧
      ((2 : ℕ) - 1, (2 : ℕ) - 0, (2 : ℕ) - 0) = ((1 : ℕ), 2, 2) ∧
    ((5 : ℕ) - 1, (5 : ℕ) - 1, (5 : ℕ) - 1) = ((4 : ℕ), 4, 4) ∧
      ((2 : ℕ) - 1, (2 : ℕ) - 1, (2 : ℕ) - 1) = ((1 : ℕ), 1, 1) ∧
    ((5 : ℕ) - 1, (5 : ℕ) - 1, (5 : ℕ) - 2) = ((4 : ℕ), 4, 3) ∧
      ((2 : ℕ) - 1, (2 : ℕ) - 1, (2 : ℕ) - 0) = ((1 : ℕ), 1, 2) ∧
    ((5 : ℕ) - 2, (5 : ℕ) - 2, (5 : ℕ) - 2) = ((3 : ℕ), 3, 3) ∧
      ((2 : ℕ) - 1, (2 : ℕ) - 1, (2 : ℕ) - 1) = ((1 : ℕ), 1, 1) := by
  refine ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

/-! ## 2. The Finset and locator identities the division needs -/

section Identities

variable {F : Type*} [Field F] [DecidableEq F]

/-- The locator of a disjoint union factors. -/
theorem locator_union_of_disjoint {A B : Finset F} (h : Disjoint A B) :
    Proxigap.locator (A ∪ B) = Proxigap.locator A * Proxigap.locator B := by
  classical
  rw [Proxigap.locator, Proxigap.locator, Proxigap.locator, Finset.prod_union h]

omit [Field F] in
/-- **The key identity**: `μ ∖ (X ∪ Y) = W ⊔ (Z's private part)`. -/
theorem sdiff_pair_eq (P X Y Z : Finset F) :
    P \ (X ∪ Y) = (P \ (X ∪ Y ∪ Z)) ∪ ((Z \ (X ∪ Y)) ∩ P) := by
  ext x
  simp only [Finset.mem_sdiff, Finset.mem_union, Finset.mem_inter]
  tauto

omit [Field F] in
/-- `W` is disjoint from every private part. -/
theorem disjoint_rest_private (P X Y Z : Finset F) :
    Disjoint (P \ (X ∪ Y ∪ Z)) ((Z \ (X ∪ Y)) ∩ P) := by
  rw [Finset.disjoint_left]
  intro x hx hx'
  simp only [Finset.mem_sdiff, Finset.mem_union, Finset.mem_inter] at hx hx'
  tauto

end Identities

/-! ## 3. The share-vector witness, and completeness -/

section Share

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **The share-vector witness.**  R2.10's complete certificate class: the private
parts `Aᵢ`, the rest `W`, and the cofactors `Pᵢ`.

The per-index budget `dᵢ = k − |W| − aᵢ` is carried as
`deg (σ_W · σ_{Aᵢ} · Pᵢ) < k` — truncation-free, and exactly the condition "the
reconstructed `Qᵢⱼ` is a legitimate difference of codewords".

Note what is **absent**: the share counts `s₁₂, s₁₃, s₂₃, s₁₂₃`.  They constrain
which types arise (§1) but are not certificate data — see the module docstring. -/
structure ShareWitness (P : Finset F) (k j : ℕ) where
  /-- First private part. -/
  A₁ : Finset F
  /-- Second private part. -/
  A₂ : Finset F
  /-- Third private part. -/
  A₃ : Finset F
  /-- The untouched rest `W = μ ∖ (D₁∪D₂∪D₃)`. -/
  W : Finset F
  subA₁ : A₁ ⊆ P
  subA₂ : A₂ ⊆ P
  subA₃ : A₃ ⊆ P
  subW : W ⊆ P
  disjA₁₂ : Disjoint A₁ A₂
  disjA₁₃ : Disjoint A₁ A₃
  disjA₂₃ : Disjoint A₂ A₃
  disjWA₁ : Disjoint W A₁
  disjWA₂ : Disjoint W A₂
  disjWA₃ : Disjoint W A₃
  cardA₁ : A₁.card ≤ j
  cardA₂ : A₂.card ≤ j
  cardA₃ : A₃.card ≤ j
  /-- First cofactor. -/
  P₁ : Polynomial F
  /-- Second cofactor. -/
  P₂ : Polynomial F
  /-- Third cofactor. -/
  P₃ : Polynomial F
  ne₁ : P₁ ≠ 0
  ne₂ : P₂ ≠ 0
  ne₃ : P₃ ≠ 0
  deg₁ : (Proxigap.locator W * Proxigap.locator A₁ * P₁).degree < (k : WithBot ℕ)
  deg₂ : (Proxigap.locator W * Proxigap.locator A₂ * P₂).degree < (k : WithBot ℕ)
  deg₃ : (Proxigap.locator W * Proxigap.locator A₃ * P₃).degree < (k : WithBot ℕ)
  syzygy : Proxigap.locator A₁ * P₁ + Proxigap.locator A₂ * P₂
    + Proxigap.locator A₃ * P₃ = 0

namespace Smooth

variable (D : Smooth F)

omit [Fintype F] in
/-- **COMPLETENESS.**  Every rung-2 violation yields a share-vector witness, with
no side conditions.  This is R2.10's division chain: `σ_W` is a common factor of
the three differences and cancels, leaving the syzygy on the private parts. -/
theorem exists_shareWitness_of_violation {k j : ℕ} (f c₁ c₂ c₃ : ↥D.pts → F)
    (hm₁ : c₁ ∈ Proxigap.RSCode F D.pts k) (hm₂ : c₂ ∈ Proxigap.RSCode F D.pts k)
    (hm₃ : c₃ ∈ Proxigap.RSCode F D.pts k)
    (h₁₂ : c₁ ≠ c₂) (h₂₃ : c₂ ≠ c₃) (h₃₁ : c₃ ≠ c₁)
    (hd₁ : Proxigap.relDist f c₁ ≤ (j : ℚ) / (D.n : ℚ))
    (hd₂ : Proxigap.relDist f c₂ ≤ (j : ℚ) / (D.n : ℚ))
    (hd₃ : Proxigap.relDist f c₃ ≤ (j : ℚ) / (D.n : ℚ)) :
    Nonempty (ShareWitness D.pts k j) := by
  classical
  obtain ⟨G⟩ := D.exists_witnessGeneral_of_violation f c₁ c₂ c₃ hm₁ hm₂ hm₃
    h₁₂ h₂₃ h₃₁ hd₁ hd₂ hd₃
  set W : Finset F := D.pts \ (G.D₁ ∪ G.D₂ ∪ G.D₃) with hW
  set A₁ : Finset F := (G.D₁ \ (G.D₂ ∪ G.D₃)) ∩ D.pts with hA₁
  set A₂ : Finset F := (G.D₂ \ (G.D₁ ∪ G.D₃)) ∩ D.pts with hA₂
  set A₃ : Finset F := (G.D₃ \ (G.D₁ ∪ G.D₂)) ∩ D.pts with hA₃
  have hs₁₂ : D.pts \ (G.D₁ ∪ G.D₂) = W ∪ A₃ := by
    rw [hW, hA₃]; ext x
    simp only [Finset.mem_sdiff, Finset.mem_union, Finset.mem_inter]; tauto
  have hs₂₃ : D.pts \ (G.D₂ ∪ G.D₃) = W ∪ A₁ := by
    rw [hW, hA₁]; ext x
    simp only [Finset.mem_sdiff, Finset.mem_union, Finset.mem_inter]; tauto
  have hs₃₁ : D.pts \ (G.D₃ ∪ G.D₁) = W ∪ A₂ := by
    rw [hW, hA₂]; ext x
    simp only [Finset.mem_sdiff, Finset.mem_union, Finset.mem_inter]; tauto
  have hdW₁ : Disjoint W A₁ := by
    rw [Finset.disjoint_left]; intro x hx hx'
    rw [hW, Finset.mem_sdiff] at hx
    rw [hA₁, Finset.mem_inter, Finset.mem_sdiff] at hx'
    simp only [Finset.mem_union] at hx
    tauto
  have hdW₂ : Disjoint W A₂ := by
    rw [Finset.disjoint_left]; intro x hx hx'
    rw [hW, Finset.mem_sdiff] at hx
    rw [hA₂, Finset.mem_inter, Finset.mem_sdiff] at hx'
    simp only [Finset.mem_union] at hx
    tauto
  have hdW₃ : Disjoint W A₃ := by
    rw [Finset.disjoint_left]; intro x hx hx'
    rw [hW, Finset.mem_sdiff] at hx
    rw [hA₃, Finset.mem_inter, Finset.mem_sdiff] at hx'
    simp only [Finset.mem_union] at hx
    tauto
  obtain ⟨P₃, hP₃⟩ : Proxigap.locator W * Proxigap.locator A₃ ∣ G.Q₁₂ := by
    have hd := G.dvd₁₂
    rwa [hs₁₂, locator_union_of_disjoint hdW₃] at hd
  obtain ⟨P₁, hP₁⟩ : Proxigap.locator W * Proxigap.locator A₁ ∣ G.Q₂₃ := by
    have hd := G.dvd₂₃
    rwa [hs₂₃, locator_union_of_disjoint hdW₁] at hd
  obtain ⟨P₂, hP₂⟩ : Proxigap.locator W * Proxigap.locator A₂ ∣ G.Q₃₁ := by
    have hd := G.dvd₃₁
    rwa [hs₃₁, locator_union_of_disjoint hdW₂] at hd
  have hWne : Proxigap.locator W ≠ 0 := locator_ne_zero _
  have hda₁₂ : Disjoint A₁ A₂ := by
    rw [Finset.disjoint_left]; intro x hx hx'
    rw [hA₁, Finset.mem_inter, Finset.mem_sdiff, Finset.mem_union] at hx
    rw [hA₂, Finset.mem_inter, Finset.mem_sdiff] at hx'
    exact hx.1.2 (Or.inl hx'.1.1)
  have hda₁₃ : Disjoint A₁ A₃ := by
    rw [Finset.disjoint_left]; intro x hx hx'
    rw [hA₁, Finset.mem_inter, Finset.mem_sdiff, Finset.mem_union] at hx
    rw [hA₃, Finset.mem_inter, Finset.mem_sdiff] at hx'
    exact hx.1.2 (Or.inr hx'.1.1)
  have hda₂₃ : Disjoint A₂ A₃ := by
    rw [Finset.disjoint_left]; intro x hx hx'
    rw [hA₂, Finset.mem_inter, Finset.mem_sdiff, Finset.mem_union] at hx
    rw [hA₃, Finset.mem_inter, Finset.mem_sdiff] at hx'
    exact hx.1.2 (Or.inr hx'.1.1)
  have hcard₁ : A₁.card ≤ j :=
    le_trans (Finset.card_le_card (by
      rw [hA₁]; exact le_trans Finset.inter_subset_left Finset.sdiff_subset)) G.card_le₁
  have hcard₂ : A₂.card ≤ j :=
    le_trans (Finset.card_le_card (by
      rw [hA₂]; exact le_trans Finset.inter_subset_left Finset.sdiff_subset)) G.card_le₂
  have hcard₃ : A₃.card ≤ j :=
    le_trans (Finset.card_le_card (by
      rw [hA₃]; exact le_trans Finset.inter_subset_left Finset.sdiff_subset)) G.card_le₃
  have hne₁ : P₁ ≠ 0 := by intro h0; rw [h0, mul_zero] at hP₁; exact G.ne₂₃ hP₁
  have hne₂ : P₂ ≠ 0 := by intro h0; rw [h0, mul_zero] at hP₂; exact G.ne₃₁ hP₂
  have hne₃ : P₃ ≠ 0 := by intro h0; rw [h0, mul_zero] at hP₃; exact G.ne₁₂ hP₃
  have hdeg₁ : (Proxigap.locator W * Proxigap.locator A₁ * P₁).degree < (k : WithBot ℕ) := by
    rw [← hP₁]; exact G.deg₂₃
  have hdeg₂ : (Proxigap.locator W * Proxigap.locator A₂ * P₂).degree < (k : WithBot ℕ) := by
    rw [← hP₂]; exact G.deg₃₁
  have hdeg₃ : (Proxigap.locator W * Proxigap.locator A₃ * P₃).degree < (k : WithBot ℕ) := by
    rw [← hP₃]; exact G.deg₁₂
  have hsyz : Proxigap.locator A₁ * P₁ + Proxigap.locator A₂ * P₂
      + Proxigap.locator A₃ * P₃ = 0 := by
    have hsum : Proxigap.locator W *
        (Proxigap.locator A₁ * P₁ + Proxigap.locator A₂ * P₂
          + Proxigap.locator A₃ * P₃) = 0 := by
      have hz := G.syzygy
      rw [hP₁, hP₂, hP₃] at hz
      linear_combination hz
    exact (mul_eq_zero.mp hsum).resolve_left hWne
  exact ⟨{ A₁ := A₁, A₂ := A₂, A₃ := A₃, W := W
           subA₁ := Finset.inter_subset_right
           subA₂ := Finset.inter_subset_right
           subA₃ := Finset.inter_subset_right
           subW := Finset.sdiff_subset
           disjA₁₂ := hda₁₂, disjA₁₃ := hda₁₃, disjA₂₃ := hda₂₃
           disjWA₁ := hdW₁, disjWA₂ := hdW₂, disjWA₃ := hdW₃
           cardA₁ := hcard₁, cardA₂ := hcard₂, cardA₃ := hcard₃
           P₁ := P₁, P₂ := P₂, P₃ := P₃
           ne₁ := hne₁, ne₂ := hne₂, ne₃ := hne₃
           deg₁ := hdeg₁, deg₂ := hdeg₂, deg₃ := hdeg₃
           syzygy := hsyz }⟩

/-! ## 4. The conditional positive theorem -/

end Smooth

/-- **"No share-vector witness"** — the proposition an exhaustive clean run
establishes.  Finitely many patterns (`Aᵢ, W` are subsets of the `n'`-point
domain); per pattern it is triviality of a kernel, i.e. a rank test. -/
def NoShareSyzygy (P : Finset F) (k j : ℕ) : Prop := IsEmpty (ShareWitness P k j)

namespace Smooth

variable (D : Smooth F)

/-- **CLEAN RUN ⟹ THEOREM.**  If no share-vector witness exists at `(k, j)` then
rung 2 holds at radius `j/n'`: every received word has at most two codewords.

This is what the enumeration is trying to establish, with the finite check
isolated as `NoShareSyzygy` and the certificate format fixed by
`ShareWitness`. -/
theorem listSize_le_two_of_noShareSyzygy {k j : ℕ} (h : NoShareSyzygy D.pts k j)
    (f : ↥D.pts → F) :
    Proxigap.listSize (Proxigap.RSCode F D.pts k) ((j : ℚ) / (D.n : ℚ)) f ≤ 2 := by
  classical
  by_contra hcon
  rw [Nat.not_le, Proxigap.listSize] at hcon
  set S : Set (↥D.pts → F) :=
    {c | c ∈ Proxigap.RSCode F D.pts k ∧
      Proxigap.relDist f c ≤ (j : ℚ) / (D.n : ℚ)} with hS
  have hfin : S.Finite := Set.toFinite _
  have hcardeq : hfin.toFinset.card = S.ncard := by
    rw [← Set.ncard_coe_finset, hfin.coe_toFinset]
  obtain ⟨T, hTsub, hTcard⟩ : ∃ T ⊆ hfin.toFinset, T.card = 3 :=
    Finset.exists_subset_card_eq (by rw [hcardeq]; omega)
  obtain ⟨c₁, c₂, c₃, h₁₂, h₁₃, h₂₃, hT⟩ := Finset.card_eq_three.mp hTcard
  have hmem : ∀ c ∈ ({c₁, c₂, c₃} : Finset (↥D.pts → F)), c ∈ S := by
    intro c hc
    exact hfin.mem_toFinset.mp (hTsub (by rw [hT]; exact hc))
  have m₁ := hmem c₁ (by simp)
  have m₂ := hmem c₂ (by simp)
  have m₃ := hmem c₃ (by simp)
  exact h.false (Classical.choice (D.exists_shareWitness_of_violation f c₁ c₂ c₃
    m₁.1 m₂.1 m₃.1 h₁₂ h₂₃ (Ne.symm h₁₃) m₁.2 m₂.2 m₃.2))

/-- **Rung 2 at `μ₁₆`, conditional on the finite check.**  `n' = 16`, `k = 8`,
`j = 5`: if the enumeration comes back clean, `RS[F, μ₁₆, 8]` is
`(5/16, 2)`-list-decodable.

The hypothesis is exactly what `experiments/rung2_complete_n16.py` decides, and
`mem_shareVectors16` / `shareTypes16_sizes` say the space it must cover is the
five types of R2.10's table. -/
theorem rung2_mu16_of_noShareSyzygy (hv : D.v = 4)
    (h : NoShareSyzygy D.pts 8 5) (f : ↥D.pts → F) :
    Proxigap.listSize (Proxigap.RSCode F D.pts 8) (5 / 16) f ≤ 2 := by
  have hn : D.n = 16 := by rw [Smooth.n, hv]; norm_num
  have hkey := D.listSize_le_two_of_noShareSyzygy h f
  rw [hn] at hkey
  norm_num at hkey
  exact hkey

end Smooth

end Share

end Proxigap.Domain
