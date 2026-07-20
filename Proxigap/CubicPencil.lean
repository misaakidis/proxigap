/-
Proxigap: the cubic-pencil reduction.

`notes/handoff_targetE_layer2_2026-07-20.md` next-action 3, second half.
`notes/targetE_proofs.md` Theorem 2:

> A size-3 multiset `M ⊂ μ_s` with `(e₁,e₂) = (u,v)` is exactly a **fully split
> fibre** of `g_{u,v}(r) = r³ − u r² + v r`.

The content is Vieta plus one observation: the three entries of a triple with
`(e₁,e₂) = (u,v)` all land on the *same* value of `g_{u,v}`, namely `e₃`.  So the
triple is contained in a single fibre, and the multiset *is* that fibre when it
splits.  `g_{u,v}` is the pencil; `e₃` indexes the member.

**It also identifies the grouping used in `Proxigap/SumNSq.lean`.**  There,
`card_Sol_eq_sum_sq` groups triples by `(Σa, Σa²)`; Theorem 2 groups by
`(e₁,e₂)`.  Newton makes these the same grouping — but only when `2 ≠ 0`
(`pow12_eq_iff` below), the same characteristic hypothesis `TargetEBound` needs
for `card_fibre_le_two`.  So the two Lean statements are about one object.

**Scope.**  This is the algebraic identification.  It does **not** give Theorem
2's excess formula, which additionally needs `R₃(ℂ) = D₃` for `3 ∤ s` and the
`[3∣s](4s²−12s)` cube-triple correction — the latter is the business of
`Proxigap/CharZeroTriples.lean` and is not done here.

**Status.**  Builds; zero `sorry`.
-/
import Proxigap.SumNSq

namespace Proxigap

open Finset

section Pencil

variable {F : Type*} [Field F]

/-- First elementary symmetric function of a triple. -/
def e1 (a : Fin 3 → F) : F := a 0 + a 1 + a 2

/-- Second elementary symmetric function of a triple. -/
def e2 (a : Fin 3 → F) : F := a 0 * a 1 + a 0 * a 2 + a 1 * a 2

/-- Third elementary symmetric function of a triple. -/
def e3 (a : Fin 3 → F) : F := a 0 * a 1 * a 2

/-- The pencil `g_{u,v}(r) = r³ − u r² + v r`. -/
def gpen (u v r : F) : F := r ^ 3 - u * r ^ 2 + v * r

/-- **Vieta, in evaluation form.**  `(r−a₀)(r−a₁)(r−a₂) = r³ − e₁r² + e₂r − e₃`. -/
theorem vieta (a : Fin 3 → F) (r : F) :
    (r - a 0) * (r - a 1) * (r - a 2) = r ^ 3 - e1 a * r ^ 2 + e2 a * r - e3 a := by
  simp only [e1, e2, e3]; ring

/-- **The pencil observation.**  Every entry of `a` lands on the same value of
`g_{e₁,e₂}`, namely `e₃`.  So the triple lies in a *single* fibre. -/
theorem gpen_entry (a : Fin 3 → F) (i : Fin 3) :
    gpen (e1 a) (e2 a) (a i) = e3 a := by
  simp only [gpen, e1, e2, e3]
  match i with
  | 0 => ring
  | 1 => ring
  | 2 => ring

/-- Restated: the triple is contained in one fibre of the pencil. -/
theorem entries_mem_fibre [Fintype F] [DecidableEq F] (a : Fin 3 → F) (i : Fin 3) :
    a i ∈ fib (gpen (e1 a) (e2 a)) (e3 a) := by
  simp [fib, gpen_entry a i]

/-! ### Newton: the two groupings agree

`SumNSq.card_Sol_eq_sum_sq` groups by `(p₁, p₂) = (Σa, Σa²)`; Theorem 2 groups by
`(e₁, e₂)`.  These coincide exactly when `2` is invertible. -/

/-- Newton's identities for a triple, first two: `p₁ = e₁` and `p₂ = e₁² − 2e₂`. -/
theorem newton12 (a : Fin 3 → F) :
    (∑ i, a i) = e1 a ∧ (∑ i, (a i) ^ 2) = e1 a ^ 2 - 2 * e2 a := by
  constructor
  · simp [Fin.sum_univ_three, e1]
  · simp only [Fin.sum_univ_three, e1, e2]; ring

/-- **The groupings agree** when `2 ≠ 0`.  Grouping triples by their first two
power sums is grouping them by `(e₁, e₂)`. -/
theorem pow12_eq_iff [Fintype F] [DecidableEq F] (h2 : (2 : F) ≠ 0)
    (a b : Fin 3 → F) :
    pow12 a = pow12 b ↔ (e1 a, e2 a) = (e1 b, e2 b) := by
  obtain ⟨h1a, h2a⟩ := newton12 a
  obtain ⟨h1b, h2b⟩ := newton12 b
  simp only [pow12, Prod.mk.injEq, h1a, h1b, h2a, h2b]
  constructor
  · rintro ⟨hu, hv⟩
    refine ⟨hu, ?_⟩
    have : (2 : F) * e2 a = 2 * e2 b := by rw [hu] at hv; linear_combination -hv
    exact mul_left_cancel₀ h2 this
  · rintro ⟨hu, hv⟩
    exact ⟨hu, by rw [hu, hv]⟩

end Pencil

end Proxigap
