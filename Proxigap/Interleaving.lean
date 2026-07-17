/-
Proxigap: the effect of interleaving on list size (elementary transfer).

The Grand Challenges are about the *interleaved* code `C^{≡m}` (Def. 2.9),
so its list-decoding behaviour, not just the base code's, is what the
protocol needs.  This module proves the elementary transfer

    `Λ(C^{≡m}, δ) ≤ Λ(C, δ)^m`

— each row of an interleaved codeword within `δ` of a word is itself within
`δ` of the corresponding row (the interleaved distance dominates every row
distance), so the interleaved list injects into the product of the `m` row
lists.

**Scope (honest).**  This is the *easy* exponent-`m` bound only.  For the
parameter-card safe verdict below Johnson, `Proxigap.ParameterCard` already
gives the stronger fact that `Λ(C^{≡m}, δ)` obeys the *same* Johnson
constant as the base code (independent of `m`), because `C^{≡m}` inherits
the MDS minimum distance of `C` — so this module is the elementary
combinatorial transfer, not the load-bearing safe-side theorem.  The
content of GGR11 / Lemma 2.10 of [ABF26] (exponent independent of `m` via a
covering argument, for general codes) remains a harder open direction the
authors flag in §7; we do not claim it here.
-/
import Proxigap.Code

namespace Proxigap

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {α : Type*} [DecidableEq α] [Fintype α]

omit [DecidableEq ι] [Fintype α] in
/-- **Row domination.**  The interleaved (columnwise) distance dominates the
distance of every row: if the `j`-th components of two interleaved words
differ at coordinate `i`, the whole columns differ there.

Named apart from `ParameterCard.relDist_row_le` (same idea, RS/MDS setting). -/
theorem relDist_row_le_of_interleave {m : ℕ} (f c : ι → Fin m → α) (j : Fin m) :
    relDist (fun i => f i j) (fun i => c i j) ≤ relDist f c := by
  rw [relDist_eq_div, relDist_eq_div]
  have hcard : (univ.filter fun i => f i j ≠ c i j).card
      ≤ (univ.filter fun i => f i ≠ c i).card := by
    apply Finset.card_le_card
    intro i hi
    simp only [Finset.mem_filter, mem_univ, true_and] at hi ⊢
    exact fun h => hi (congrFun h j)
  rw [div_eq_mul_inv, div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hcard) (by positivity)

omit [DecidableEq ι] in
/-- **Interleaving raises the list bound to the `m`-th power.**  If the base
code `C` has list size `≤ L` at radius `δ`, then the `m`-interleaved code
`C^{≡m}` has list size `≤ L^m`. -/
theorem interleave_listBound (C : Set (ι → α)) (δ : ℚ) (L m : ℕ)
    (hC : ListBoundLE C δ L) : ListBoundLE (interleave C m) δ (L ^ m) := by
  classical
  intro f
  -- the m row lists
  set R : Fin m → Set (ι → α) :=
    fun j => {g | g ∈ C ∧ relDist (fun i => f i j) g ≤ δ} with hR
  have hRfin : ∀ j, (R j).Finite := fun j => Set.toFinite _
  have hRcard : ∀ j, (R j).ncard ≤ L := fun j => hC (fun i => f i j)
  -- the interleaved list as a set
  set A : Set (ι → Fin m → α) :=
    {c | (∀ j, (fun i => c i j) ∈ C) ∧ relDist f c ≤ δ} with hA
  have hAeq : listSize (interleave C m) δ f = A.ncard := by
    rw [listSize, hA]
    rfl
  rw [hAeq]
  -- swap the two arguments: (ι → Fin m → α) ≃ (Fin m → ι → α)
  set e : (ι → Fin m → α) ≃ (Fin m → ι → α) :=
    Equiv.piComm (fun (_ : ι) (_ : Fin m) => α) with he
  -- e maps A into the product of the row lists
  have hsub : e '' A ⊆ Set.univ.pi R := by
    rintro g ⟨c, hc, rfl⟩
    rw [Set.mem_univ_pi]
    intro j
    exact ⟨hc.1 j, le_trans (relDist_row_le_of_interleave f c j) hc.2⟩
  -- count: A.ncard = (e '' A).ncard ≤ (pi).ncard ≤ L^m
  have h1 : A.ncard = (e '' A).ncard := (Set.ncard_image_of_injective A e.injective).symm
  have h2 : (e '' A).ncard ≤ (Set.univ.pi R).ncard :=
    Set.ncard_le_ncard hsub (Set.toFinite _)
  have h3 : (Set.univ.pi R).ncard ≤ L ^ m := by
    have henc : (Set.univ.pi R).encard = ∏ j : Fin m, (R j).encard :=
      Set.encard_pi_eq_prod_encard
    have hle : (Set.univ.pi R).encard ≤ ((L ^ m : ℕ) : ℕ∞) := by
      rw [henc]
      calc ∏ j : Fin m, (R j).encard
          ≤ ∏ _j : Fin m, (L : ℕ∞) := by
            refine Finset.prod_le_prod' fun j _ => ?_
            rw [(hRfin j).encard_eq_coe_toFinset_card,
              ← Set.ncard_eq_toFinset_card (R j) (hRfin j)]
            exact_mod_cast hRcard j
        _ = ((L ^ m : ℕ) : ℕ∞) := by
            rw [Finset.prod_const, Finset.card_univ, Fintype.card_fin, ← Nat.cast_pow]
    calc (Set.univ.pi R).ncard = (Set.univ.pi R).encard.toNat := Set.ncard_def _
      _ ≤ ((L ^ m : ℕ) : ℕ∞).toNat := ENat.toNat_le_toNat hle (by simp)
      _ = L ^ m := ENat.toNat_coe (L ^ m)
  rw [h1]; exact le_trans h2 h3

end Proxigap
