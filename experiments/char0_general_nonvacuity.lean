/-
Non-vacuity check for `Proxigap/CharZeroGeneral.lean` (cf.
`experiments/converse_lean_nonvacuity.lean` for `Converse`).

Instantiates `main` at n = 4 (T = 1, u = 1), d₀ = 2^T = 2, w = 1, ζ = i,
d = (1,−1,1,−1) on ℤ/4 — i.e. M = {ζ⁰,ζ²}, M' = {ζ¹,ζ³}, a genuine
μ₂-coset exchange.  All hypotheses are discharged and the conclusion (the
first power sums agree) is *not* trivially true, so the theorem is not vacuous.

Run with: lake env lean experiments/char0_general_nonvacuity.lean
-/
import Proxigap.CharZeroGeneral
import Mathlib.Analysis.SpecialFunctions.Complex.Circle
open Proxigap.CharZeroGeneral Finset

theorem I_prim : IsPrimitiveRoot (Complex.I) (2 ^ (1 + 1)) := by
  refine IsPrimitiveRoot.mk_of_lt _ (by norm_num) (by norm_num [pow_succ, Complex.I_mul_I]) ?_
  intro l hl hlt
  interval_cases l <;> simp [pow_succ, Complex.ext_iff] <;> norm_num

-- Non-vacuity of `main`: n = 4, d₀ = 2^T = 2, w = 1, d = (1,-1,1,-1) on ℤ/4.
example : ∀ j, j ≤ 1 →
    ∑ k ∈ range (2 ^ (1 + 1)),
      (((if k % 2 = 0 then (1:ℤ) else -1) : ℤ) : ℂ) * Complex.I ^ (j * k) = 0 := by
  refine (main (K := ℂ) (T := 1) (u := 1) (w := 1) I_prim
    (fun k => if k % 2 = 0 then (1:ℤ) else -1) ?_ (by norm_num) ?_).mpr ⟨?_, ?_⟩
  · intro k; norm_num; omega
  · intro t ht; interval_cases t <;> norm_num
  · decide
  · intro k; norm_num
