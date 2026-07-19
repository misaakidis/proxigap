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

**Status.**  Builds; zero `sorry`.  Proved: permutation-invariance of `tri`, the
`S₃`-image is contained in the fibre, its cardinality is `6` for injective `a`
(hence `fibre ≥ 6`), and the constant case `fibre = 1` exactly.  **Open**: the
reverse inclusion for injective `a` — that every `b` with `tri b = tri a` *is*
`a ∘ σ`.  The route is validated: `b 0 ∈ tri a` gives a three-way split, then
`Multiset.cons_inj_right` cancels and the remaining two entries split again, for
six leaves.  It is mechanical, not deep.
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

end Proxigap
