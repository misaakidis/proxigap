/-
Proxigap: the Newton majorization lemma (element-reduction, prize half).

Elementary, field-agnostic. Bounds the m-th elementary symmetric function of
unit-circle points by a closed-form majorant driven only by a uniform bound on
the power sums.

APPLICATION (context; not formalized here). For the m-subset exponential sum
`Ŝ(ξ) = e_m({z_a})` with `z_a = ψ(ξ·powersums(a))`, `|z_a| = 1`, Newton's
identity `m·e_m = Σ_{i=1}^m (-1)^{i-1} e_{m-i} p_i` and the Weil bound
`|p_k| = |Σ_{a∈μ_n} ψ(k·φ(a))| ≤ β := w√p` give the hypothesis `hstep` below
with `a m := ‖e_m‖`.  The conclusion `‖e_m‖ ≤ T β m = C(β+m-1, m)` then yields
`δ = ‖e_m‖/C(n,m) ≤ T β m / C(n,m) ≈ (β/n)^m` — the element-reduction bound.
The majorant `T β m = ∏_{i<m}(β+i)/m!` is the generalized binomial
`C(β+m-1, m)` (real β).

Standard axioms only.  Not wired into the root (standalone; sync-gated file).
-/
import Proxigap.Basic

namespace Proxigap.NewtonMajorization

open Finset

variable (β : ℝ)

/-- Majorant sequence `T β m = ∏_{i<m}(β+i) / m!`, i.e. the generalized binomial
coefficient `C(β+m-1, m)`. -/
noncomputable def T (m : ℕ) : ℝ :=
  (∏ i ∈ range m, (β + i)) / m.factorial

@[simp] theorem T_zero : T β 0 = 1 := by simp [T]

/-- Ratio form: `T β (m+1) = T β m · (β+m)/(m+1)`. -/
theorem T_succ (m : ℕ) : T β (m + 1) = T β m * (β + m) / (m + 1) := by
  have hm : (m.factorial : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero m)
  have hm1 : ((m : ℝ) + 1) ≠ 0 := by positivity
  unfold T
  rw [prod_range_succ, Nat.factorial_succ]
  push_cast
  field_simp

/-- The defining recursion, solved: `m · T β m = β · Σ_{i<m} T β i`.  This is
what makes `T` the sharp majorant. -/
theorem T_recursion (m : ℕ) :
    (m : ℝ) * T β m = β * ∑ i ∈ range m, T β i := by
  induction m with
  | zero => simp
  | succ m ih =>
    have hm1 : ((m : ℝ) + 1) ≠ 0 := by positivity
    have expand : β * ∑ i ∈ range (m + 1), T β i
                = (m : ℝ) * T β m + β * T β m := by
      rw [sum_range_succ, mul_add, ← ih]
    rw [expand, T_succ]
    push_cast
    field_simp
    ring

/-- **Newton majorization lemma.**  Let `a : ℕ → ℝ` satisfy `a 0 ≤ 1` and, for
every `m ≥ 1`, the Newton-type inequality `m · a m ≤ β · Σ_{i<m} a i` (with
`β ≥ 0`).  Then `a m ≤ T β m = C(β+m-1, m)` for all `m`.

Applied with `a m = ‖e_m‖` and `β = w√p` (via Newton's identity + Weil), this is
the element-reduction bound `‖e_m‖ ≤ C(w√p + m - 1, m)`. -/
theorem majorize (hβ : 0 ≤ β) (a : ℕ → ℝ) (ha0 : a 0 ≤ 1)
    (hstep : ∀ m : ℕ, 1 ≤ m → (m : ℝ) * a m ≤ β * ∑ i ∈ range m, a i) :
    ∀ m, a m ≤ T β m := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    obtain _ | k := m
    · simpa using ha0
    · have hsum : (∑ i ∈ range (k + 1), a i) ≤ ∑ i ∈ range (k + 1), T β i :=
        sum_le_sum (fun i hi => ih i (mem_range.mp hi))
      have hchain :
          ((k + 1 : ℕ) : ℝ) * a (k + 1) ≤ ((k + 1 : ℕ) : ℝ) * T β (k + 1) :=
        calc ((k + 1 : ℕ) : ℝ) * a (k + 1)
              ≤ β * ∑ i ∈ range (k + 1), a i := hstep (k + 1) (by omega)
          _ ≤ β * ∑ i ∈ range (k + 1), T β i := mul_le_mul_of_nonneg_left hsum hβ
          _ = ((k + 1 : ℕ) : ℝ) * T β (k + 1) := (T_recursion β (k + 1)).symm
      have hpos : (0 : ℝ) < ((k + 1 : ℕ) : ℝ) := by positivity
      exact le_of_mul_le_mul_left hchain hpos

end Proxigap.NewtonMajorization
