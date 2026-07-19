/-
Proxigap: assembling `E_ℂ` from the fibre count.

`Char0Fibre` proves all three fibre values (`720 / 180 / 20`); `Char0Count`
proves the arithmetic (`E_closed_form_of_split`).  What is left is the
bookkeeping, and it differs from `D3Assembly`'s in one way: the natural sum runs
over `y : Fin 3 → Fin h`, but `E_ℂ` counts `x : Fin 6 → Elt h`, and the `6 / 3 /
1` many `y` naming the same multiset must be divided out.

The two observations that make it go:

* `pairMultiset y` depends on `y` only through `triN y` (`pairMultiset_eq_map`),
  so the `y`-side fibres are exactly `FibreCount`'s — already `6 / 3 / 1`;
* the *type* of `x` is intrinsic: `(triN x).dedup.card` is `6`, `4`, `2`
  according as `y` is injective, two-valued, constant.  So the three parts of
  `Balanced` are cut out by a function of `x` alone and are disjoint for free.

**Status.**  DONE.  `E_closed_form` is unconditional: for every `h`,

    (Balanced h).card + 45·s²  =  15·s³ + 40·s,    s = 2h,

with no `sorry` and no bound on `h`.  `notes/char0_E_exact.md` had this as a
numerical fit verified at `s = 4 … 128` and pre-registered at `s = 256`; it is
now a theorem.
-/
import Proxigap.Char0Fibre

namespace Proxigap

open Finset

/-- **`pairMultiset` factors through `triN`.**  Both halves are `triN y` pushed
along a tag, so `pairMultiset` sees `y` only through its multiset. -/
theorem pairMultiset_eq_map {h : ℕ} (y : Fin 3 → Fin h) :
    pairMultiset y = (triN y).map (fun u => (u, true)) + (triN y).map (fun u => (u, false)) := by
  rw [pairMultiset, triN, Multiset.map_map, Multiset.map_map]
  rfl

/-- Hence equal multisets give equal `pairMultiset`s. -/
theorem pairMultiset_congr {h : ℕ} {y y' : Fin 3 → Fin h} (hy : triN y = triN y') :
    pairMultiset y = pairMultiset y' := by
  rw [pairMultiset_eq_map, pairMultiset_eq_map, hy]

/-- The "upper half" retraction: filtering `pairMultiset y` on the tag and
forgetting it returns `triN y`. -/
theorem recover_pairMultiset {h : ℕ} (y : Fin 3 → Fin h) :
    ((pairMultiset y).filter (fun p : Elt h => p.2 = true)).map Prod.fst = triN y := by
  classical
  rw [pairMultiset_eq_map, Multiset.filter_add]
  rw [Multiset.filter_map, Multiset.filter_map]
  simp [Multiset.map_map, Function.comp, Multiset.filter_eq_self, Multiset.filter_eq_nil]

/-- **The converse.**  `pairMultiset` is injective on multisets. -/
theorem triN_eq_of_pairMultiset_eq {h : ℕ} {y y' : Fin 3 → Fin h}
    (hp : pairMultiset y = pairMultiset y') : triN y = triN y' := by
  rw [← recover_pairMultiset y, ← recover_pairMultiset y', hp]

/-! ### The type of `y` is invariant along its multiset

Needed so that the three parts of `Balanced` are disjoint: a given `x` cannot be
produced by an injective `y` and also by a two-valued one. -/

/-- Injectivity is a property of the multiset. -/
theorem injective_iff_nodup_triN {n h : ℕ} {y : Fin n → Fin h} :
    Function.Injective y ↔ (triN y).Nodup := by
  classical
  rw [triN, Multiset.nodup_map_iff_inj_on (Finset.univ (α := Fin n)).nodup]
  constructor
  · intro hy a _ b _ hab; exact hy hab
  · intro hy a b hab; exact hy a (mem_univ a) b (mem_univ b) hab

/-- Hence injectivity transfers along equal multisets. -/
theorem injective_of_triN_eq {n h : ℕ} {y y' : Fin n → Fin h}
    (hy : Function.Injective y) (he : triN y' = triN y) : Function.Injective y' :=
  injective_iff_nodup_triN.mpr (he ▸ injective_iff_nodup_triN.mp hy)

/-- Constancy is too. -/
theorem const_of_triN_eq {h : ℕ} {u : Fin h} {y' : Fin 3 → Fin h}
    (he : triN y' = triN (fun _ : Fin 3 => u)) : y' = fun _ => u := by
  classical
  funext i
  have hmem : y' i ∈ triN (fun _ : Fin 3 => u) := he ▸ entry_mem_triN y' i
  obtain ⟨j, hj⟩ := mem_triN_iff.mp hmem
  exact hj.symm

/-! ### Double counting

`∑_{i ∈ T} |F i| = ∑_x |{i ∈ T : x ∈ F i}|`.  Applied with `F y = fibreOver 6
(pairMultiset y)`, the left side is `720/180/20` times `|T|` and the right side
is `6/3/1` times the number of `x` produced — which is what divides the
overcount out without any `ℕ`-division. -/

theorem sum_card_eq_sum_card_filter {ι κ : Type*} [Fintype ι] [DecidableEq ι]
    [Fintype κ] [DecidableEq κ] (T : Finset ι) (F : ι → Finset κ) :
    ∑ i ∈ T, (F i).card = ∑ x : κ, (T.filter (fun i => x ∈ F i)).card := by
  classical
  have hcard : ∀ i, (F i).card = ∑ x : κ, if x ∈ F i then 1 else 0 := by
    intro i
    rw [← Finset.card_filter, Finset.filter_univ_mem]
  simp only [hcard, Finset.card_filter]
  exact Finset.sum_comm

/-! ### The three parts of `Balanced` -/

open scoped Classical in
/-- The `x` produced by the `y` in a given type class. -/
noncomputable def BalPart {h : ℕ} (T : Finset (Fin 3 → Fin h)) : Finset (Fin 6 → Elt h) :=
  univ.filter (fun x => ∃ y ∈ T, triN x = pairMultiset y)

theorem tri3_eq_triN {h : ℕ} (y : Fin 3 → Fin h) : tri3 y = triN y := tri3_eq_map y

/-- The `y`-side fibre, identified with `FibreCount.fibre`. -/
theorem filter_pairMultiset_eq_fibre {h : ℕ} {x : Fin 6 → Elt h} {y₀ : Fin 3 → Fin h}
    (hy₀ : Function.Injective y₀) (hx : triN x = pairMultiset y₀) :
    ((Inj3 (Fin h)).filter (fun y => triN x = pairMultiset y)) = fibre y₀ := by
  classical
  ext y
  simp only [Inj3, mem_filter, mem_univ, true_and, fibre, tri3_eq_triN]
  constructor
  · rintro ⟨-, hxy⟩
    exact triN_eq_of_pairMultiset_eq (hx ▸ hxy).symm
  · intro hy
    refine ⟨injective_of_triN_eq hy₀ hy, ?_⟩
    rw [hx, pairMultiset_congr hy]

/-- The count is `6` where it is nonzero. -/
theorem card_filter_Inj3 {h : ℕ} (x : Fin 6 → Elt h) :
    (((Inj3 (Fin h)).filter (fun y => triN x = pairMultiset y)).card)
      = if (∃ y ∈ Inj3 (Fin h), triN x = pairMultiset y) then 6 else 0 := by
  classical
  by_cases hex : ∃ y ∈ Inj3 (Fin h), triN x = pairMultiset y
  · obtain ⟨y₀, hy₀T, hx⟩ := hex
    simp only [Inj3, mem_filter, mem_univ, true_and] at hy₀T
    rw [if_pos ⟨y₀, by simp [Inj3, hy₀T], hx⟩,
      filter_pairMultiset_eq_fibre hy₀T hx, card_fibre_injective hy₀T]
  · rw [if_neg hex, Finset.card_eq_zero, Finset.filter_eq_empty_iff]
    intro y hy hxy
    exact hex ⟨y, hy, hxy⟩

/-- **The injective part: `6·|BalPart Inj3| = 720·|Inj3|`.**  No `ℕ`-division:
the `6`-fold overcount is divided out by cancellation, not by `/`. -/
theorem six_mul_card_BalPart_Inj3 (h : ℕ) :
    6 * (BalPart (Inj3 (Fin h))).card = 720 * (Inj3 (Fin h)).card := by
  classical
  have hsum := sum_card_eq_sum_card_filter (Inj3 (Fin h))
    (fun y => fibreOver 6 (pairMultiset y))
  have hL : ∑ y ∈ Inj3 (Fin h), (fibreOver 6 (pairMultiset y)).card
      = 720 * (Inj3 (Fin h)).card := by
    rw [Finset.sum_congr rfl (fun y hy => ?_), Finset.sum_const, smul_eq_mul, mul_comm]
    simp only [Inj3, mem_filter, mem_univ, true_and] at hy
    exact card_fibre_pairMultiset_injective hy
  have hR : ∑ x : Fin 6 → Elt h,
      ((Inj3 (Fin h)).filter (fun y => x ∈ fibreOver 6 (pairMultiset y))).card
      = 6 * (BalPart (Inj3 (Fin h))).card := by
    have hmem : ∀ (x : Fin 6 → Elt h) (y : Fin 3 → Fin h),
        (x ∈ fibreOver 6 (pairMultiset y)) = (triN x = pairMultiset y) := by
      intro x y; simp [mem_fibreOver]
    simp only [hmem, card_filter_Inj3]
    rw [Finset.sum_ite, Finset.sum_const, Finset.sum_const]
    simp [BalPart, mul_comm]
  rw [hL, hR] at hsum
  exact hsum.symm

/-! ### The other two types

Same three steps: the `x`-side fibre (`180` / `20`), the `y`-side fibre
(`3` / `1`), and the double count linking them. -/

/-- Constancy transfers along equal multisets, in both directions. -/
theorem mem_Const3_congr {h : ℕ} {y y' : Fin 3 → Fin h} (he : triN y' = triN y)
    (hy : y ∈ Const3 (Fin h)) : y' ∈ Const3 (Fin h) := by
  classical
  simp only [Const3, mem_filter, mem_univ, true_and] at hy ⊢
  have hyc : y = fun _ : Fin 3 => y 0 := by
    funext i
    match i with
    | 0 => rfl
    | 1 => exact hy.1.symm
    | 2 => exact (hy.1.trans hy.2).symm
  have : y' = fun _ : Fin 3 => y 0 := const_of_triN_eq (by rw [he, ← hyc])
  rw [this]
  exact ⟨rfl, rfl⟩

/-- For `y` of the doubled type, the `x`-side fibre is `180`. -/
theorem card_fibreOver_pairMultiset_of_mem_Two3 {h : ℕ} {y : Fin 3 → Fin h}
    (hy : y ∈ Two3 (Fin h)) : (fibreOver 6 (pairMultiset y)).card = 180 := by
  classical
  simp only [Two3, mem_sdiff, mem_univ, true_and, mem_union, Inj3, Const3,
    mem_filter, not_or, not_and] at hy
  obtain ⟨hinj, hconst⟩ := hy
  obtain ⟨u, v, huv, hmul⟩ :=
    exists_two_val (by simpa using hinj) (by simpa using hconst)
  simp only [tri3_eq_triN] at hmul
  rw [pairMultiset_congr hmul, card_fibre_pairMultiset_two huv]

/-- **The doubled part.** -/
theorem three_mul_card_BalPart_Two3 (h : ℕ) :
    3 * (BalPart (Two3 (Fin h))).card = 180 * (Two3 (Fin h)).card := by
  classical
  have hsum := sum_card_eq_sum_card_filter (Two3 (Fin h))
    (fun y => fibreOver 6 (pairMultiset y))
  have hL : ∑ y ∈ Two3 (Fin h), (fibreOver 6 (pairMultiset y)).card
      = 180 * (Two3 (Fin h)).card := by
    rw [Finset.sum_congr rfl (fun y hy => card_fibreOver_pairMultiset_of_mem_Two3 hy),
      Finset.sum_const, smul_eq_mul, mul_comm]
  have hR : ∑ x : Fin 6 → Elt h,
      ((Two3 (Fin h)).filter (fun y => x ∈ fibreOver 6 (pairMultiset y))).card
      = 3 * (BalPart (Two3 (Fin h))).card := by
    have hcnt : ∀ x : Fin 6 → Elt h,
        ((Two3 (Fin h)).filter (fun y => triN x = pairMultiset y)).card
          = if (∃ y ∈ Two3 (Fin h), triN x = pairMultiset y) then 3 else 0 := by
      intro x
      by_cases hex : ∃ y ∈ Two3 (Fin h), triN x = pairMultiset y
      · obtain ⟨y₀, hy₀T, hx⟩ := hex
        have hset : ((Two3 (Fin h)).filter (fun y => triN x = pairMultiset y)) = fibre y₀ := by
          ext y
          simp only [mem_filter, fibre, mem_univ, true_and, tri3_eq_triN]
          constructor
          · rintro ⟨-, hxy⟩
            exact triN_eq_of_pairMultiset_eq (hx ▸ hxy).symm
          · intro hy
            refine ⟨?_, by rw [hx, pairMultiset_congr hy]⟩
            -- the type transfers: `y` is neither injective nor constant either
            simp only [Two3, mem_sdiff, mem_univ, true_and, mem_union, not_or] at hy₀T ⊢
            refine ⟨fun hc => hy₀T.1 ?_, fun hc => hy₀T.2 ?_⟩
            · simp only [Inj3, mem_filter, mem_univ, true_and] at hc ⊢
              exact injective_of_triN_eq hc hy.symm
            · exact mem_Const3_congr hy.symm hc
        rw [if_pos ⟨y₀, hy₀T, hx⟩, hset, card_fibre_of_mem_Two3 hy₀T]
      · rw [if_neg hex, Finset.card_eq_zero, Finset.filter_eq_empty_iff]
        intro y hy hxy
        exact hex ⟨y, hy, hxy⟩
    have hmem : ∀ (x : Fin 6 → Elt h) (y : Fin 3 → Fin h),
        (x ∈ fibreOver 6 (pairMultiset y)) = (triN x = pairMultiset y) := by
      intro x y; simp [mem_fibreOver]
    simp only [hmem, hcnt]
    rw [Finset.sum_ite, Finset.sum_const, Finset.sum_const]
    simp [BalPart, mul_comm]
  rw [hL, hR] at hsum
  exact hsum.symm

/-- **The tripled part.** -/
theorem one_mul_card_BalPart_Const3 (h : ℕ) :
    (BalPart (Const3 (Fin h))).card = 20 * (Const3 (Fin h)).card := by
  classical
  have hsum := sum_card_eq_sum_card_filter (Const3 (Fin h))
    (fun y => fibreOver 6 (pairMultiset y))
  have hL : ∑ y ∈ Const3 (Fin h), (fibreOver 6 (pairMultiset y)).card
      = 20 * (Const3 (Fin h)).card := by
    rw [Finset.sum_congr rfl (fun y hy => ?_), Finset.sum_const, smul_eq_mul, mul_comm]
    simp only [Const3, mem_filter, mem_univ, true_and] at hy
    have hyc : y = fun _ : Fin 3 => y 0 := by
      funext i
      match i with
      | 0 => rfl
      | 1 => exact hy.1.symm
      | 2 => exact (hy.1.trans hy.2).symm
    rw [hyc]
    exact card_fibre_pairMultiset_const (y 0)
  have hR : ∑ x : Fin 6 → Elt h,
      ((Const3 (Fin h)).filter (fun y => x ∈ fibreOver 6 (pairMultiset y))).card
      = (BalPart (Const3 (Fin h))).card := by
    have hcnt : ∀ x : Fin 6 → Elt h,
        ((Const3 (Fin h)).filter (fun y => triN x = pairMultiset y)).card
          = if (∃ y ∈ Const3 (Fin h), triN x = pairMultiset y) then 1 else 0 := by
      intro x
      by_cases hex : ∃ y ∈ Const3 (Fin h), triN x = pairMultiset y
      · obtain ⟨y₀, hy₀T, hx⟩ := hex
        have hset : ((Const3 (Fin h)).filter (fun y => triN x = pairMultiset y)) = {y₀} := by
          ext y
          simp only [mem_filter, mem_singleton]
          constructor
          · rintro ⟨hyT, hxy⟩
            have he : triN y = triN y₀ := triN_eq_of_pairMultiset_eq (hx ▸ hxy).symm
            simp only [Const3, mem_filter, mem_univ, true_and] at hy₀T
            have hy₀c : y₀ = fun _ : Fin 3 => y₀ 0 := by
              funext i
              match i with
              | 0 => rfl
              | 1 => exact hy₀T.1.symm
              | 2 => exact (hy₀T.1.trans hy₀T.2).symm
            rw [hy₀c]
            exact const_of_triN_eq (by rw [he, ← hy₀c])
          · rintro rfl
            exact ⟨hy₀T, hx⟩
        rw [if_pos ⟨y₀, hy₀T, hx⟩, hset, Finset.card_singleton]
      · rw [if_neg hex, Finset.card_eq_zero, Finset.filter_eq_empty_iff]
        intro y hy hxy
        exact hex ⟨y, hy, hxy⟩
    have hmem : ∀ (x : Fin 6 → Elt h) (y : Fin 3 → Fin h),
        (x ∈ fibreOver 6 (pairMultiset y)) = (triN x = pairMultiset y) := by
      intro x y; simp [mem_fibreOver]
    simp only [hmem, hcnt]
    rw [Finset.sum_ite, Finset.sum_const, Finset.sum_const]
    simp [BalPart]
  rw [hL, hR] at hsum
  exact hsum.symm

/-! ### `Balanced` is the disjoint union of the three parts -/

theorem mem_type_trichotomy {h : ℕ} (y : Fin 3 → Fin h) :
    y ∈ Inj3 (Fin h) ∨ y ∈ Two3 (Fin h) ∨ y ∈ Const3 (Fin h) := by
  classical
  by_cases hu : y ∈ Inj3 (Fin h) ∪ Const3 (Fin h)
  · rcases mem_union.mp hu with h1 | h1
    · exact Or.inl h1
    · exact Or.inr (Or.inr h1)
  · exact Or.inr (Or.inl (mem_sdiff.mpr ⟨mem_univ _, hu⟩))

theorem Balanced_eq_union (h : ℕ) :
    Balanced h = BalPart (Inj3 (Fin h)) ∪ BalPart (Two3 (Fin h)) ∪ BalPart (Const3 (Fin h)) := by
  classical
  ext x
  simp only [Balanced, BalPart, mem_filter, mem_univ, true_and, mem_union]
  constructor
  · rintro ⟨y, hxy⟩
    rcases mem_type_trichotomy y with hy | hy | hy
    · exact Or.inl (Or.inl ⟨y, hy, hxy⟩)
    · exact Or.inl (Or.inr ⟨y, hy, hxy⟩)
    · exact Or.inr ⟨y, hy, hxy⟩
  · rintro ((⟨y, -, hxy⟩ | ⟨y, -, hxy⟩) | ⟨y, -, hxy⟩) <;> exact ⟨y, hxy⟩

/-- Two `BalPart`s meeting forces their index multisets to agree. -/
theorem exists_triN_eq_of_mem_BalPart {h : ℕ} {T T' : Finset (Fin 3 → Fin h)}
    {x : Fin 6 → Elt h} (h1 : x ∈ BalPart T) (h2 : x ∈ BalPart T') :
    ∃ y ∈ T, ∃ y' ∈ T', triN y = triN y' := by
  classical
  simp only [BalPart, mem_filter, mem_univ, true_and] at h1 h2
  obtain ⟨y, hy, hxy⟩ := h1
  obtain ⟨y', hy', hxy'⟩ := h2
  exact ⟨y, hy, y', hy', triN_eq_of_pairMultiset_eq (hxy ▸ hxy')⟩

theorem disjoint_BalPart_Inj_Two (h : ℕ) :
    Disjoint (BalPart (Inj3 (Fin h))) (BalPart (Two3 (Fin h))) := by
  classical
  rw [Finset.disjoint_left]
  intro x h1 h2
  obtain ⟨y, hy, y', hy', he⟩ := exists_triN_eq_of_mem_BalPart h1 h2
  simp only [Inj3, mem_filter, mem_univ, true_and] at hy
  simp only [Two3, mem_sdiff, mem_univ, true_and, mem_union, not_or] at hy'
  refine hy'.1 ?_
  simp only [Inj3, mem_filter, mem_univ, true_and]
  exact injective_of_triN_eq hy he.symm

theorem disjoint_BalPart_union_Const (h : ℕ) :
    Disjoint (BalPart (Inj3 (Fin h)) ∪ BalPart (Two3 (Fin h)))
      (BalPart (Const3 (Fin h))) := by
  classical
  rw [Finset.disjoint_left]
  intro x h1 h2
  rcases mem_union.mp h1 with h1 | h1
  · obtain ⟨y, hy, y', hy', he⟩ := exists_triN_eq_of_mem_BalPart h1 h2
    have : y ∈ Const3 (Fin h) := mem_Const3_congr he hy'
    exact (Finset.disjoint_left.mp (disjoint_Inj3_Const3) hy) this
  · obtain ⟨y, hy, y', hy', he⟩ := exists_triN_eq_of_mem_BalPart h1 h2
    simp only [Two3, mem_sdiff, mem_univ, true_and, mem_union, not_or] at hy
    exact hy.2 (mem_Const3_congr he hy')

/-! ### `E_ℂ`, unconditionally -/

/-- The split `Char0Count.E_closed_form_of_split` asks for. -/
theorem Balanced_split (h : ℕ) :
    (Balanced h).card + 60 * ((Inj3 (Fin h)).card + (Const3 (Fin h)).card)
      = 120 * (Inj3 (Fin h)).card + 60 * h ^ 3 + 20 * (Const3 (Fin h)).card := by
  classical
  have hcard : (Balanced h).card = (BalPart (Inj3 (Fin h))).card
      + (BalPart (Two3 (Fin h))).card + (BalPart (Const3 (Fin h))).card := by
    rw [Balanced_eq_union, Finset.card_union_of_disjoint (disjoint_BalPart_union_Const h),
      Finset.card_union_of_disjoint (disjoint_BalPart_Inj_Two h)]
  have h1 := six_mul_card_BalPart_Inj3 h
  have h2 := three_mul_card_BalPart_Two3 h
  have h3 := one_mul_card_BalPart_Const3 h
  have h4 : (Two3 (Fin h)).card + ((Inj3 (Fin h)).card + (Const3 (Fin h)).card) = h ^ 3 := by
    have := card_Two3_add (α := Fin h)
    simpa using this
  omega

/-- **`E_ℂ` in closed form, unconditionally.**

    E_ℂ(s) + 45·s² = 15·s³ + 40·s,    s = 2h,

i.e. `E_ℂ(s) = 15s³ − 45s² + 40s = 5s(3s² − 9s + 8)`.  Verified numerically at
`s = 4 … 128` and pre-registered at `s = 256` (`notes/char0_E_exact.md`); now a
theorem, for every `h`. -/
theorem E_closed_form (h : ℕ) :
    (Balanced h).card + 45 * (2 * h) ^ 2 = E_closed (2 * h) :=
  E_closed_form_of_split h _ (Balanced_split h)

end Proxigap
