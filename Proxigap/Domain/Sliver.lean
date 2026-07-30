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
* `choose_128_64_eq_two_mul` and `two_mul_sliver_128_eq_slack` — **SLACK =
  SLIVER**: R12's slack constant `2^128 / C(127,64)` and the equator sum
  `2·S_128 = 2^129 / C(128,64)` are the *same rational*, one Pascal step apart
  (`C(127,63) = C(127,64)` by symmetry).  R61 established the provenance; this
  pins the identity.
* `margin_A1_eq_two_mul_margin_repaired`, `margin_repaired_eq_sliver`,
  `sliver_128_gt`/`_lt`, `eight_sqrt_pi_lt_sliver_128`/`sliver_128_lt_eight_sqrt_pi`
  — the prize margin under **R71's repaired census law**.  A1's ceiling
  `C(127,64)` becomes `C(128,64)`, which Pascal makes exactly twice as large, so
  the margin against `2^128` drops by **exactly one bit**: from `2·S_128 =
  28.4147…` (`4.82857` bits) to `S_128 = 14.2074…` (`3.82857` bits).  The
  repaired margin *is* the sliver.  Its shadow is `8√π = 14.1796…`
  (`log₂ = 3.82575`), so `3.8286 ≠ log₂(8√π)` — the gap is the same `0.00282`
  bits of first Stirling term as in the doubled case, and the exact statement is
  the `log₂` of a rational.
* `sliver_sq_div_eq_stirling` and `tendsto_sliver_sq_div_atTop` — the **Wallis
  limit** `(2·S_B)²/(2B) → π` along `B = 2n`, via the exact collapse described
  in the fences below.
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

* ~~The Wallis limit is not formalized.~~  **It is, as of task #119**
  (`tendsto_sliver_sq_div_atTop`), by exactly the route this fence recorded.
  The one thing the route note under-sold: after substituting
  `Stirling.stirlingSeq` the quotient does not merely simplify, it **collapses
  completely** —

  ```text
        (2·S_{2n})² / (2·(2n))  =  stirlingSeq n ⁴ / stirlingSeq (2n) ²
  ```

  *exactly*, for every `n ≥ 1` (`sliver_sq_div_eq_stirling`).  Both sides equal
  `16^n · (n!)⁴ / (n · ((2n)!)²)`; the `(n/e)`-powers cancel, `√(2n)⁴ = 4n²`
  against `√(4n)² = 4n` leaves a single `n`, and the `2`-powers assemble into
  `16^n`.  So the limit is `(√π)⁴ / (√π)² = π` with no estimates at all — two
  applications of `Stirling.tendsto_stirlingSeq_sqrt_pi` and one quotient.
  Note this depends on `Mathlib`'s normalization
  `stirlingSeq n = n! / (√(2n)·(n/e)^n)` (with `2n`, not `n`, under the root, and
  limit `√π`, not `√(2π)`); getting that wrong shifts the answer by `√2` and was
  the one place the derivation had to be redone.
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
import Mathlib.Analysis.SpecialFunctions.Stirling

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

/-! ## 4. Pascal: the slack constant and the equator sum are one rational -/

/-- **Pascal at the home level**: `C(128,64) = 2·C(127,64)`, since
`C(127,63) = C(127,64)` by symmetry. -/
theorem choose_128_64_eq_two_mul : Nat.choose 128 64 = 2 * Nat.choose 127 64 := by
  have h := Nat.choose_succ_succ 127 63
  have hs : Nat.choose 127 63 = Nat.choose 127 64 := by
    have h' := Nat.choose_symm (show 64 ≤ 127 by norm_num)
    norm_num at h'
    exact h'
  norm_num at h
  omega

/-- **SLACK = SLIVER.**  R12's slack constant `2^128 / C(127,64)` and the
degenerate branch's equator sum `2·S_128 = 2^129 / C(128,64)` are the **same
rational number** — one Pascal step apart.  R61 established the provenance; this
pins the identity in Lean. -/
theorem two_mul_sliver_128_eq_slack :
    2 * sliver 128 = (2 : ℚ) ^ 128 / (Nat.choose 127 64 : ℚ) := by
  have hpos : (0 : ℚ) < (Nat.choose 127 64 : ℚ) := by
    have h : 0 < Nat.choose 127 64 := Nat.choose_pos (by norm_num)
    exact_mod_cast h
  unfold sliver
  rw [show (128 : ℕ) / 2 = 64 from by norm_num, choose_128_64_eq_two_mul]
  push_cast
  field_simp

/-! ## 5. The Wallis limit -/

/-- **The equator quotient IS a ratio of Stirling terms.**  With
`s_n = stirlingSeq n = n! / (√(2n)·(n/e)^n)`,

```text
        (2·S_{2n})² / (2·(2n))  =  s_n⁴ / s_{2n}² ,
```

exactly, for every `n ≥ 1`: the `(n/e)`-powers cancel, `√(2n)⁴ = 4n²` against
`√(4n)² = 4n` leaves a single `n`, and the `2`-powers assemble into `16^n`.  Both
sides equal `16^n · (n!)⁴ / (n · ((2n)!)²)`. -/
theorem sliver_sq_div_eq_stirling (n : ℕ) (hn : 0 < n) :
    (2 * ((sliver (2 * n) : ℚ) : ℝ)) ^ 2 / (2 * (2 * (n : ℝ)))
      = Stirling.stirlingSeq n ^ 4 / Stirling.stirlingSeq (2 * n) ^ 2 := by
  have hA : (0 : ℝ) < (n : ℝ) := by exact_mod_cast hn
  have hfac : (0 : ℝ) < (Nat.factorial n : ℝ) := by exact_mod_cast Nat.factorial_pos n
  have hfac2 : (0 : ℝ) < (Nat.factorial (2 * n) : ℝ) := by exact_mod_cast Nat.factorial_pos (2 * n)
  have hcbpos : (0 : ℝ) < (Nat.centralBinom n : ℝ) := by
    exact_mod_cast Nat.centralBinom_pos n
  have he : (0 : ℝ) < Real.exp 1 := Real.exp_pos 1
  have hE : (0 : ℝ) < ((n : ℝ) / Real.exp 1) ^ n := by positivity
  have h16 : (16 : ℝ) ^ n = ((4 : ℝ) ^ n) ^ 2 := by
    rw [show (16 : ℝ) = 4 * 4 from by norm_num, mul_pow]; ring
  -- the central binomial as a ratio of factorials
  have hcb : (Nat.centralBinom n : ℝ) * (Nat.factorial n : ℝ) * (Nat.factorial n : ℝ) = (Nat.factorial (2 * n) : ℝ) := by
    have h := Nat.choose_mul_factorial_mul_factorial (show n ≤ 2 * n by omega)
    rw [show 2 * n - n = n from by omega] at h
    rw [Nat.centralBinom_eq_two_mul_choose]
    exact_mod_cast h
  -- the left side, in factorial form
  have hL : (2 * ((sliver (2 * n) : ℚ) : ℝ)) ^ 2 / (2 * (2 * (n : ℝ)))
      = 16 ^ n * (Nat.factorial n : ℝ) ^ 4 / ((n : ℝ) * (Nat.factorial (2 * n) : ℝ) ^ 2) := by
    have hsl : ((sliver (2 * n) : ℚ) : ℝ) = 4 ^ n / (Nat.centralBinom n : ℝ) := by
      rw [sliver_two_mul]; push_cast; ring
    rw [hsl, ← hcb, h16]
    field_simp
  -- the right side, in factorial form
  have hpow : (((2 * n : ℕ) : ℝ) / Real.exp 1) ^ (2 * n)
      = 4 ^ n * (((n : ℝ) / Real.exp 1) ^ n) ^ 2 := by
    have h2 : (((2 * n : ℕ) : ℝ) / Real.exp 1) = 2 * ((n : ℝ) / Real.exp 1) := by
      push_cast; ring
    have h4 : (4 : ℝ) ^ n = (2 : ℝ) ^ (2 * n) := by rw [pow_mul]; norm_num
    calc (((2 * n : ℕ) : ℝ) / Real.exp 1) ^ (2 * n)
        = (2 * ((n : ℝ) / Real.exp 1)) ^ (2 * n) := by rw [h2]
      _ = 2 ^ (2 * n) * ((n : ℝ) / Real.exp 1) ^ (2 * n) := by rw [mul_pow]
      _ = 4 ^ n * (((n : ℝ) / Real.exp 1) ^ n) ^ 2 := by
          rw [h4, ← pow_mul, mul_comm n 2]
  have hR : Stirling.stirlingSeq n ^ 4 / Stirling.stirlingSeq (2 * n) ^ 2
      = 16 ^ n * (Nat.factorial n : ℝ) ^ 4
          / ((n : ℝ) * (Nat.factorial (2 * n) : ℝ) ^ 2) := by
    have hsn : Stirling.stirlingSeq n
        = (Nat.factorial n : ℝ)
            / (Real.sqrt (2 * (n : ℝ)) * ((n : ℝ) / Real.exp 1) ^ n) := rfl
    have hs2n : Stirling.stirlingSeq (2 * n)
        = (Nat.factorial (2 * n) : ℝ)
            / (Real.sqrt (2 * ((2 * n : ℕ) : ℝ))
                * (4 ^ n * (((n : ℝ) / Real.exp 1) ^ n) ^ 2)) := by
      rw [show Stirling.stirlingSeq (2 * n)
          = (Nat.factorial (2 * n) : ℝ)
              / (Real.sqrt (2 * ((2 * n : ℕ) : ℝ))
                  * (((2 * n : ℕ) : ℝ) / Real.exp 1) ^ (2 * n)) from rfl, hpow]
    have hS4 : Real.sqrt (2 * (n : ℝ)) ^ 4 = 4 * (n : ℝ) ^ 2 := by
      have h2 : Real.sqrt (2 * (n : ℝ)) ^ 2 = 2 * (n : ℝ) := Real.sq_sqrt (by positivity)
      calc Real.sqrt (2 * (n : ℝ)) ^ 4 = (Real.sqrt (2 * (n : ℝ)) ^ 2) ^ 2 := by ring
        _ = 4 * (n : ℝ) ^ 2 := by rw [h2]; ring
    have hT2 : Real.sqrt (2 * ((2 * n : ℕ) : ℝ)) ^ 2 = 4 * (n : ℝ) := by
      rw [Real.sq_sqrt (by positivity)]; push_cast; ring
    rw [hsn, hs2n]
    set E := ((n : ℝ) / Real.exp 1) ^ n with hEdef
    set S := Real.sqrt (2 * (n : ℝ)) with hSdef
    set T := Real.sqrt (2 * ((2 * n : ℕ) : ℝ)) with hTdef
    have h4n : (0 : ℝ) < (4 : ℝ) ^ n := by positivity
    simp only [div_pow, mul_pow]
    rw [hS4, hT2, h16]
    field_simp
  rw [hL, hR]

/-- **THE WALLIS LIMIT — `π` from the domain's own rational sums.**

```text
        (2·S_B)² / (2B)  ⟶  π        (B = 2n → ∞) .
```

The finite terms are all rational (`sliver` never leaves `ℚ`); the limit is `π`.
This is `DEEP.md`'s claim that the domain "proves" its archimedean constant the
only way a finite object can — as the limit of its own equator sums — and the
proof is exactly the route recorded in this file's earlier fence: substitute
`Stirling.stirlingSeq` for each factorial (`sliver_sq_div_eq_stirling`), whereupon
the quotient collapses to `s_n⁴ / s_{2n}²`, and apply
`Stirling.tendsto_stirlingSeq_sqrt_pi` twice — `(√π)⁴ / (√π)² = π`. -/
theorem tendsto_sliver_sq_div_atTop :
    Filter.Tendsto
        (fun n : ℕ => (2 * ((sliver (2 * n) : ℚ) : ℝ)) ^ 2 / (2 * (2 * (n : ℝ))))
        Filter.atTop (nhds Real.pi) := by
  have hpi : Real.sqrt Real.pi ^ 2 = Real.pi := Real.sq_sqrt Real.pi_pos.le
  have hmul : Filter.Tendsto (fun n : ℕ => 2 * n) Filter.atTop Filter.atTop :=
    Filter.tendsto_atTop_atTop.mpr fun b => ⟨b, fun a ha => by omega⟩
  have h1 : Filter.Tendsto (fun n : ℕ => Stirling.stirlingSeq n ^ 4)
      Filter.atTop (nhds (Real.pi ^ 2)) := by
    have h := Stirling.tendsto_stirlingSeq_sqrt_pi.pow 4
    have hval : Real.sqrt Real.pi ^ 4 = Real.pi ^ 2 := by
      calc Real.sqrt Real.pi ^ 4 = (Real.sqrt Real.pi ^ 2) ^ 2 := by ring
        _ = Real.pi ^ 2 := by rw [hpi]
    rwa [hval] at h
  have h2 : Filter.Tendsto (fun n : ℕ => Stirling.stirlingSeq (2 * n) ^ 2)
      Filter.atTop (nhds Real.pi) := by
    have h := (Stirling.tendsto_stirlingSeq_sqrt_pi.comp hmul).pow 2
    rwa [hpi] at h
  have hdiv := h1.div h2 (ne_of_gt Real.pi_pos)
  have hval : Real.pi ^ 2 / Real.pi = Real.pi := by
    field_simp
  rw [hval] at hdiv
  refine hdiv.congr' ?_
  filter_upwards [Filter.eventually_gt_atTop 0] with n hn
  exact (sliver_sq_div_eq_stirling n hn).symm

/-! ## 6. The prize margin under R71's repaired census law -/

/-- **The halved form, in R12's coordinates.**  `S_128 = 2^127 / C(127,64)`. -/
theorem sliver_128_eq_pow_div_choose_127 :
    sliver 128 = (2 : ℚ) ^ 127 / (Nat.choose 127 64 : ℚ) := by
  have hpos : (0 : ℚ) < (Nat.choose 127 64 : ℚ) := by
    have h : 0 < Nat.choose 127 64 := Nat.choose_pos (by norm_num)
    exact_mod_cast h
  unfold sliver
  rw [show (128 : ℕ) / 2 = 64 from by norm_num, choose_128_64_eq_two_mul]
  push_cast
  field_simp

/-- **THE REPAIRED MARGIN IS EXACTLY ONE BIT SMALLER.**  R71 falsified the census
law `Λ_max = C(B−1,⌊t/D⌋) + 1` at `⌊t/D⌋ ≥ 2` and repaired it to
`C(B,⌊t/D⌋)`.  At the prize parameters the two ceilings are `C(127,64)` and
`C(128,64)`, and Pascal (`choose_128_64_eq_two_mul`) makes the second exactly
twice the first, so the two margins against the budget `2^128` differ by exactly
a factor `2` — one bit:

```text
        A1 margin       2^128 / C(127,64)  =  2 · S_128  =  28.4147…   (4.82857 bits)
        repaired margin 2^128 / C(128,64)  =      S_128  =  14.2074…   (3.82857 bits)
```

So the repaired margin **is** the sliver itself, and the A1 margin was the
doubled sliver.  R61's identity is what makes the loss exactly one bit rather
than approximately one. -/
theorem margin_A1_eq_two_mul_margin_repaired :
    (2 : ℚ) ^ 128 / (Nat.choose 127 64 : ℚ)
      = 2 * ((2 : ℚ) ^ 128 / (Nat.choose 128 64 : ℚ)) := by
  have hpos : (0 : ℚ) < (Nat.choose 127 64 : ℚ) := by
    have h : 0 < Nat.choose 127 64 := Nat.choose_pos (by norm_num)
    exact_mod_cast h
  rw [choose_128_64_eq_two_mul]
  push_cast
  field_simp

/-- The repaired margin equals `sliver 128 = 2^128 / C(128,64)` on the nose. -/
theorem margin_repaired_eq_sliver :
    (2 : ℚ) ^ 128 / (Nat.choose 128 64 : ℚ) = sliver 128 := by
  unfold sliver
  rw [show (128 : ℕ) / 2 = 64 from by norm_num]

/-- The certified bounds on the repaired margin: `14.2073 < S_128 < 14.2074`,
i.e. `log₂` between `3.82856` and `3.82858`. -/
theorem sliver_128_gt : (142073 : ℚ) / 10000 < sliver 128 := by
  have h := two_mul_sliver_128_gt
  linarith

theorem sliver_128_lt : sliver 128 < (142074 : ℚ) / 10000 := by
  have h := two_mul_sliver_128_lt
  linarith

/-- **The repaired margin's archimedean shadow is `8√π`, and it is NOT equal to
it.**  `8√π < S_128 < 8√π·(1 + 1/500)`: the same `0.196 %` first-Stirling gap as
in the doubled case.  In bits, `log₂(S_128) = 3.82857…` while
`log₂(8√π) = 3.82575…` — they differ by `0.00282` bits, so "`3.8286` bits
`= log₂(8√π)`" is an approximation to four decimals, not an identity.  The exact
statement is `log₂` of a rational; `8√π` is only its limit shadow. -/
theorem eight_sqrt_pi_lt_sliver_128 :
    8 * Real.sqrt Real.pi < ((sliver 128 : ℚ) : ℝ) := by
  have h := sixteen_sqrt_pi_lt_two_mul_sliver_128
  have hc : ((2 * sliver 128 : ℚ) : ℝ) = 2 * ((sliver 128 : ℚ) : ℝ) := by push_cast; ring
  rw [hc] at h
  linarith

theorem sliver_128_lt_eight_sqrt_pi :
    ((sliver 128 : ℚ) : ℝ) < 8 * Real.sqrt Real.pi * (1 + 1 / 500) := by
  have h := two_mul_sliver_128_lt_sixteen_sqrt_pi
  have hc : ((2 * sliver 128 : ℚ) : ℝ) = 2 * ((sliver 128 : ℚ) : ℝ) := by push_cast; ring
  rw [hc] at h
  linarith

end Proxigap.Domain
