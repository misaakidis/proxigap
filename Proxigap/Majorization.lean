/-
Proxigap: the Newton majorization lemma (list challenge, prize-half core).

This is the analytic heart of the bound `Λ_max ≤ A + binom(w√p+m-1, m)` from
`majorization.md`.  The full lemma reads:

  Let `z₁,…,z_n` lie on the unit circle with power sums
  `p_k = ∑_a z_a^k` satisfying `|p_k| ≤ β` for `1 ≤ k ≤ m`.  Then the `m`-th
  elementary symmetric function obeys `|e_m(z)| ≤ binom(β+m-1, m)`.

The reduction to the statement formalized here is Newton's identity: for
`1 ≤ j ≤ n`,  `j·e_j = ∑_{i=1}^{j} (-1)^{i-1} e_{j-i} p_i`, whence with
`M j := |e_j|` (so `M 0 = |e₀| = 1`) and `|p_i| ≤ β`,

  `j·M j ≤ ∑_{i=1}^{j} M_{j-i} |p_i| ≤ β·∑_{i<j} M i`.

Given *only* that recursion inequality (plus `M 0 ≤ 1`, `0 ≤ β`), we prove
`M m ≤ major β m` where `major β m = (∏_{i<m}(β+i))/m!` is the generalized
binomial `binom(β+m-1, m)`.  This abstract majorant core needs no complex
numbers and no Newton's identity — it is a real-sequence induction — so it
Leans with light imports.  The Newton-identity step and the Weil bound
`β ≤ w√p` are documented in `majorization.md`.

Discharging `hrec` from mathlib is now DONE, in the sibling module
`Proxigap.NewtonBridge` (`esymm_norm_le_major`): evaluating
`MvPolynomial.mul_esymm_eq_sum` (Newton's identity
`k·eₖ = (-1)^{k+1}·∑_{a.1<k} (-1)^{a.1}·e_{a.1}·p_{a.2}`) at concrete points
`f : σ → ℂ` and taking `‖·‖` + the triangle inequality on the antidiagonal sum
with `‖pᵢ‖ ≤ β` yields exactly this `hrec`, so
`‖(aeval f)(esymm σ ℂ m)‖ ≤ major β m`.  That heavier import (Newton identities
+ ℂ) is kept out of THIS module by the targeted-import discipline; only the
remaining Weil bound `β ≤ w√p` stays documented (not in Lean).

Standard axioms only.  Kept import-light (`Proxigap.Basic`), no
`LinearAlgebra.Basis`, per the project's targeted-import build discipline.
-/
import Proxigap.Basic

namespace Proxigap

open Finset

/-- The rising factorial `∏_{i<m} (β + i)` over `ℝ`. -/
noncomputable def risingProd (β : ℝ) (m : ℕ) : ℝ := ∏ i ∈ Finset.range m, (β + (i : ℝ))

/-- The majorant `major β m = (∏_{i<m}(β+i)) / m!`, i.e. the generalized
binomial `binom(β+m-1, m)`. -/
noncomputable def major (β : ℝ) (m : ℕ) : ℝ := risingProd β m / (m.factorial : ℝ)

@[simp] theorem risingProd_zero (β : ℝ) : risingProd β 0 = 1 := by
  simp [risingProd]

theorem risingProd_succ (β : ℝ) (n : ℕ) :
    risingProd β (n + 1) = risingProd β n * (β + (n : ℝ)) := by
  simp [risingProd, Finset.prod_range_succ]

@[simp] theorem major_zero (β : ℝ) : major β 0 = 1 := by
  simp [major]

/-- One-step ratio of the majorant: `(n+1)·major β (n+1) = (β+n)·major β n`. -/
theorem major_ratio (β : ℝ) (n : ℕ) :
    ((n : ℝ) + 1) * major β (n + 1) = (β + (n : ℝ)) * major β n := by
  have hf : (n.factorial : ℝ) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero n
  have hn1 : ((n : ℝ) + 1) ≠ 0 := by positivity
  unfold major
  rw [risingProd_succ, Nat.factorial_succ]
  push_cast
  field_simp

/-- The defining sum identity of the majorant, met with **equality**:
`β·∑_{j<m} major β j = m·major β m`.  This is what makes `major` the tight
majorant for the Newton recursion. -/
theorem major_sum (β : ℝ) (m : ℕ) :
    β * ∑ j ∈ Finset.range m, major β j = (m : ℝ) * major β m := by
  induction m with
  | zero => simp
  | succ n ih =>
      rw [Finset.sum_range_succ, mul_add, ih]
      have hr := major_ratio β n
      have hcast : ((n + 1 : ℕ) : ℝ) = (n : ℝ) + 1 := by push_cast; ring
      rw [hcast, hr]
      ring

theorem major_nonneg {β : ℝ} (hβ : 0 ≤ β) (m : ℕ) : 0 ≤ major β m := by
  unfold major
  apply div_nonneg
  · unfold risingProd
    apply Finset.prod_nonneg
    intro i _
    have : (0 : ℝ) ≤ (i : ℝ) := Nat.cast_nonneg i
    linarith
  · positivity

/-- **Newton majorization lemma.**  Any nonnegative-indexed real sequence `M`
with `M 0 ≤ 1` obeying the Newton recursion inequality
`m·M m ≤ β·∑_{j<m} M j` (for `m ≥ 1`, with `0 ≤ β`) is dominated by the
generalized binomial: `M m ≤ major β m = binom(β+m-1, m)` for every `m`.

Applied with `M j = |e_j|` and `β` a uniform bound on the power sums (Weil
`β ≤ w√p`), this is `|Ŝ(ξ)| = |e_m| ≤ binom(w√p+m-1, m)` — the prize-half
bound of `majorization.md`. -/
theorem newton_majorization {β : ℝ} (hβ : 0 ≤ β) {M : ℕ → ℝ}
    (hM0 : M 0 ≤ 1)
    (hrec : ∀ m : ℕ, 1 ≤ m → (m : ℝ) * M m ≤ β * ∑ j ∈ Finset.range m, M j)
    (m : ℕ) : M m ≤ major β m := by
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    rcases m with _ | n
    · rw [major_zero]; exact hM0
    · have hsum : ∑ j ∈ Finset.range (n + 1), M j
          ≤ ∑ j ∈ Finset.range (n + 1), major β j := by
        apply Finset.sum_le_sum
        intro j hj
        exact ih j (Finset.mem_range.mp hj)
      have hpos : (0 : ℝ) < ((n + 1 : ℕ) : ℝ) := by exact_mod_cast Nat.succ_pos n
      have hchain : ((n + 1 : ℕ) : ℝ) * M (n + 1)
          ≤ ((n + 1 : ℕ) : ℝ) * major β (n + 1) := by
        calc ((n + 1 : ℕ) : ℝ) * M (n + 1)
            ≤ β * ∑ j ∈ Finset.range (n + 1), M j := hrec (n + 1) (by omega)
          _ ≤ β * ∑ j ∈ Finset.range (n + 1), major β j :=
              mul_le_mul_of_nonneg_left hsum hβ
          _ = ((n + 1 : ℕ) : ℝ) * major β (n + 1) := major_sum β (n + 1)
      exact le_of_mul_le_mul_left hchain hpos

end Proxigap
