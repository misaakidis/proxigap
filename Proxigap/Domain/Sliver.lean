/-
# Proxigap.Domain.Sliver — the latent heat was never transcendental

`DEEP.md`'s section "The degenerate-branch sum sequence, and 16√π proved from the
domain" (2026-07-29) makes a claim that this file turns into theorems: the
census's slack constant `2^4.83 ≈ 28.4` — the "latent heat" of `4.829` bits — is
**not** a fitted decimal and **not** a transcendental number.  It is the
logarithm of an explicit rational:

```text
        S_B  =  2^B / C(B, B/2)                       (the equator sum)
        2·S_128  =  2^129 / C(128, 64)  =  28.4147…    (an exact rational)
        log₂(2·S_128)  =  4.82856…                     ∈ (4.8285, 4.8287)
```

and its archimedean shadow is `16√π = 28.3592…`, which the finite rational sits
just **above**, by `0.196 %`.

## What is proved

* `sliver B = 2^B / C(B, B/2)` over `ℚ` — no reals in the definition, which is
  the whole point.
* `sliver_two_mul` — at even levels this is `4^n / centralBinom n`, connecting to
  `Mathlib`'s `Nat.centralBinom` API.
* `choose_128_64` — `C(128, 64) = 23951146041928082866135587776380551750`,
  exactly.  **Route, measured before committing** (per the huge-`Nat.choose`
  engineering rule): the recursive `Nat.choose` is *exponential* without
  memoization, so neither `decide` nor `norm_num` can touch `C(128, 64)`
  directly.  What works, in a few seconds, is cancelling
  `Nat.choose_mul_factorial_mul_factorial` against `Mathlib`'s `norm_num`
  extension for `Nat.factorial` (`Mathlib/Tactic/NormNum/NatFactorial.lean`):
  `128!` and `64!` *are* cheap (linear recursion on GMP-backed literals), and
  one cancellation of `64! · 64!` gives the value.  So the rule's spirit is kept
  — no numeral tactic ever expands a binomial coefficient — while the exact
  38-digit value is still certified.
* `two_mul_sliver_128_eq` — the exact rational `2^129 / C(128,64)`, with both
  numerals spelled out.
* `two_mul_sliver_128_gt` / `two_mul_sliver_128_lt` — the certified two-sided
  bounds `28.4147 < 2·S_128 < 28.4148`.  These pin `log₂` to `4.82856…`, inside
  the interval `(4.8285, 4.8287)` that `DEEP.md` claims (see the fence on why the
  `log₂` form itself is not the theorem).
* `sixteen_sqrt_pi_lt_two_mul_sliver_128` and
  `two_mul_sliver_128_lt_sixteen_sqrt_pi` — the archimedean bracket

  ```text
        16√π  <  2·S_128  <  16√π · (1 + 1/500) ,
  ```

  proved from the exact rational together with `Mathlib`'s `Real.pi_gt_d6` /
  `Real.pi_lt_d6`.  This is the finite, certified form of "16√π proved from the
  domain": the rational equator sum brackets its own archimedean limit to
  `0.2 %`, and the direction is fixed — the finite value is **larger**, which is
  the sign of the first Stirling correction `1 + 1/(4B)`.

## Fences — what is *not* proved here

* **The Wallis limit `(2 S_B)² / (2B) → π` is not formalized.**  The route is
  clear and the ingredients are in `Mathlib`, so it is recorded rather than
  sketched vaguely: from `Stirling.tendsto_stirlingSeq_sqrt_pi`
  (`stirlingSeq n = n ! / (√n · (n/e)^n) → √π`) and
  `Nat.centralBinom_eq_two_mul_choose`, write
  `2 · S_{2n} = 2 · 4^n · (n !)² / (2n)!` and substitute `stirlingSeq` for each
  factorial; the powers of `n/e` cancel exactly against `4^n`, leaving
  `2n · stirlingSeq n ² / (stirlingSeq (2n) · √(2n))`, whose limit is the claimed
  multiple of `√π`.  What that costs is the algebraic rearrangement of three
  `Tendsto`s, not new mathematics.  It is left for a follow-up rather than
  half-done here.
* **The `log₂` statement is stated as a rational bracket, not as a bound on
  `Real.logb`.**  Certifying `4.8285 < logb 2 x` directly means comparing
  `x^10000` with `2^48285` — integers with several hundred thousand digits — or
  developing rational bounds on `log 2`.  The rational bracket carries the same
  information at a thousandth of the cost, and the `log₂` value quoted above is
  arithmetic on it, flagged here as arithmetic rather than dressed as a theorem.
* **The provenance claim is not a theorem and cannot be.**  That R12's slack
  constant *is* this number — rather than an independently fitted `28.4` that
  happens to agree to four digits — is a claim about how that constant was
  obtained, and belongs to R61's audit, not to Lean.  What this file settles is
  the mathematical half: the number `2^129/C(128,64)` is rational, is
  `28.4147…`, and brackets `16√π` from above by `0.196 %`.  Whether the census
  constant equals it is a separate question, and the ledger claim says so.

corpus pointers: `SLIVER.RATIONAL.THM`.

Standard axioms; zero `sorry`; no `native_decide`; no `ℂ`.
-/
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Data.Nat.Choose.Central

namespace Proxigap.Domain

/-! ## 1. The equator sum -/

/-- **The equator sum of the degenerate branch at tower level `B`**,
`S_B = 2^B / C(B, B/2)`.  A *rational* number by construction: the definition
never mentions `ℝ`, which is the content of "the latent heat was never
transcendental". -/
def sliver (B : ℕ) : ℚ := 2 ^ B / (B.choose (B / 2) : ℚ)

/-- At even levels the equator sum is `4^n / centralBinom n`, which is the form
`Mathlib`'s central-binomial API speaks. -/
theorem sliver_two_mul (n : ℕ) :
    sliver (2 * n) = 4 ^ n / (n.centralBinom : ℚ) := by
  unfold sliver
  rw [Nat.mul_div_cancel_left n (by norm_num : 0 < 2), Nat.centralBinom_eq_two_mul_choose]
  congr 1
  rw [pow_mul]
  norm_num

/-! ## 2. The exact value at the home level `B = 128` -/

/-- **The central binomial coefficient at the home level, exactly.**

The recursive `Nat.choose` is exponential without memoization, so no numeral
tactic can evaluate `C(128, 64)` directly.  This cancels
`Nat.choose_mul_factorial_mul_factorial` against `Mathlib`'s `norm_num`
extension for `Nat.factorial`, which *is* cheap: the whole proof takes a few
seconds. -/
theorem choose_128_64 :
    Nat.choose 128 64 = 23951146041928082866135587776380551750 := by
  have h := Nat.choose_mul_factorial_mul_factorial (show 64 ≤ 128 by norm_num)
  have hk : (128 - 64) = 64 := by norm_num
  rw [hk] at h
  refine Nat.eq_of_mul_eq_mul_right
    (show 0 < Nat.factorial 64 * Nat.factorial 64 from by positivity) ?_
  rw [← Nat.mul_assoc, h]
  norm_num

/-- **THE LATENT HEAT, AS AN EXACT RATIONAL.**  `2·S_128 = 2^129 / C(128,64)`,
both numerals spelled out.  This is the census's slack constant `≈ 28.4` with no
decimal fitting and no transcendental anywhere. -/
theorem two_mul_sliver_128_eq :
    2 * sliver 128
      = (680564733841876926926749214863536422912 : ℚ)
          / 23951146041928082866135587776380551750 := by
  unfold sliver
  rw [show (128 : ℕ) / 2 = 64 from by norm_num, choose_128_64]
  norm_num

/-- The certified lower bound: `28.4147 < 2·S_128`. -/
theorem two_mul_sliver_128_gt : (284147 : ℚ) / 10000 < 2 * sliver 128 := by
  rw [two_mul_sliver_128_eq]
  norm_num

/-- The certified upper bound: `2·S_128 < 28.4148`.  With the lower bound this
pins `log₂(2·S_128) = 4.82856…`, inside `DEEP.md`'s `(4.8285, 4.8287)`. -/
theorem two_mul_sliver_128_lt : 2 * sliver 128 < (284148 : ℚ) / 10000 := by
  rw [two_mul_sliver_128_eq]
  norm_num

/-! ## 3. The archimedean bracket -/

/-- **`16√π` is below the domain's own rational sum.**  The finite equator sum
exceeds its archimedean shadow — the sign of the first Stirling correction. -/
theorem sixteen_sqrt_pi_lt_two_mul_sliver_128 :
    16 * Real.sqrt Real.pi < ((2 * sliver 128 : ℚ) : ℝ) := by
  have hpi : Real.sqrt Real.pi < 1.7725 := by
    rw [Real.sqrt_lt' (by norm_num)]
    calc Real.pi < 3.141593 := Real.pi_lt_d6
      _ < (1.7725 : ℝ) ^ 2 := by norm_num
  have hq : (((284147 : ℚ) / 10000 : ℚ) : ℝ) < ((2 * sliver 128 : ℚ) : ℝ) := by
    exact_mod_cast two_mul_sliver_128_gt
  have hval : (((284147 : ℚ) / 10000 : ℚ) : ℝ) = (284147 : ℝ) / 10000 := by
    push_cast; ring
  rw [hval] at hq
  linarith

/-- **…and by less than `0.2 %`.**  `2·S_128 < 16√π · (1 + 1/500)`, so the
rational equator sum brackets `16√π` tightly from above.  Together with
`sixteen_sqrt_pi_lt_two_mul_sliver_128` this is the finite, certified form of
"the domain proves its own archimedean constant". -/
theorem two_mul_sliver_128_lt_sixteen_sqrt_pi :
    ((2 * sliver 128 : ℚ) : ℝ) < 16 * Real.sqrt Real.pi * (1 + 1 / 500) := by
  have hpi : (1.77245 : ℝ) < Real.sqrt Real.pi := by
    rw [Real.lt_sqrt (by norm_num)]
    calc (1.77245 : ℝ) ^ 2 < 3.141592 := by norm_num
      _ < Real.pi := Real.pi_gt_d6
  have hq : ((2 * sliver 128 : ℚ) : ℝ) < (((284148 : ℚ) / 10000 : ℚ) : ℝ) := by
    exact_mod_cast two_mul_sliver_128_lt
  have hval : (((284148 : ℚ) / 10000 : ℚ) : ℝ) = (284148 : ℝ) / 10000 := by
    push_cast; ring
  rw [hval] at hq
  linarith

end Proxigap.Domain
