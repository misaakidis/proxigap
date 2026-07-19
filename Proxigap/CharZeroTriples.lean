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

end Proxigap
