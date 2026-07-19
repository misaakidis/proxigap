/-
Proxigap: the fibre count — the single remaining input to `D₃`.

`Proxigap/DiagonalCount.lean` reduces the general-`s` closed form
`D₃ + 9s² = 6s³ + 4s` to one combinatorial fact: the fibre

    #{b : Fin 3 → α | tri b = tri a}

is `6`, `3`, `1` according as `a` has three, two, or one distinct entries.
`card_Inj3`, `card_Const3`, `descFactorial_three` and
`D₃_closed_form_of_split` are already proved there; this module attacks the
fibre.

**Deliberately a separate module.**  `DiagonalCount` carries `decide`
enumerations up to `s = 4` that re-run on every rebuild (~35 s), which makes
iterating inside it expensive.  Nothing here needs them.

**Status.**  Builds; zero `sorry`.

* **injective case: DONE** — `card_fibre_injective : (fibre a).card = 6`.
* **constant case: DONE** — `card_fibre_const : (fibre (const x)).card = 1`.
* **exactly-two-equal case: DONE** — `card_fibre_two_eq : (fibre ![x,x,y]).card = 3`
  for `x ≠ y`, plus `fibre_congr` to move a general two-valued triple to that
  canonical representative.

All three fibre values are now proved.  What remains between here and
`DiagonalCount.D₃_closed_form_of_split` is no longer a fibre fact but the
**assembly**: summing the fibre over all triples
(`Finset.card_eq_sum_card_fiberwise`) and splitting that sum by type.
-/
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Multiset.Basic
import Mathlib.Tactic

namespace Proxigap

open Finset

variable {α : Type*} [Fintype α] [DecidableEq α]

/-- The multiset underlying a triple (same definition as `DiagonalCount.tri`). -/
def tri3 (a : Fin 3 → α) : Multiset α := {a 0, a 1, a 2}

/-- The fibre of `tri3` over `tri3 a`. -/
def fibre (a : Fin 3 → α) : Finset (Fin 3 → α) :=
  univ.filter (fun b => tri3 b = tri3 a)

/-- `tri3` is `Multiset.map` over `univ`. -/
theorem tri3_eq_map (a : Fin 3 → α) :
    tri3 a = Multiset.map a (univ : Finset (Fin 3)).val := rfl

/-- **Permuting a triple does not change its multiset.** -/
theorem tri3_comp_perm (a : Fin 3 → α) (σ : Equiv.Perm (Fin 3)) :
    tri3 (a ∘ σ) = tri3 a := by
  rw [tri3_eq_map, tri3_eq_map, ← Multiset.map_map]
  congr 1
  exact Multiset.map_univ_val_equiv σ

/-- Hence the `S₃`-image sits inside the fibre. -/
theorem image_perm_subset_fibre (a : Fin 3 → α) :
    (univ.image (fun σ : Equiv.Perm (Fin 3) => a ∘ σ)) ⊆ fibre a := by
  intro b hb
  simp only [mem_image, mem_univ, true_and] at hb
  obtain ⟨σ, rfl⟩ := hb
  simp [fibre, tri3_comp_perm]

/-- For injective `a`, precomposition by permutations is injective. -/
theorem comp_perm_injective {a : Fin 3 → α} (ha : Function.Injective a) :
    Function.Injective (fun σ : Equiv.Perm (Fin 3) => a ∘ σ) := by
  intro σ τ h
  apply Equiv.ext
  intro i
  exact ha (congrFun h i)

/-- **Lower bound: an injective triple has fibre at least `6`.**  Together with
the reverse inclusion (open) this gives the `6` of the fibre count. -/
theorem six_le_card_fibre {a : Fin 3 → α} (ha : Function.Injective a) :
    6 ≤ (fibre a).card := by
  have hsub := image_perm_subset_fibre a
  have hcard : (univ.image (fun σ : Equiv.Perm (Fin 3) => a ∘ σ)).card = 6 := by
    rw [Finset.card_image_of_injective _ (comp_perm_injective ha), Finset.card_univ,
        Fintype.card_perm]
    simp [Nat.factorial]
  calc 6 = _ := hcard.symm
    _ ≤ (fibre a).card := Finset.card_le_card hsub

/-- **The constant case, exactly.**  If `a` is constant then its fibre is the
singleton `{a}`, so has cardinality `1`. -/
theorem card_fibre_const (x : α) :
    (fibre (fun _ : Fin 3 => x)).card = 1 := by
  classical
  have : fibre (fun _ : Fin 3 => x) = {(fun _ : Fin 3 => x)} := by
    ext b
    simp only [fibre, mem_filter, mem_univ, true_and, mem_singleton]
    constructor
    · intro h
      -- every entry of `b` lies in `{x,x,x}`, hence equals `x`
      have hmem : ∀ i, b i ∈ tri3 (fun _ : Fin 3 => x) := by
        intro i
        rw [← h]
        match i with
        | 0 => simp [tri3]
        | 1 => simp [tri3]
        | 2 => simp [tri3]
      funext i
      have := hmem i
      simpa [tri3] using this
    · rintro rfl
      rfl
  rw [this, Finset.card_singleton]

/-! ### The injective case, completed

The reverse inclusion.  Rather than case-splitting into six leaves and writing
down six explicit permutations, extract `σ` directly by `choose`: every `b i`
lies in `tri3 a`, hence equals `a j` for some `j`.

The pleasant part is that `σ` is **surjective for free**: given `j`, the element
`a j` lies in `tri3 a = tri3 b`, so `a j = b i` for some `i`, and then
`a (σ i) = b i = a j` with `a` injective forces `σ i = j`.  So no separate proof
that `b` is injective is needed — `Finite.surjective_iff_bijective` finishes. -/

/-- Membership in `tri3` unpacks to being one of the three entries. -/
theorem mem_tri3_iff {c : Fin 3 → α} {x : α} :
    x ∈ tri3 c ↔ x = c 0 ∨ x = c 1 ∨ x = c 2 := by
  simp [tri3, Multiset.mem_cons, Multiset.mem_singleton]

/-- Each entry lies in the multiset. -/
theorem entry_mem_tri3 (c : Fin 3 → α) (i : Fin 3) : c i ∈ tri3 c := by
  rw [mem_tri3_iff]
  fin_cases i
  · exact Or.inl rfl
  · exact Or.inr (Or.inl rfl)
  · exact Or.inr (Or.inr rfl)

/-- **The reverse inclusion.**  Every `b` in the fibre of an injective `a` is
`a ∘ σ` for some permutation `σ`. -/
theorem exists_perm_of_tri3_eq {a b : Fin 3 → α} (ha : Function.Injective a)
    (h : tri3 b = tri3 a) : ∃ σ : Equiv.Perm (Fin 3), b = a ∘ σ := by
  classical
  -- every entry of `b` is an entry of `a`
  have hex : ∀ i, ∃ j, a j = b i := by
    intro i
    have hmem : b i ∈ tri3 a := h ▸ entry_mem_tri3 b i
    rw [mem_tri3_iff] at hmem
    rcases hmem with h' | h' | h'
    · exact ⟨0, h'.symm⟩
    · exact ⟨1, h'.symm⟩
    · exact ⟨2, h'.symm⟩
  choose σ hσ using hex
  -- `σ` is surjective, using only injectivity of `a`
  have hsurj : Function.Surjective σ := by
    intro j
    have hmem : a j ∈ tri3 b := h.symm ▸ entry_mem_tri3 a j
    rw [mem_tri3_iff] at hmem
    obtain ⟨i, hi⟩ : ∃ i, b i = a j := by
      rcases hmem with h' | h' | h'
      · exact ⟨0, h'.symm⟩
      · exact ⟨1, h'.symm⟩
      · exact ⟨2, h'.symm⟩
    exact ⟨i, ha (by rw [hσ i, hi])⟩
  refine ⟨Equiv.ofBijective σ (Finite.surjective_iff_bijective.mp hsurj), ?_⟩
  funext i
  exact (hσ i).symm

/-- **The fibre of an injective triple has exactly `6` elements.** -/
theorem card_fibre_injective {a : Fin 3 → α} (ha : Function.Injective a) :
    (fibre a).card = 6 := by
  classical
  have hEq : fibre a = univ.image (fun σ : Equiv.Perm (Fin 3) => a ∘ σ) := by
    apply Finset.Subset.antisymm
    · intro b hb
      simp only [fibre, mem_filter, mem_univ, true_and] at hb
      obtain ⟨σ, rfl⟩ := exists_perm_of_tri3_eq ha hb
      simp only [mem_image, mem_univ, true_and]
      exact ⟨σ, rfl⟩
    · exact image_perm_subset_fibre a
  rw [hEq, Finset.card_image_of_injective _ (comp_perm_injective ha), Finset.card_univ,
      Fintype.card_perm]
  simp [Nat.factorial]

/-! ### The exactly-two-equal case

The middle type.  `a` takes two values, one of them twice; the fibre is the
three placements of the lone entry.  The fibre depends on `a` only through
`tri3 a`, so it suffices to treat the canonical representative `![x, x, y]`.

The forward inclusion runs on `Multiset.count`: every entry of `b` is `x` or
`y`, and counting `y` on both sides of `tri3 b = {x, x, y}` kills the five
placements that put the wrong number of `y`s in. -/

/-- The fibre sees `a` only through `tri3 a`. -/
theorem fibre_congr {a a' : Fin 3 → α} (h : tri3 a = tri3 a') :
    fibre a = fibre a' := by
  ext b; simp [fibre, h]

/-- Every entry of a triple in the fibre of `![x, x, y]` is `x` or `y`. -/
theorem entry_eq_of_mem_fibre_two {x y : α} {b : Fin 3 → α}
    (hb : tri3 b = tri3 ![x, x, y]) (i : Fin 3) : b i = x ∨ b i = y := by
  have hmem : b i ∈ tri3 ![x, x, y] := hb ▸ entry_mem_tri3 b i
  rw [mem_tri3_iff] at hmem
  simpa [or_assoc] using hmem

/-- **The fibre of a two-valued triple has exactly `3` elements.** -/
theorem card_fibre_two_eq {x y : α} (hxy : x ≠ y) :
    (fibre ![x, x, y]).card = 3 := by
  classical
  have hyx : y ≠ x := Ne.symm hxy
  have hEq : fibre ![x, x, y] = {![x, x, y], ![x, y, x], ![y, x, x]} := by
    ext b
    simp only [fibre, mem_filter, mem_univ, true_and, mem_insert, mem_singleton]
    constructor
    · intro hb
      have h0 := entry_eq_of_mem_fibre_two hb 0
      have h1 := entry_eq_of_mem_fibre_two hb 1
      have h2 := entry_eq_of_mem_fibre_two hb 2
      have hc := congrArg (Multiset.count y) hb
      rcases h0 with h0 | h0 <;> rcases h1 with h1 | h1 <;> rcases h2 with h2 | h2 <;>
        simp [tri3, h0, h1, h2, hxy, hyx] at hc ⊢ <;>
        [ (exact Or.inl (by funext i; fin_cases i <;> simpa using ‹_›));
          (exact Or.inr (Or.inl (by funext i; fin_cases i <;> simpa using ‹_›)));
          (exact Or.inr (Or.inr (by funext i; fin_cases i <;> simpa using ‹_›))) ]
    · have swap₁ : ∀ u v w : α, ({u, v, w} : Multiset α) = {v, u, w} :=
        fun u v w => Multiset.cons_swap u v {w}
      have swap₂ : ∀ u v w : α, ({u, v, w} : Multiset α) = {u, w, v} :=
        fun u v w => congrArg _ (Multiset.cons_swap v w 0)
      rintro (rfl | rfl | rfl) <;> simp only [tri3, Matrix.cons_val_zero,
        Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two, Matrix.tail_cons]
      · exact swap₂ x y x
      · rw [swap₁ y x x]; exact swap₂ x y x
  rw [hEq]
  have h₁ : (![x, x, y] : Fin 3 → α) ≠ ![x, y, x] := by
    intro h; exact hxy (by simpa using congrFun h 1)
  have h₂ : (![x, x, y] : Fin 3 → α) ≠ ![y, x, x] := by
    intro h; exact hxy (by simpa using congrFun h 0)
  have h₃ : (![x, y, x] : Fin 3 → α) ≠ ![y, x, x] := by
    intro h; exact hxy (by simpa using congrFun h 0)
  rw [Finset.card_insert_of_notMem (by simp [h₁, h₂]),
      Finset.card_insert_of_notMem (by simp [h₃]), Finset.card_singleton]

/-! ### General arity

`Char0Count` needs the same fibre argument at arity `6`, not `3`.  Nothing in
`exists_perm_of_tri3_eq` used `n = 3`: phrased with `Multiset.map` over `univ`,
membership is `Multiset.mem_map` and the proof generalises verbatim.  The
concrete `tri3` lemmas above are kept because `DiagonalCount` is stated with
them. -/

/-- The multiset of an `n`-tuple. -/
def triN {n : ℕ} (a : Fin n → α) : Multiset α := Multiset.map a (univ : Finset (Fin n)).val

/-- The fibre of `triN` over `triN a`. -/
def fibreN {n : ℕ} (a : Fin n → α) : Finset (Fin n → α) :=
  univ.filter (fun b => triN b = triN a)

theorem mem_triN_iff {n : ℕ} {c : Fin n → α} {x : α} : x ∈ triN c ↔ ∃ i, c i = x := by
  simp [triN, Multiset.mem_map]

theorem entry_mem_triN {n : ℕ} (c : Fin n → α) (i : Fin n) : c i ∈ triN c :=
  mem_triN_iff.mpr ⟨i, rfl⟩

theorem triN_comp_perm {n : ℕ} (a : Fin n → α) (σ : Equiv.Perm (Fin n)) :
    triN (a ∘ σ) = triN a := by
  rw [triN, triN, ← Multiset.map_map]
  congr 1
  exact Multiset.map_univ_val_equiv σ

theorem comp_perm_injectiveN {n : ℕ} {a : Fin n → α} (ha : Function.Injective a) :
    Function.Injective (fun σ : Equiv.Perm (Fin n) => a ∘ σ) := by
  intro σ τ h
  exact Equiv.ext fun i => ha (congrFun h i)

/-- **The reverse inclusion, general arity.** -/
theorem exists_perm_of_triN_eq {n : ℕ} {a b : Fin n → α} (ha : Function.Injective a)
    (h : triN b = triN a) : ∃ σ : Equiv.Perm (Fin n), b = a ∘ σ := by
  classical
  have hex : ∀ i, ∃ j, a j = b i := fun i =>
    mem_triN_iff.mp (h ▸ entry_mem_triN b i)
  choose σ hσ using hex
  have hsurj : Function.Surjective σ := by
    intro j
    obtain ⟨i, hi⟩ : ∃ i, b i = a j := mem_triN_iff.mp (h.symm ▸ entry_mem_triN a j)
    exact ⟨i, ha (by rw [hσ i, hi])⟩
  refine ⟨Equiv.ofBijective σ (Finite.surjective_iff_bijective.mp hsurj), ?_⟩
  funext i
  exact (hσ i).symm

/-- **The fibre of an injective `n`-tuple has exactly `n!` elements.**  At `n = 6`
this is the `720` that `Char0Count`'s three-distinct-pair-types case needs. -/
theorem card_fibreN_injective {n : ℕ} {a : Fin n → α} (ha : Function.Injective a) :
    (fibreN a).card = Nat.factorial n := by
  classical
  have hEq : fibreN a = univ.image (fun σ : Equiv.Perm (Fin n) => a ∘ σ) := by
    apply Finset.Subset.antisymm
    · intro b hb
      simp only [fibreN, mem_filter, mem_univ, true_and] at hb
      obtain ⟨σ, rfl⟩ := exists_perm_of_triN_eq ha hb
      exact mem_image.mpr ⟨σ, mem_univ _, rfl⟩
    · intro b hb
      simp only [mem_image, mem_univ, true_and] at hb
      obtain ⟨σ, rfl⟩ := hb
      simp [fibreN, triN_comp_perm]
  rw [hEq, Finset.card_image_of_injective _ (comp_perm_injectiveN ha), Finset.card_univ,
      Fintype.card_perm, Fintype.card_fin]

end Proxigap
