/-
# TerminalLean.Chain.CarryCount — the `Ξ₁` recursion, counting half

**What this file says, in plain mathematics.**  `Chain/Carry` proves the
*algebraic* half of the recursion that should replace CHAIN B20: at carry grade
`t = 1` the condition `e_{2i+1}(T) = 0` is the condition `e_i(P̄) = 0` one level
down (B17, `descent_iff`).  This file proves the *counting* half:

> `Ξ₁ = |ℱ^{(n/2)}_i| · C(h − r, 2) · 4`,  where `m = 2r + 2`, `j = 2i + 1`.

The three factors are forced by the **unique decomposition** `T = P ⊎ U`: the
paired part `P` (a solution one level down), the two cells the carry breaks
(chosen among the `h − r` cells `P` leaves free), and the sign in each.

*Where the factor could drift, and does not.*  A carry of grade 1 is two points
in **different** cells — the same condition as `descent_iff`'s non-degeneracy
`α_{u₁} + α_{u₂} ≠ 0`, so it must be imposed once, not twice.  Here it is
imposed once, in `validCarries`, and the count is obtained by removing from all
`2`-subsets of the `2(h−r)` free points exactly the `h−r` *full* cells:

`C(2s, 2) − s = 2s(s−1) = 4·C(s, 2)`,  `s = h − r`,

which is `card_validCarries` below.  Unordered pairs and the two signs are
therefore counted together, and no `2` is inserted by hand.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Carry

namespace TerminalLean.Chain

open Finset

variable {K : Type*} [DecidableEq K] [Fintype K] {R : Type*} [CommRing R]

/-! ### The unique decomposition `T = P ⊎ U` -/

/-- The cells at which `T` holds **both** points — CHAIN's paired part `P`. -/
def pairedCells (T : Finset (K × Bool)) : Finset K :=
  Finset.univ.filter fun k => (k, false) ∈ T ∧ (k, true) ∈ T

/-- The unpaired points of `T` — CHAIN's `U`, of size `2t`. -/
def unpairedPart (T : Finset (K × Bool)) : Finset (K × Bool) :=
  T \ fullCells (pairedCells T)

theorem mem_pairedCells {T : Finset (K × Bool)} {k : K} :
    k ∈ pairedCells T ↔ (k, false) ∈ T ∧ (k, true) ∈ T := by
  simp [pairedCells]

omit [DecidableEq K] [Fintype K] in
theorem mem_fullCells {P : Finset K} {p : K × Bool} : p ∈ fullCells P ↔ p.1 ∈ P := by
  simp [fullCells, Finset.mem_product]

theorem fullCells_pairedCells_subset (T : Finset (K × Bool)) :
    fullCells (pairedCells T) ⊆ T := by
  intro p hp
  rw [mem_fullCells, mem_pairedCells] at hp
  obtain ⟨k, b⟩ := p
  cases b
  · exact hp.1
  · exact hp.2

theorem union_decomp (T : Finset (K × Bool)) :
    fullCells (pairedCells T) ∪ unpairedPart T = T := by
  rw [unpairedPart, Finset.union_sdiff_self_eq_union,
    Finset.union_eq_right.2 (fullCells_pairedCells_subset T)]

theorem disjoint_decomp (T : Finset (K × Bool)) :
    Disjoint (fullCells (pairedCells T)) (unpairedPart T) :=
  Finset.disjoint_sdiff

/-- The unpaired part holds at most one point per cell — that is what
"unpaired" means, and it is what `descent_iff` needs. -/
theorem unpairedPart_injOn (T : Finset (K × Bool)) :
    ∀ p ∈ unpairedPart T, ∀ q ∈ unpairedPart T, p.1 = q.1 → p = q := by
  intro p hp q hq hpq
  rw [unpairedPart, Finset.mem_sdiff] at hp hq
  obtain ⟨k₁, b₁⟩ := p
  obtain ⟨k₂, b₂⟩ := q
  simp only at hpq
  subst hpq
  by_contra hne
  have hb : b₁ ≠ b₂ := fun h => hne (by rw [h])
  -- two different points in the same cell means the cell is paired
  have : k₁ ∈ pairedCells T := by
    rw [mem_pairedCells]
    cases b₁ <;> cases b₂ <;> simp_all
  exact hp.2 (mem_fullCells.2 this)

theorem card_decomp (T : Finset (K × Bool)) :
    T.card = 2 * (pairedCells T).card + (unpairedPart T).card := by
  rw [← union_decomp T, Finset.card_union_of_disjoint (disjoint_decomp T),
    card_fullCells, union_decomp]

/-- The unpaired *cells* are the images of the unpaired *points*, one each. -/
theorem unpairedCells_eq_image (T : Finset (K × Bool)) :
    unpairedCells T = (unpairedPart T).image Prod.fst := by
  ext k
  simp only [unpairedCells, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image]
  constructor
  · intro hk
    -- exactly one point of cell `k` lies in `T`
    obtain ⟨p, hp⟩ := Finset.card_eq_one.1 hk
    have hpT : p ∈ T ∧ p.1 = k := by
      have : p ∈ T.filter (fun q => q.1 = k) := by rw [hp]; exact Finset.mem_singleton_self p
      rw [Finset.mem_filter] at this
      exact this
    refine ⟨p, ?_, hpT.2⟩
    rw [unpairedPart, Finset.mem_sdiff]
    refine ⟨hpT.1, fun hcon => ?_⟩
    rw [mem_fullCells, hpT.2, mem_pairedCells] at hcon
    -- both points of `k` in `T` contradicts the count being one
    have h2 : ({(k, false), (k, true)} : Finset (K × Bool)) ⊆ T.filter (fun q => q.1 = k) := by
      intro q hq
      rw [Finset.mem_insert, Finset.mem_singleton] at hq
      rcases hq with rfl | rfl <;> simp [Finset.mem_filter, hcon.1, hcon.2]
    have := Finset.card_le_card h2
    rw [hk, Finset.card_insert_of_notMem (by simp), Finset.card_singleton] at this
    omega
  · rintro ⟨p, hp, rfl⟩
    rw [unpairedPart, Finset.mem_sdiff] at hp
    have hnp : p.1 ∉ pairedCells T := fun h => hp.2 (mem_fullCells.2 h)
    rw [mem_pairedCells] at hnp
    -- exactly the one point `p` of its cell lies in `T`
    have heq : T.filter (fun q => q.1 = p.1) = {p} := by
      ext q
      simp only [Finset.mem_filter, Finset.mem_singleton]
      constructor
      · rintro ⟨hqT, hq1⟩
        obtain ⟨k', b'⟩ := q
        obtain ⟨k, b⟩ := p
        simp only at hq1
        subst hq1
        by_contra hne
        have : b' ≠ b := fun h => hne (by rw [h])
        exact hnp (by cases b <;> cases b' <;> simp_all)
      · rintro rfl
        exact ⟨hp.1, rfl⟩
    rw [heq, Finset.card_singleton]

theorem card_unpairedCells_eq (T : Finset (K × Bool)) :
    (unpairedCells T).card = (unpairedPart T).card := by
  rw [unpairedCells_eq_image, Finset.card_image_of_injOn]
  intro p hp q hq h
  exact unpairedPart_injOn T p hp q hq h

/-! ### The carry factor: `C(2s, 2) − s = 4·C(s, 2)` -/

private theorem two_mul_choose_two (n : ℕ) : 2 * n.choose 2 = n * (n - 1) := by
  induction n with
  | zero => simp
  | succ m ih =>
    rw [Nat.choose_succ_succ, Nat.choose_one_right, Nat.mul_add, ih]
    cases m with
    | zero => simp
    | succ t =>
      have h : t + 1 + 1 - 1 = t + 1 := by omega
      have h2 : t + 1 - 1 = t := by omega
      rw [h, h2]
      ring

private theorem choose_two_two_mul (s : ℕ) : (2 * s).choose 2 = s + 4 * s.choose 2 := by
  refine Nat.eq_of_mul_eq_mul_left (by norm_num : 0 < 2) ?_
  rw [two_mul_choose_two (2 * s), Nat.mul_add,
    show 2 * (4 * s.choose 2) = 4 * (2 * s.choose 2) by ring, two_mul_choose_two s]
  cases s with
  | zero => simp
  | succ t =>
    have h : 2 * (t + 1) - 1 = 2 * t + 1 := by omega
    have h2 : t + 1 - 1 = t := by omega
    rw [h, h2]
    ring

/-- The admissible carries above a paired part `P`: two points, in **different**
cells, both outside `P`.  "Different cells" is exactly `descent_iff`'s
non-degeneracy, so it is imposed here once and only once. -/
noncomputable def validCarries (P : Finset K) : Finset (Finset (K × Bool)) := by
  classical
  exact ((((Finset.univ : Finset K) \ P) ×ˢ (Finset.univ : Finset Bool)).powersetCard 2).filter
    fun U => ∀ p ∈ U, ∀ q ∈ U, p.1 = q.1 → p = q

/-- **The carry factor.**  `|validCarries P| = 4·C(h − |P|, 2)` — obtained by
deleting, from all `2`-subsets of the `2(h−|P|)` free points, exactly the
`h−|P|` *full* cells.  The unordered pair and the two signs are counted
together, so no factor is inserted by hand. -/
theorem card_validCarries (P : Finset K) :
    (validCarries P).card = 4 * Nat.choose (Fintype.card K - P.card) 2 := by
  classical
  set s : ℕ := ((Finset.univ : Finset K) \ P).card with hs
  set allU : Finset (Finset (K × Bool)) :=
    ((((Finset.univ : Finset K) \ P) ×ˢ (Finset.univ : Finset Bool)).powersetCard 2) with hall
  set badU : Finset (Finset (K × Bool)) :=
    (((Finset.univ : Finset K) \ P)).image (fun k => ({(k, false), (k, true)} : Finset (K × Bool)))
    with hbad
  have hcardAll : allU.card = (2 * s).choose 2 := by
    rw [hall, Finset.card_powersetCard, Finset.card_product, hs]
    simp [Nat.mul_comm]
  have hcardBad : badU.card = s := by
    rw [hbad, Finset.card_image_of_injOn, hs]
    intro a _ b _ hab
    simp only at hab
    have h1 : (a, false) ∈ ({(a, false), (a, true)} : Finset (K × Bool)) := by simp
    rw [hab] at h1
    simpa using h1
  have hsub : badU ⊆ allU := by
    intro U hU
    rw [hbad, Finset.mem_image] at hU
    obtain ⟨k, hk, rfl⟩ := hU
    rw [hall, Finset.mem_powersetCard]
    refine ⟨?_, by rw [Finset.card_insert_of_notMem (by simp), Finset.card_singleton]⟩
    intro p hp
    rw [Finset.mem_insert, Finset.mem_singleton] at hp
    rcases hp with rfl | rfl <;> simp [Finset.mem_product, hk]
  have hval : validCarries P = allU \ badU := by
    rw [validCarries, ← hall]
    ext U
    rw [Finset.mem_filter, Finset.mem_sdiff]
    refine ⟨fun ⟨hU, hinj⟩ => ⟨hU, fun hbadmem => ?_⟩, fun ⟨hU, hnb⟩ => ⟨hU, ?_⟩⟩
    · rw [hbad, Finset.mem_image] at hbadmem
      obtain ⟨k, -, rfl⟩ := hbadmem
      have := hinj (k, false) (by simp) (k, true) (by simp) rfl
      simp at this
    · -- a `2`-subset with a repeated cell IS a full cell, hence bad
      by_contra hcon
      push Not at hcon
      obtain ⟨p, hp, q, hq, hpq, hne⟩ := hcon
      rw [hall, Finset.mem_powersetCard] at hU
      obtain ⟨hUsub, hUcard⟩ := hU
      obtain ⟨x, y, hxy, rfl⟩ := Finset.card_eq_two.1 hUcard
      refine hnb ?_
      rw [hbad, Finset.mem_image]
      refine ⟨p.1, ?_, ?_⟩
      · have := hUsub hp
        rw [Finset.mem_product] at this
        exact this.1
      · -- `p` and `q` are the two elements, share a cell, and differ
        have hpair : ({p, q} : Finset (K × Bool)) = {x, y} := by
          have hp' : p ∈ ({x, y} : Finset (K × Bool)) := hp
          have hq' : q ∈ ({x, y} : Finset (K × Bool)) := hq
          rw [Finset.mem_insert, Finset.mem_singleton] at hp' hq'
          rcases hp' with rfl | rfl <;> rcases hq' with rfl | rfl <;> simp_all [Finset.pair_comm]
        rw [← hpair]
        obtain ⟨k₁, b₁⟩ := p
        obtain ⟨k₂, b₂⟩ := q
        simp only at hpq
        subst hpq
        have hb : b₁ ≠ b₂ := fun h => hne (by rw [h])
        cases b₁ <;> cases b₂ <;> simp_all [Finset.pair_comm]
  rw [hval, Finset.card_sdiff_of_subset hsub, hcardAll, hcardBad, choose_two_two_mul,
    Nat.add_sub_cancel_left, hs, Finset.card_sdiff_of_subset (Finset.subset_univ P),
    Finset.card_univ]

/-! ### Rebuilding a configuration from its decomposition -/

theorem pairedCells_union {P : Finset K} {U : Finset (K × Bool)}
    (hUinj : ∀ p ∈ U, ∀ q ∈ U, p.1 = q.1 → p = q) :
    pairedCells (fullCells P ∪ U) = P := by
  ext k
  rw [mem_pairedCells]
  constructor
  · rintro ⟨h0, h1⟩
    rw [Finset.mem_union] at h0 h1
    by_contra hkP
    -- both points would have to come from `U`, which holds one per cell
    have e0 : (k, false) ∈ U := h0.resolve_left (fun h => hkP (mem_fullCells.1 h))
    have e1 : (k, true) ∈ U := h1.resolve_left (fun h => hkP (mem_fullCells.1 h))
    have := hUinj _ e0 _ e1 rfl
    simp at this
  · intro hk
    exact ⟨Finset.mem_union_left _ (mem_fullCells.2 hk),
      Finset.mem_union_left _ (mem_fullCells.2 hk)⟩

theorem unpairedPart_union {P : Finset K} {U : Finset (K × Bool)}
    (hUinj : ∀ p ∈ U, ∀ q ∈ U, p.1 = q.1 → p = q) (hUP : ∀ p ∈ U, p.1 ∉ P) :
    unpairedPart (fullCells P ∪ U) = U := by
  rw [unpairedPart, pairedCells_union hUinj, Finset.union_comm,
    Finset.union_sdiff_cancel_right]
  exact Finset.disjoint_right.2 fun p hp hpU => hUP p hpU (mem_fullCells.1 hp)

/-! ### `Ξ₁`, exactly -/

variable [NoZeroDivisors R] [Nontrivial R] [DecidableEq R]

omit [Fintype K] [DecidableEq R] in
/-- The descent, packaged for a carry given as a two-element `Finset`. -/
theorem esymmOn_carry_one_iff (β : K → R)
    (hβ : ∀ (k₁ k₂ : K) (b₁ b₂ : Bool), k₁ ≠ k₂ → ptOf β (k₁, b₁) + ptOf β (k₂, b₂) ≠ 0)
    (P : Finset K) (U : Finset (K × Bool)) (hU2 : U.card = 2)
    (hUinj : ∀ p ∈ U, ∀ q ∈ U, p.1 = q.1 → p = q) (hUP : ∀ p ∈ U, p.1 ∉ P) (i : ℕ) :
    esymmOn (ptOf β) (fullCells P ∪ U) (2 * i + 1) = 0
      ↔ esymmOn (fun k => (β k) ^ 2) P i = 0 := by
  obtain ⟨p, q, hpq, rfl⟩ := Finset.card_eq_two.1 hU2
  have hcell : p.1 ≠ q.1 := fun h => hpq (hUinj p (by simp) q (by simp) h)
  obtain ⟨k₁, b₁⟩ := p
  obtain ⟨k₂, b₂⟩ := q
  exact descent_iff β P k₁ k₂ b₁ b₂ i hcell (hUP (k₁, b₁) (by simp)) (hUP (k₂, b₂) (by simp))
    (hβ _ _ _ _ hcell)

/-- **The `Ξ₁` recursion, proved.**  `Ξ₁ = |ℱ^{(n/2)}_i| · C(h − r, 2) · 4`.

This is the statement that replaces CHAIN B20 (which is refuted by the file's
own measured profile).  Its two halves: the *algebraic* one is `descent_iff`
(B17), the *counting* one is the decomposition `T = P ⊎ U` together with
`card_validCarries`.

The hypothesis `hβ` is B17's non-degeneracy — two points in **different** cells
are not antipodal — which on `μ_n` is injectivity of the cell labelling.  It is
imposed exactly once: `validCarries` counts precisely the carries that satisfy
it, so the `4·C(h−r,2)` and the descent's side condition are the same
condition. -/
theorem xiOneRecursion (β : K → R)
    (hβ : ∀ (k₁ k₂ : K) (b₁ b₂ : Bool), k₁ ≠ k₂ → ptOf β (k₁, b₁) + ptOf β (k₂, b₂) ≠ 0)
    (r i : ℕ) : XiOneRecursion β r i := by
  classical
  rw [XiOneRecursion, XiOne, subFamily]
  set A : Finset (Finset (K × Bool)) :=
    (Finset.univ.powersetCard (2 * r + 2)).filter
      fun T => esymmOn (ptOf β) T (2 * i + 1) = 0 ∧ (unpairedCells T).card = 2 with hA
  set S : Finset (Finset K) :=
    ((Finset.univ : Finset K).powersetCard r).filter
      fun P => esymmOn (fun k => (β k) ^ 2) P i = 0 with hS
  -- Every solution's paired part is a solution one level down.
  have hmemA : ∀ T ∈ A, T.card = 2 * r + 2 ∧ esymmOn (ptOf β) T (2 * i + 1) = 0
      ∧ (unpairedCells T).card = 2 := by
    intro T hT
    rw [hA, Finset.mem_filter, Finset.mem_powersetCard] at hT
    exact ⟨hT.1.2, hT.2.1, hT.2.2⟩
  have hnotP : ∀ T : Finset (K × Bool), ∀ p ∈ unpairedPart T, p.1 ∉ pairedCells T := by
    intro T p hp hcon
    rw [unpairedPart, Finset.mem_sdiff] at hp
    exact hp.2 (mem_fullCells.2 hcon)
  have hcardP : ∀ T ∈ A, (pairedCells T).card = r ∧ (unpairedPart T).card = 2 := by
    intro T hT
    obtain ⟨hc, -, hu⟩ := hmemA T hT
    have hup : (unpairedPart T).card = 2 := by rw [← card_unpairedCells_eq, hu]
    have := card_decomp T
    exact ⟨by omega, hup⟩
  have hfib : ∀ T ∈ A, pairedCells T ∈ S := by
    intro T hT
    obtain ⟨-, hz, -⟩ := hmemA T hT
    obtain ⟨hpc, hup⟩ := hcardP T hT
    rw [hS, Finset.mem_filter, Finset.mem_powersetCard]
    refine ⟨⟨Finset.subset_univ _, hpc⟩, ?_⟩
    refine (esymmOn_carry_one_iff β hβ (pairedCells T) (unpairedPart T) hup
      (unpairedPart_injOn T) (hnotP T) i).1 ?_
    rw [union_decomp]
    exact hz
  rw [Finset.card_eq_sum_card_fiberwise hfib]
  -- Each fibre is the set of admissible carries above its paired part.
  have hfibre : ∀ P ∈ S, (A.filter fun T => pairedCells T = P).card
      = 4 * Nat.choose (Fintype.card K - r) 2 := by
    intro P hP
    rw [hS, Finset.mem_filter, Finset.mem_powersetCard] at hP
    obtain ⟨⟨-, hPcard⟩, hPzero⟩ := hP
    rw [← hPcard, ← card_validCarries P]
    refine Finset.card_nbij' unpairedPart (fun U => fullCells P ∪ U) ?_ ?_ ?_ ?_
    · -- forward: the unpaired part is an admissible carry
      intro T hT
      rw [Finset.coe_filter] at hT
      obtain ⟨hTA, hTP⟩ := hT
      obtain ⟨hpc, hup⟩ := hcardP T hTA
      rw [validCarries, Finset.mem_coe, Finset.mem_filter, Finset.mem_powersetCard]
      refine ⟨⟨?_, hup⟩, unpairedPart_injOn T⟩
      intro p hp
      rw [Finset.mem_product]
      refine ⟨?_, Finset.mem_univ _⟩
      rw [Finset.mem_sdiff]
      exact ⟨Finset.mem_univ _, hTP ▸ hnotP T p hp⟩
    · -- backward: gluing an admissible carry to `P` gives a solution
      intro U hU
      rw [Finset.mem_coe, validCarries, Finset.mem_filter, Finset.mem_powersetCard] at hU
      obtain ⟨⟨hUsub, hU2⟩, hUinj⟩ := hU
      have hUP : ∀ p ∈ U, p.1 ∉ P := by
        intro p hp
        have := hUsub hp
        rw [Finset.mem_product, Finset.mem_sdiff] at this
        exact this.1.2
      have hdisj : Disjoint (fullCells P) U :=
        Finset.disjoint_right.2 fun p hp hpU => hUP p hp (mem_fullCells.1 hpU)
      rw [Finset.coe_filter]
      refine ⟨?_, pairedCells_union hUinj⟩
      rw [hA, Finset.mem_filter, Finset.mem_powersetCard]
      refine ⟨⟨Finset.subset_univ _, ?_⟩, ?_, ?_⟩
      · rw [Finset.card_union_of_disjoint hdisj, card_fullCells, hPcard, hU2]
      · exact (esymmOn_carry_one_iff β hβ P U hU2 hUinj hUP i).2 hPzero
      · rw [card_unpairedCells_eq, unpairedPart_union hUinj hUP, hU2]
    · -- left inverse
      intro T hT
      rw [Finset.coe_filter] at hT
      show fullCells P ∪ unpairedPart T = T
      rw [← hT.2, union_decomp]
    · -- right inverse
      intro U hU
      rw [Finset.mem_coe, validCarries, Finset.mem_filter, Finset.mem_powersetCard] at hU
      obtain ⟨⟨hUsub, hU2⟩, hUinj⟩ := hU
      have hUP : ∀ p ∈ U, p.1 ∉ P := by
        intro p hp
        have := hUsub hp
        rw [Finset.mem_product, Finset.mem_sdiff] at this
        exact this.1.2
      exact unpairedPart_union hUinj hUP
  rw [Finset.sum_congr rfl hfibre, Finset.sum_const, smul_eq_mul]
  ring

end TerminalLean.Chain
