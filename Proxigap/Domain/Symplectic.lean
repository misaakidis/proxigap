/-
# Proxigap.Domain.Symplectic — symplectic vector spaces, isotropic and Lagrangian subspaces

Formalization of §1.2 of Anna Blanco Cabanillas, *p-adic groups in Quantum Mechanics*
(TFG, Universitat de Barcelona, January 2022; advisor Artur Travesa).  Definitions and
numbering below follow that text.

The thesis needs this section because the `p`-adic Heisenberg group `H_p(V)` (its §3.2,
Def. 3.4) is built over a symplectic `ℚ_[p]`-vector space `(V, J)`, and its Lagrangian
subspaces index the induced representations whose intertwiners carry the Maslov indices
(§3.4).  Only the linear-algebra layer is here; nothing in this file mentions `ℚ_[p]`.

## What is proved

* `IsSymplectic B` (Def. 1.14) — `B` alternating and nondegenerate.
* `IsIsotropic`, `IsLagrangian` (Def. 1.18).
* Prop. 1.17, all five parts: `orthogonal` is antitone (2), the rank formula (3), the
  double-orthogonal involution (4), and `orthogonal_inf` (5).  Part (1) — that the
  orthogonal complement is a submodule — is mathlib's `orthogonal` by construction.
* `isLagrangian_iff_finrank` — a subspace is Lagrangian iff it is isotropic of half
  dimension.  This is the workhorse; the thesis leaves it implicit.
* `exists_isLagrangian` (Lemma 1.19) — a Lagrangian subspace always exists, by
  extending an isotropic subspace one dimension at a time.
* `even_finrank` (Cor. 1.20) — a symplectic space has even dimension.

## Relation to the rest of `Proxigap/Domain/`

`FOLD.IS.SYMPLECTIC.REDUCTION.MOMENT.MAP.IS.FREQUENCY.PARITY` reads the corpus's comb
stabilizer `L = ⟨(B,0),(0,D)⟩` as a maximal isotropic subgroup of `(ℤ/n)²` under the Weyl
commutator pairing, isotropy holding exactly because `D * B = n`.  That claim is about a
finite *abelian group*, not a vector space, so `IsLagrangian` here does not literally
apply to it; this file is the vector-space theory the thesis uses, and the corpus's
finite statement remains a separate (and separately verified) object.

Standard axioms; zero `sorry`.
-/
import Mathlib.LinearAlgebra.BilinearForm.Orthogonal
import Mathlib.LinearAlgebra.BilinearForm.Properties
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace Proxigap.Domain

open LinearMap (BilinForm)
open Module Submodule
open LinearMap.BilinForm

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-! ## 1. Symplectic forms (Def. 1.14) -/

/-- **Definition 1.14.**  A symplectic form on `V` is an antisymmetric, nondegenerate
bilinear form.  The thesis works in characteristic `0`, where antisymmetry gives
`β v v = 0`; we take the alternating condition (`IsAlt`) directly, which is the right
hypothesis in every characteristic and is what the proofs below actually use. -/
structure IsSymplectic (B : BilinForm K V) : Prop where
  alt : B.IsAlt
  nondeg : B.Nondegenerate

namespace IsSymplectic

variable {B : BilinForm K V} (hB : IsSymplectic B)

include hB

theorem isRefl : B.IsRefl := hB.alt.isRefl

/-- `β v v = 0`, the thesis's remark after Def. 1.14. -/
theorem self_eq_zero (v : V) : B v v = 0 := hB.alt.self_eq_zero v

/-- Orthogonality is symmetric for an alternating form: this is `IsAlt.ortho_comm`. -/
theorem ortho_comm {x y : V} : B x y = 0 ↔ B y x = 0 := hB.alt.eq_iff

end IsSymplectic

/-! ## 2. Isotropic and Lagrangian subspaces (Def. 1.18) -/

/-- **Definition 1.18.**  `U` is isotropic when `U ⊆ Uᵝ`. -/
def IsIsotropic (B : BilinForm K V) (U : Submodule K V) : Prop := U ≤ B.orthogonal U

/-- **Definition 1.18.**  `U` is Lagrangian when `U = Uᵝ`. -/
def IsLagrangian (B : BilinForm K V) (U : Submodule K V) : Prop := U = B.orthogonal U

theorem IsLagrangian.isIsotropic {B : BilinForm K V} {U : Submodule K V}
    (h : IsLagrangian B U) : IsIsotropic B U := h.le

theorem isIsotropic_bot (B : BilinForm K V) : IsIsotropic B (⊥ : Submodule K V) := by
  simp [IsIsotropic]

/-- Unfolding: `U` is isotropic exactly when `B` vanishes on `U × U`. -/
theorem isIsotropic_iff {B : BilinForm K V} {U : Submodule K V} :
    IsIsotropic B U ↔ ∀ x ∈ U, ∀ y ∈ U, B x y = 0 := by
  constructor
  · intro h x hx y hy
    exact (mem_orthogonal_iff.mp (h hy)) x hx
  · intro h y hy
    exact mem_orthogonal_iff.mpr fun x hx => h x hx y hy

/-! ## 3. Proposition 1.17 — properties of the orthogonal complement

Parts (1)–(4) are mathlib's, recorded here under the thesis's numbering so the
correspondence is auditable.  Part (5) is proved below. -/

section Prop117

variable {B : BilinForm K V}

/-- **Prop. 1.17 (2).**  `V ⊆ U ⟹ Uᵝ ⊆ Vᵝ`. -/
theorem orthogonal_antitone {N L : Submodule K V} (h : N ≤ L) :
    B.orthogonal L ≤ B.orthogonal N := fun _ hx =>
  mem_orthogonal_iff.mpr fun n hn => mem_orthogonal_iff.mp hx n (h hn)

/-- **Prop. 1.17 (3).**  `dim U + dim Uᵝ = dim V`.  Mathlib states the rank of the
complement with truncated subtraction; this is the additive form. -/
theorem finrank_add_finrank_orthogonal_eq [FiniteDimensional K V]
    (hB : IsSymplectic B) (U : Submodule K V) :
    finrank K U + finrank K (B.orthogonal U) = finrank K V := by
  have h := finrank_orthogonal hB.nondeg U
  have hle : finrank K U ≤ finrank K V := Submodule.finrank_le U
  omega

/-- **Prop. 1.17 (4).**  For a nondegenerate reflexive form the inclusion `U ⊆ (Uᵝ)ᵝ` of
the thesis is an equality. -/
theorem orthogonal_orthogonal_eq [FiniteDimensional K V]
    (hB : IsSymplectic B) (U : Submodule K V) :
    B.orthogonal (B.orthogonal U) = U := orthogonal_orthogonal hB.nondeg hB.isRefl U

/-- The orthogonal complement turns joins into meets.  (Needed for Prop. 1.17 (5).) -/
theorem orthogonal_sup (B : BilinForm K V) (U W : Submodule K V) :
    B.orthogonal (U ⊔ W) = B.orthogonal U ⊓ B.orthogonal W := by
  refine le_antisymm (le_inf (orthogonal_antitone le_sup_left)
    (orthogonal_antitone le_sup_right)) ?_
  intro x hx
  obtain ⟨hxU, hxW⟩ := mem_inf.mp hx
  refine mem_orthogonal_iff.mpr fun n hn => ?_
  obtain ⟨u, hu, w, hw, rfl⟩ := Submodule.mem_sup.mp hn
  rw [map_add, LinearMap.add_apply, mem_orthogonal_iff.mp hxU u hu,
    mem_orthogonal_iff.mp hxW w hw, add_zero]

/-- **Prop. 1.17 (5).**  `(U ⊓ W)ᵝ = Uᵝ + Wᵝ`. -/
theorem orthogonal_inf [FiniteDimensional K V]
    (hB : IsSymplectic B) (U W : Submodule K V) :
    B.orthogonal (U ⊓ W) = B.orthogonal U ⊔ B.orthogonal W := by
  have h : B.orthogonal (B.orthogonal (B.orthogonal U ⊔ B.orthogonal W))
      = B.orthogonal (U ⊓ W) := by
    rw [orthogonal_sup, orthogonal_orthogonal_eq hB, orthogonal_orthogonal_eq hB]
  rw [← h, orthogonal_orthogonal_eq hB]

end Prop117

/-! ## 4. Lagrangians: the dimension criterion, existence, and Cor. 1.20 -/

section Lagrangian

variable {B : BilinForm K V} [FiniteDimensional K V]

/-- **The dimension criterion.**  A subspace is Lagrangian iff it is isotropic of exactly
half the dimension.  The thesis uses both directions without isolating them. -/
theorem isLagrangian_iff_finrank (hB : IsSymplectic B) {U : Submodule K V} :
    IsLagrangian B U ↔ IsIsotropic B U ∧ 2 * finrank K U = finrank K V := by
  have hadd := finrank_add_finrank_orthogonal_eq hB U
  constructor
  · intro h
    refine ⟨h.isIsotropic, ?_⟩
    rw [← h] at hadd
    omega
  · rintro ⟨hiso, hdim⟩
    refine Submodule.eq_of_le_of_finrank_eq hiso ?_
    omega

omit [FiniteDimensional K V] in
/-- One step of Lemma 1.19: an isotropic subspace that is not yet Lagrangian can be
enlarged by one dimension, staying isotropic. -/
theorem isIsotropic_sup_span_singleton (hB : IsSymplectic B) {U : Submodule K V}
    (hU : IsIsotropic B U) {v : V} (hv : v ∈ B.orthogonal U) :
    IsIsotropic B (U ⊔ K ∙ v) := by
  -- `B` vanishes on `U × U` (isotropy), on `U × ⟨v⟩` (choice of `v`), and on `⟨v⟩ × ⟨v⟩`
  -- (alternating).  Checking these three is exactly checking the join.
  rw [isIsotropic_iff]
  have hUv : ∀ u ∈ U, B u v = 0 := fun u hu => mem_orthogonal_iff.mp hv u hu
  have hvU : ∀ u ∈ U, B v u = 0 := fun u hu => hB.ortho_comm.mp (hUv u hu)
  have hUU := isIsotropic_iff.mp hU
  intro x hx y hy
  obtain ⟨ux, hux, sx, hsx, rfl⟩ := Submodule.mem_sup.mp hx
  obtain ⟨uy, huy, sy, hsy, rfl⟩ := Submodule.mem_sup.mp hy
  obtain ⟨cx, rfl⟩ := Submodule.mem_span_singleton.mp hsx
  obtain ⟨cy, rfl⟩ := Submodule.mem_span_singleton.mp hsy
  simp only [map_add, LinearMap.add_apply, map_smul, LinearMap.smul_apply, smul_eq_mul]
  rw [hUU ux hux uy huy, hUv ux hux, hvU uy huy, hB.self_eq_zero v]
  ring

/-- **Lemma 1.19.**  Every symplectic space contains a Lagrangian subspace.

The thesis argues by taking a maximal isotropic subspace and contradicting maximality.
Here the same argument is run as an induction on the codimension budget
`dim V - dim U`, which is what makes "maximal" constructive. -/
theorem exists_isLagrangian (hB : IsSymplectic B) :
    ∃ L : Submodule K V, IsLagrangian B L := by
  suffices h : ∀ (n : ℕ) (U : Submodule K V), IsIsotropic B U →
      finrank K V - finrank K U ≤ n → ∃ L : Submodule K V, IsLagrangian B L ∧ U ≤ L by
    obtain ⟨L, hL, -⟩ := h (finrank K V) ⊥ (isIsotropic_bot B) (by simp)
    exact ⟨L, hL⟩
  intro n
  induction n with
  | zero =>
      -- Budget exhausted: `U` fills `V`, so `Uᵝ = ⊥`; isotropy then collapses `U` to `⊥`
      -- and `⊥` is its own orthogonal, so `U` is (vacuously) Lagrangian.
      intro U hU hn
      refine ⟨U, ?_, le_refl _⟩
      have hle : finrank K U ≤ finrank K V := Submodule.finrank_le U
      have htop : U = ⊤ := Submodule.eq_top_of_finrank_eq (by omega)
      have hbot : B.orthogonal U = ⊥ := by
        rw [htop]; exact orthogonal_top_eq_bot hB.nondeg
      have : U = ⊥ := le_bot_iff.mp (hbot ▸ hU)
      exact this.trans hbot.symm
  | succ n ih =>
      intro U hU hn
      by_cases hL : IsLagrangian B U
      · exact ⟨U, hL, le_refl _⟩
      · -- Not Lagrangian, so the inclusion `U ≤ Uᵝ` is strict; pick `v ∈ Uᵝ \ U`.
        obtain ⟨v, hv, hvU⟩ : ∃ v, v ∈ B.orthogonal U ∧ v ∉ U := by
          by_contra hc
          push Not at hc
          exact hL (le_antisymm hU fun x hx => hc x hx)
        set U' : Submodule K V := U ⊔ K ∙ v with hU'
        have hlt : U < U' := by
          refine lt_of_le_of_ne le_sup_left fun hEq => hvU ?_
          exact hEq ▸ (le_sup_right : (K ∙ v) ≤ U') (Submodule.mem_span_singleton_self v)
        have hgrow : finrank K U < finrank K U' := Submodule.finrank_lt_finrank_of_lt hlt
        have hle : finrank K U' ≤ finrank K V := Submodule.finrank_le _
        obtain ⟨L, hLlag, hUL⟩ :=
          ih U' (isIsotropic_sup_span_singleton hB hU hv) (by omega)
        exact ⟨L, hLlag, le_sup_left.trans hUL⟩

/-- **Corollary 1.20.**  A symplectic vector space has even dimension. -/
theorem even_finrank (hB : IsSymplectic B) : Even (finrank K V) := by
  obtain ⟨L, hL⟩ := exists_isLagrangian hB
  obtain ⟨-, hdim⟩ := (isLagrangian_iff_finrank hB).mp hL
  exact ⟨finrank K L, by omega⟩

end Lagrangian

end Proxigap.Domain
