/-
# TerminalLean.Chain.Scope — THE_PROOF §1: the answer point sits *above* Johnson

**What this file says, in plain mathematics.**  `THE_PROOF.md` §1 opens with a
scope paragraph that decides how the whole result is to be read:

> `δ^*` sits **above the Johnson bound** in every menu row (`ρ = ½`: `0.4961` vs
> `0.2929`; `¼`: `0.7461` vs `0.5`; `⅛`: `0.8711` vs `0.6464`), so the safety
> half *strengthens* the classical guarantee, and the attack band `(δ^*, 1−ρ)`
> is a sliver of relative width `a^*/n ≈ 3.9·10^{−3}` immediately below capacity.

That is an arithmetic claim about three explicit numbers, and it is checked here
against `Real.sqrt` itself — not against a decimal approximation of it.  With
`n = 2^20` and `a^* = 4097` (THE_PROOF §9's answer rung at that length):

| row | `δ^* = 1 − ρ − a^*/n` | Johnson `1 − √ρ` | Lean |
|---|---|---|---|
| `ρ = ½` | `0.496093…` | `0.292893…` | `above_johnson_half` |
| `ρ = ¼` | `0.746093…` | `0.5` | `above_johnson_quarter` |
| `ρ = ⅛` | `0.871093…` | `0.646446…` | `above_johnson_eighth` |

**The mechanism** is one square: `1 − ρ − x > 1 − √ρ` is `ρ + x < √ρ`, and for
non-negative reals that is `(ρ + x)² < ρ` — a rational inequality `norm_num`
settles exactly.  No decimal ever enters the proof.

**Why it matters.**  The safety half of the prize claim is a statement *below*
`δ^*`; since `δ^*` exceeds the Johnson radius, that statement covers everything
classical list-decoding gives and more.  The attack lives in the sliver between
`δ^*` and capacity `1 − ρ`, whose relative width is `a^*/n` — which is why
THE_PROOF calls the construction a tightness counterexample for capacity-seeking
proposals rather than an exploit against deployed parameters.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic

namespace TerminalLean.Chain

/-- **Above Johnson, in general.**  If `(ρ + x)² < ρ` with both non-negative,
then the radius `1 − ρ − x` exceeds the Johnson bound `1 − √ρ`. -/
theorem above_johnson {ρ x : ℝ} (hx : 0 ≤ ρ + x) (h : (ρ + x) ^ 2 < ρ) :
    1 - Real.sqrt ρ < 1 - ρ - x := by
  have hlt : ρ + x < Real.sqrt ρ := (Real.lt_sqrt hx).2 h
  linarith

/-- **`ρ = ½`**: `δ^* = 0.496093… > 0.292893… = 1 − √(1/2)`. -/
theorem above_johnson_half :
    1 - Real.sqrt (1 / 2) < 1 - (1 / 2 : ℝ) - 4097 / 2 ^ 20 := by
  refine above_johnson (by norm_num) ?_
  norm_num

/-- **`ρ = ¼`**: `δ^* = 0.746093… > 0.5 = 1 − √(1/4)`. -/
theorem above_johnson_quarter :
    1 - Real.sqrt (1 / 4) < 1 - (1 / 4 : ℝ) - 4097 / 2 ^ 20 := by
  refine above_johnson (by norm_num) ?_
  norm_num

/-- **`ρ = ⅛`**: `δ^* = 0.871093… > 0.646446… = 1 − √(1/8)`. -/
theorem above_johnson_eighth :
    1 - Real.sqrt (1 / 8) < 1 - (1 / 8 : ℝ) - 4097 / 2 ^ 20 := by
  refine above_johnson (by norm_num) ?_
  norm_num

/-- **The attack band is a sliver.**  Its relative width is exactly `a^*/n`,
which at the menu's length is below `4·10^{−3}` — THE_PROOF §1's `3.9·10^{−3}`.
(The band is `(δ^*, 1−ρ)`, and `1 − ρ − δ^* = a^*/n` by §9's formula.) -/
theorem attack_band_width : (4097 : ℝ) / 2 ^ 20 < 4 / 1000 := by
  norm_num

end TerminalLean.Chain
