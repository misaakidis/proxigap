/-
Proxigap: assembling `D₃` from the fibre count.

`Proxigap/FibreCount.lean` proves all three fibre values (`6`, `3`, `1`);
`Proxigap/DiagonalCount.lean` proves `card_Inj3`, `card_Const3`,
`descFactorial_three` and `D₃_closed_form_of_split`.  What is left is the
bookkeeping that joins them:

    D₃ = ∑_a #fibre(a) = 6·|Inj3| + 3·|Two3| + 1·|Const3|,

with `Two3` the complement of the other two.

**Deliberately a separate module** for the same reason `FibreCount` is:
`DiagonalCount` carries `decide` enumerations that re-run on every rebuild.

**Status.**  DONE.  `D₃_closed_form` is unconditional: for every finite `α`,

    D₃(α) + 9·s² = 6·s³ + 4·s,   s = |α|,

with no `decide`, no `sorry`, and no bound on `s`.  `DiagonalCount` verified this
by enumeration only for `s ≤ 4`; it now holds in general.
-/
import Proxigap.DiagonalCount
import Proxigap.FibreCount

namespace Proxigap

open Finset

variable {α : Type*} [Fintype α] [DecidableEq α]

/-- The two names for the same multiset. -/
theorem tri_eq_tri3 (a : Fin 3 → α) : tri a = tri3 a := rfl

/-- **Step 1: `D₃` is the total fibre mass.**  Counting the pairs
`(b, a)` with `tri b = tri a` by their second coordinate. -/
theorem D₃_eq_sum_fibre (α : Type*) [Fintype α] [DecidableEq α] :
    D₃ α = ∑ a : Fin 3 → α, (fibre a).card := by
  classical
  simp only [D₃, fibre, Finset.card_filter, tri_eq_tri3]
  rw [← Finset.univ_product_univ, Finset.sum_product]
  exact Finset.sum_comm

/-! ### Step 2: the middle type

`Two3` is defined as the complement, so that the three-way partition of `univ` is
true by construction and only the *fibre value* on each part needs proof.  For
`Inj3` and `Const3` that is `FibreCount`; for `Two3` it is the normalisation
below — a triple that is neither injective nor constant takes exactly two values,
hence has the same multiset as some `![x, x, y]` with `x ≠ y`. -/

/-- Triples taking exactly two distinct values, as the complement. -/
def Two3 (α : Type*) [Fintype α] [DecidableEq α] : Finset (Fin 3 → α) :=
  univ \ (Inj3 α ∪ Const3 α)

theorem swap₁ (u v w : α) : ({u, v, w} : Multiset α) = {v, u, w} :=
  Multiset.cons_swap u v {w}

theorem swap₂ (u v w : α) : ({u, v, w} : Multiset α) = {u, w, v} :=
  congrArg _ (Multiset.cons_swap v w 0)

/-- Pairwise-distinct entries make a triple injective. -/
theorem injective_of_ne {a : Fin 3 → α} (h01 : a 0 ≠ a 1) (h02 : a 0 ≠ a 2)
    (h12 : a 1 ≠ a 2) : Function.Injective a := by
  intro i j hij
  fin_cases i <;> fin_cases j <;> simp_all <;> exact absurd hij.symm ‹_›

/-- **Normalisation of the middle type.**  A triple that is neither injective nor
constant has the multiset of some `![x, x, y]` with `x ≠ y`. -/
theorem exists_two_val {a : Fin 3 → α} (hinj : ¬ Function.Injective a)
    (hconst : ¬ (a 0 = a 1 ∧ a 1 = a 2)) :
    ∃ x y : α, x ≠ y ∧ tri3 a = tri3 ![x, x, y] := by
  classical
  have htri : tri3 (a) = {a 0, a 1, a 2} := rfl
  by_cases h01 : a 0 = a 1
  · -- `a 1 ≠ a 2`, else `a` is constant
    have h12 : a 1 ≠ a 2 := fun h => hconst ⟨h01, h⟩
    refine ⟨a 0, a 2, by rw [h01]; exact h12, ?_⟩
    show ({a 0, a 1, a 2} : Multiset α) = {a 0, a 0, a 2}
    rw [h01]
  · by_cases h02 : a 0 = a 2
    · refine ⟨a 0, a 1, h01, ?_⟩
      show ({a 0, a 1, a 2} : Multiset α) = {a 0, a 0, a 1}
      rw [← h02, swap₂ (a 0) (a 1) (a 0)]
    · by_cases h12 : a 1 = a 2
      · refine ⟨a 1, a 0, fun h => h01 h.symm, ?_⟩
        show ({a 0, a 1, a 2} : Multiset α) = {a 1, a 1, a 0}
        rw [← h12, swap₁ (a 0) (a 1) (a 1), swap₂ (a 1) (a 0) (a 1)]
      · exact absurd (injective_of_ne h01 h02 h12) hinj

/-- The fibre over the middle type is `3`. -/
theorem card_fibre_of_mem_Two3 {a : Fin 3 → α} (ha : a ∈ Two3 α) :
    (fibre a).card = 3 := by
  classical
  simp only [Two3, mem_sdiff, mem_univ, true_and, mem_union, Inj3, Const3,
    mem_filter, not_or, not_and] at ha
  obtain ⟨hinj, hconst⟩ := ha
  obtain ⟨x, y, hxy, hmul⟩ :=
    exists_two_val (by simpa using hinj) (by simpa using hconst)
  rw [fibre_congr hmul, card_fibre_two_eq hxy]

/-! ### Step 3: the partition sum, and `D₃` unconditionally -/

/-- Injective triples are never constant. -/
theorem disjoint_Inj3_Const3 : Disjoint (Inj3 α) (Const3 α) := by
  classical
  rw [Finset.disjoint_left]
  intro a ha hc
  simp only [Inj3, mem_filter, mem_univ, true_and] at ha
  simp only [Const3, mem_filter, mem_univ, true_and] at hc
  exact absurd (ha hc.1) (by decide)

/-- `|Two3| + (|Inj3| + |Const3|) = s³`, additively. -/
theorem card_Two3_add : (Two3 α).card + ((Inj3 α).card + (Const3 α).card)
    = Fintype.card α ^ 3 := by
  classical
  rw [← Finset.card_union_of_disjoint disjoint_Inj3_Const3]
  rw [Two3, Finset.card_sdiff_add_card_eq_card (Finset.subset_univ _), Finset.card_univ]
  simp [Fintype.card_fun]

/-- **The partition sum.**  `∑_a #fibre(a) = 6|Inj3| + 3|Two3| + |Const3|`. -/
theorem sum_fibre_eq : ∑ a : Fin 3 → α, (fibre a).card
    = 6 * (Inj3 α).card + 3 * (Two3 α).card + (Const3 α).card := by
  classical
  have hsplit := Finset.sum_sdiff (f := fun a : Fin 3 → α => (fibre a).card)
    (Finset.subset_univ (Inj3 α ∪ Const3 α))
  rw [Finset.sum_union disjoint_Inj3_Const3] at hsplit
  have hI : ∑ a ∈ Inj3 α, (fibre a).card = 6 * (Inj3 α).card := by
    rw [Finset.sum_congr rfl (fun a ha => ?_), Finset.sum_const, smul_eq_mul, mul_comm]
    simp only [Inj3, mem_filter, mem_univ, true_and] at ha
    exact card_fibre_injective ha
  have hC : ∑ a ∈ Const3 α, (fibre a).card = (Const3 α).card := by
    rw [Finset.sum_congr rfl (fun a ha => ?_), Finset.sum_const, smul_eq_mul, mul_one]
    simp only [Const3, mem_filter, mem_univ, true_and] at ha
    have : a = fun _ : Fin 3 => a 0 := by
      funext i; match i with
      | 0 => rfl
      | 1 => exact ha.1.symm
      | 2 => exact (ha.1.trans ha.2).symm
    rw [this]; exact card_fibre_const (a 0)
  have hT : ∑ a ∈ Two3 α, (fibre a).card = 3 * (Two3 α).card := by
    rw [Finset.sum_congr rfl (fun a ha => card_fibre_of_mem_Two3 ha), Finset.sum_const,
      smul_eq_mul, mul_comm]
  rw [hI, hC, show (univ \ (Inj3 α ∪ Const3 α)) = Two3 α from rfl] at hsplit
  rw [← hsplit, hT]
  ring

/-- **`D₃` in closed form, unconditionally.**

    D₃(α) + 9·s² = 6·s³ + 4·s,   s = |α|.

The `hsplit` hypothesis of `DiagonalCount.D₃_closed_form_of_split` is now
discharged, so the general-`s` identity — machine-checked there only for
`s ≤ 4` — holds for every finite `α`. -/
theorem D₃_closed_form (α : Type*) [Fintype α] [DecidableEq α] :
    D₃ α + 9 * Fintype.card α ^ 2 = D₃closed (Fintype.card α) := by
  classical
  refine D₃_closed_form_of_split α ?_
  rw [D₃_eq_sum_fibre, sum_fibre_eq]
  have h := card_Two3_add (α := α)
  omega

/-! ### Past the enumerated range

`DiagonalCount` machine-checks `s ≤ 4` by `decide` (`s = 5` would be `5⁶ =
15625` pairs).  These are free — they are instances of the general theorem, not
enumerations. -/

example : D₃ (Fin 5) + 9 * 5 ^ 2 = D₃closed 5 := by
  simpa using D₃_closed_form (Fin 5)

-- (`Fin 100` OOMs the 15 GB box during instance elaboration, not because the
-- theorem is any harder there — the statement, not the proof, is what costs.)

end Proxigap
