/-
Proxigap: the two-tier decomposition (B9), algebraic core.

`bridging_lemma.md` B9 says that on a line `{f₁ + γ·f₂}` with base-valued
generators `f₁, f₂ : ℒ → 𝔹` and an extension challenge `γ ∈ 𝔽 = 𝔹[θ]`, an
agreement of a codeword with the line splits componentwise in a 𝔹-basis of
𝔽: the `θ₀`-component is a base-line agreement at the challenge's
`θ₀`-component, and every higher component is `γⱼ · f₂` — so (once the
agreement exceeds the dimension) all nonzero-`γⱼ` components collapse to one
slope in the generator's own base-field list.

This module formalizes the load-bearing algebraic fact — the componentwise
split at a single coordinate — as pure `Basis`/linear-independence content,
independent of any RS machinery.  Given a systematic 𝔹-basis (`bas 0 = 1`),
`twotier_components` reads the extension equation off coordinate by
coordinate.  The RS collapse (nonzero-`γⱼ` components equal one codeword,
via `> k` agreement) then follows from `RSCode_agreement_le`
(`Proxigap/Bracket.lean`); it is stated as a remark, not reproved here.

Standard axioms only.
-/
import Mathlib.Tactic.Ring
import Mathlib.LinearAlgebra.Basis.Basic
import Mathlib.LinearAlgebra.LinearIndependent.Basic
import Mathlib.Algebra.Algebra.Basic

namespace Proxigap

open Finset Module

variable {B F : Type*} [Field B] [CommRing F] [Algebra B F]

/-- **Two-tier componentwise split** (B9 core).  In a systematic 𝔹-basis
`bas` of 𝔽 (`bas 0 = 1`), if the codeword value `v = ∑ⱼ cⱼ·bas j` equals the
extension line value `β₁ + γ·β₂` with base scalars `β₁, β₂ ∈ 𝔹` and
challenge `γ = ∑ⱼ gⱼ·bas j`, then coordinate by coordinate:
`c₀ = β₁ + g₀·β₂` and `cⱼ = gⱼ·β₂` for every `j ≠ 0`.  The higher components
are pinned to `gⱼ·β₂` — the generator value scaled by the challenge
component — which is what makes them collapse to a single base-field slope. -/
theorem twotier_components {n : ℕ} (bas : Basis (Fin (n + 1)) B F)
    (hb0 : bas 0 = 1) (β₁ β₂ : B) (g c : Fin (n + 1) → B)
    (hv : ∑ j, c j • bas j
        = algebraMap B F β₁ + (∑ j, g j • bas j) * algebraMap B F β₂) :
    (∀ j : Fin (n + 1), j ≠ 0 → c j = g j * β₂) ∧ c 0 = β₁ + g 0 * β₂ := by
  classical
  -- rewrite the RHS as a single basis combination
  have hmul : (∑ j, g j • bas j) * algebraMap B F β₂
      = ∑ j, (g j * β₂) • bas j := by
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Algebra.smul_def, Algebra.smul_def, map_mul]
    ring
  have hβ₁ : algebraMap B F β₁
      = ∑ j : Fin (n + 1), (if j = 0 then β₁ else 0) • bas j := by
    have hpush : ∀ j : Fin (n + 1), (if j = 0 then β₁ else 0) • bas j
        = if j = 0 then β₁ • bas j else 0 := fun j => by split <;> simp
    rw [Finset.sum_congr rfl (fun j _ => hpush j),
      Finset.sum_ite_eq' univ (0 : Fin (n + 1)) (fun j => β₁ • bas j)]
    simp only [Finset.mem_univ, if_true, hb0]
    exact Algebra.algebraMap_eq_smul_one β₁
  -- the RHS coefficient of bas j
  set r : Fin (n + 1) → B := fun j => (if j = 0 then β₁ else 0) + g j * β₂
    with hr
  have hrhs : algebraMap B F β₁
      + (∑ j, g j • bas j) * algebraMap B F β₂ = ∑ j, r j • bas j := by
    rw [hmul, hβ₁, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [hr, add_smul]
  rw [hrhs] at hv
  -- basis independence: equal combinations have equal coefficients
  have hzero : ∑ j, (c j - r j) • bas j = 0 := by
    rw [Finset.sum_congr rfl (fun j _ => sub_smul (c j) (r j) (bas j)),
      Finset.sum_sub_distrib, hv, sub_self]
  have hcoeff : ∀ j, c j = r j := fun j =>
    sub_eq_zero.mp
      ((Fintype.linearIndependent_iff.mp bas.linearIndependent)
        (fun j => c j - r j) hzero j)
  refine ⟨fun j hj => ?_, ?_⟩
  · have h := hcoeff j; rw [hr] at h; simpa [hj] using h
  · have h := hcoeff 0; rw [hr] at h; simpa using h

end Proxigap
