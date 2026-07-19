/-
Proxigap: the characteristic-zero dichotomy for matching triples on the unit circle.

Wires together the two halves that were proved separately:

* `Proxigap.esymm_eq_of_psum_eq_le` (`PowerSumRigidity.lean`) — Newton:
  matching `p₁,…,p_w` forces matching `e₁,…,e_w`, needing only `1,…,w` invertible
  (so **characteristic-free**, valid mod `p` for `p > w`);
* `Proxigap.collapse` (`SelfInversive.lean`) — if two triples share `e₁, e₂` while
  their `e₃` differ, and a *single* map computes each triple's inverted `e₁, e₂`,
  then `e₁ = e₂ = 0`.  Also pure algebra.

The theorem below supplies the missing `ℂ` input — for `|a| = 1`, `a⁻¹ = conj a`,
so complex conjugation is exactly such a single map — and concludes:

> **`triple_dichotomy`.**  Two unit-modulus triples matching in `p₁` and `p₂`
> either have equal `e₃` (hence, with equal `e₁,e₂`, identical multisets by
> Vieta — the *diagonal* case), or satisfy `e₁ = e₂ = 0` (hence are cube-root
> triples, which live in `μ_s` only when `3 ∣ s`).

That is exactly the case split driving `notes/route1a_char0_theorem.md` §3's
closed form `R₃(ℂ)(s) = D₃(s) + [3∣s]·(4s²−12s)`.

**What is and is not here.**  The dichotomy is proved.  Turning it into the
*count* needs the `μ_s`-specific enumeration (how many cube-root triples exist,
and their orderings), which is arithmetic bookkeeping on top and is not attempted
in this module.  Nothing here is asserted about mod `p`: the point of the
factoring is that only the `hconj` hypothesis fails there.

Standard axioms only; not root-wired.
-/
import Proxigap.PowerSumRigidity
import Proxigap.SelfInversive
import Mathlib.Analysis.SpecialFunctions.Complex.Circle

namespace Proxigap

open Finset

/-- `esymm 1` of an explicit triple. -/
theorem esymm_one_explicit {F : Type*} [Field F] (x y z : F) :
    ({x, y, z} : Multiset F).esymm 1 = x + y + z := by
  simp [Multiset.esymm, Multiset.powersetCard_cons, Multiset.powersetCard_one,
        Multiset.powersetCard_zero_left]
  ring

/-- `esymm 2` of an explicit triple. -/
theorem esymm_two_explicit {F : Type*} [Field F] (x y z : F) :
    ({x, y, z} : Multiset F).esymm 2 = x * y + x * z + y * z := by
  simp [Multiset.esymm, Multiset.powersetCard_cons, Multiset.powersetCard_one,
        Multiset.powersetCard_zero_left]
  ring

/-- The multiset underlying a `Fin 3`-indexed family, explicitly. -/
theorem map_univ_triple {F : Type*} [Field F] (a : Fin 3 → F) :
    Multiset.map a (univ : Finset (Fin 3)).val = {a 0, a 1, a 2} := rfl

/-- `Multiset.esymm 1` of a triple is `e₁` — the bridge to `PowerSumRigidity`. -/
theorem esymm_one_triple {F : Type*} [Field F] (a : Fin 3 → F) :
    (Multiset.map a (univ : Finset (Fin 3)).val).esymm 1 = e₁ a := by
  rw [map_univ_triple, esymm_one_explicit]; rfl

/-- `Multiset.esymm 2` of a triple is `e₂` — the bridge to `PowerSumRigidity`. -/
theorem esymm_two_triple {F : Type*} [Field F] (a : Fin 3 → F) :
    (Multiset.map a (univ : Finset (Fin 3)).val).esymm 2 = e₂ a := by
  rw [map_univ_triple, esymm_two_explicit]; rfl

/-- **Conjugation computes inversion on the unit circle**, at the level of `e₁`. -/
theorem conj_e₁ (a : Fin 3 → ℂ) (h : ∀ i, ‖a i‖ = 1) :
    (starRingEnd ℂ) (e₁ a) = e₁ (fun i => (a i)⁻¹) := by
  simp only [e₁, map_add]
  rw [Complex.inv_eq_conj (h 0), Complex.inv_eq_conj (h 1), Complex.inv_eq_conj (h 2)]

/-- **Conjugation computes inversion on the unit circle**, at the level of `e₂`. -/
theorem conj_e₂ (a : Fin 3 → ℂ) (h : ∀ i, ‖a i‖ = 1) :
    (starRingEnd ℂ) (e₂ a) = e₂ (fun i => (a i)⁻¹) := by
  simp only [e₂, map_add, map_mul]
  rw [Complex.inv_eq_conj (h 0), Complex.inv_eq_conj (h 1), Complex.inv_eq_conj (h 2)]

/-- **The characteristic-zero dichotomy.**

Two triples on the unit circle matching in the first two power sums either agree
in `e₃` — the diagonal case, where equal `e₁, e₂, e₃` force identical multisets by
Vieta — or have `e₁ = e₂ = 0`, i.e. are cube-root triples.

The Newton half comes from `esymm_eq_of_psum_eq_le` and is characteristic-free;
the unit-circle half enters only through `conj_e₁`/`conj_e₂`. -/
theorem triple_dichotomy (a b : Fin 3 → ℂ)
    (ha : ∀ i, ‖a i‖ = 1) (hb : ∀ i, ‖b i‖ = 1)
    (hp : ∀ k : ℕ, 1 ≤ k → k ≤ 2 → (∑ i, (a i) ^ k) = ∑ i, (b i) ^ k) :
    e₃ a = e₃ b ∨ (e₁ a = 0 ∧ e₂ a = 0) := by
  classical
  -- nonvanishing, from |aᵢ| = 1
  have hane : ∀ i, a i ≠ 0 := by
    intro i h; have := ha i; rw [h] at this; simp at this
  have hbne : ∀ i, b i ≠ 0 := by
    intro i h; have := hb i; rw [h] at this; simp at this
  -- Newton (characteristic-free): equal p₁,p₂  ⟹  equal e₁,e₂
  have hchar : ∀ k : ℕ, 1 ≤ k → k ≤ 2 → ((k : ℂ) ≠ 0) := by
    intro k hk1 hk2
    interval_cases k <;> norm_num
  have hesymm := esymm_eq_of_psum_eq_le (F := ℂ) (w := 2) a b hchar hp
  have h1 : e₁ a = e₁ b := by
    have := hesymm 1 (by norm_num)
    rwa [esymm_one_triple, esymm_one_triple] at this
  have h2 : e₂ a = e₂ b := by
    have := hesymm 2 (by norm_num)
    rwa [esymm_two_triple, esymm_two_triple] at this
  -- either e₃ agree, or the collapse fires
  by_cases h3 : e₃ a = e₃ b
  · exact Or.inl h3
  · refine Or.inr ?_
    exact collapse_of_conj (starRingEnd ℂ)
      (hane 0) (hane 1) (hane 2) (hbne 0) (hbne 1) (hbne 2) h1 h2 h3
      (conj_e₁ a ha) (conj_e₁ b hb) (conj_e₂ a ha) (conj_e₂ b hb)

/-! ### Toward the count: the `e₁ = e₂ = 0` branch is exactly the cube-root triples

`triple_dichotomy` splits matching triples into the diagonal branch and the
`e₁ = e₂ = 0` branch.  To turn that into `route1a_char0_theorem.md` §3's closed
form one must know *what the second branch contains*.  It contains exactly the
cube-root triples, and the following make that precise. -/

/-- **`e₁ = e₂ = 0` forces every entry to cube to `e₃`.**  Pure algebra in any
field: from `(X−a₀)(X−a₁)(X−a₂) = X³ − e₁X² + e₂X − e₃`, evaluating at `aᵢ` gives
`aᵢ³ − e₁aᵢ² + e₂aᵢ − e₃ = 0`, so `e₁ = e₂ = 0` leaves `aᵢ³ = e₃`.  Concretely
`aᵢ³ − e₃ = aᵢ²·e₁ − aᵢ·e₂`, which is what `linear_combination` verifies. -/
theorem cube_zero_eq {F : Type*} [Field F] {a : Fin 3 → F}
    (h1 : e₁ a = 0) (h2 : e₂ a = 0) : (a 0) ^ 3 = e₃ a := by
  unfold e₁ at h1; unfold e₂ at h2; unfold e₃
  linear_combination (a 0) ^ 2 * h1 - (a 0) * h2

theorem cube_one_eq {F : Type*} [Field F] {a : Fin 3 → F}
    (h1 : e₁ a = 0) (h2 : e₂ a = 0) : (a 1) ^ 3 = e₃ a := by
  unfold e₁ at h1; unfold e₂ at h2; unfold e₃
  linear_combination (a 1) ^ 2 * h1 - (a 1) * h2

theorem cube_two_eq {F : Type*} [Field F] {a : Fin 3 → F}
    (h1 : e₁ a = 0) (h2 : e₂ a = 0) : (a 2) ^ 3 = e₃ a := by
  unfold e₁ at h1; unfold e₂ at h2; unfold e₃
  linear_combination (a 2) ^ 2 * h1 - (a 2) * h2

/-- **Hence the ratios are cube roots of unity.**  With `a 0 ≠ 0`, each
`(a i / a 0)³ = 1`, so the triple is `c, cω, cω′` with `ω, ω′` cube roots of
unity — a *cube-root triple*. -/
theorem ratio_cube_eq_one {F : Type*} [Field F] {a : Fin 3 → F}
    (h1 : e₁ a = 0) (h2 : e₂ a = 0) (h0 : a 0 ≠ 0) :
    (a 1 / a 0) ^ 3 = 1 ∧ (a 2 / a 0) ^ 3 = 1 := by
  have h00 := cube_zero_eq h1 h2
  constructor
  · rw [div_pow, cube_one_eq h1 h2, ← h00]; exact div_self (pow_ne_zero 3 h0)
  · rw [div_pow, cube_two_eq h1 h2, ← h00]; exact div_self (pow_ne_zero 3 h0)

/-- **Where `3 ∣ s` comes from.**  If two entries of an `e₁ = e₂ = 0` triple
coincide then `3 = 0` in `F`.  So in characteristic `0` the three entries are
*distinct* cube roots of a common value — the triple needs a primitive cube root
of unity to exist at all, and inside `μ_s` that happens exactly when `3 ∣ s`.
This is the source of the `[3 ∣ s]` indicator in the closed form. -/
theorem three_eq_zero_of_entries_eq {F : Type*} [Field F] {a : Fin 3 → F}
    (h1 : e₁ a = 0) (h2 : e₂ a = 0) (h0 : a 0 ≠ 0) (heq : a 1 = a 0) :
    (3 : F) = 0 := by
  unfold e₁ at h1; unfold e₂ at h2
  rw [heq] at h1 h2
  have h3 : (3 : F) * (a 0) ^ 2 = 0 := by linear_combination -h2 + 2 * a 0 * h1
  rcases mul_eq_zero.mp h3 with h | h
  · exact h
  · exact absurd (pow_eq_zero_iff (n := 2) (by norm_num) |>.mp h) h0

/-- **Corollary over `ℂ`: the second branch really is cube-root triples with
distinct entries.**  In characteristic `0`, `3 ≠ 0`, so an `e₁ = e₂ = 0` triple
with `a 0 ≠ 0` has `a 1 ≠ a 0`. -/
theorem entries_ne_of_charZero {a : Fin 3 → ℂ}
    (h1 : e₁ a = 0) (h2 : e₂ a = 0) (h0 : a 0 ≠ 0) : a 1 ≠ a 0 := by
  intro heq
  have := three_eq_zero_of_entries_eq h1 h2 h0 heq
  norm_num at this

end Proxigap
