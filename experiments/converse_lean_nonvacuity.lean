import Proxigap.Converse
import Mathlib.Analysis.SpecialFunctions.Complex.Circle

open Proxigap.Converse
-- Non-vacuity: instantiate at s = 4, w = 1, M = {1, -1} ⊆ μ₄, ζ = I.
example (hI : IsPrimitiveRoot Complex.I (2 ^ (1 + 1))) :
    ∀ a ∈ ({1, -1} : Finset ℂ), Complex.I ^ (2 ^ 1) * a ∈ ({1, -1} : Finset ℂ) := by
  refine converse (T := 1) (u := 1) (w := 1) hI ?_ (by norm_num) ?_
  · intro a ha
    simp only [Finset.mem_insert, Finset.mem_singleton] at ha
    rcases ha with rfl | rfl <;> norm_num
  · intro i h1 hle
    interval_cases i
    norm_num
-- and the conclusion is NOT trivial: I^(2^1) = -1 ≠ 1
example : Complex.I ^ (2 ^ 1) = -1 := by norm_num [pow_succ, Complex.I_sq]
